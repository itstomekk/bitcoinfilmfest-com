"""Mocked browser regression tests; run with BFF27_SITE pointing to a Jekyll build."""
import functools
import http.server
import json
import os
import socketserver
import threading
import unittest

API = 'https://bff-tickets.kolotom.workers.dev'
OID = 'a' * 32
URL = API + '/t/' + OID

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
    def translate_path(self, path):
        return super().translate_path(path.removeprefix('/bitcoinfilmfest-com') if path.startswith('/bitcoinfilmfest-com/') else path)

class CheckoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        site = os.environ.get('BFF27_SITE')
        if not site: raise unittest.SkipTest('Set BFF27_SITE to the generated Jekyll site')
        from playwright.sync_api import sync_playwright
        cls.server = socketserver.TCPServer(('127.0.0.1', 0), functools.partial(Handler, directory=site))
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.base = 'http://127.0.0.1:%d/27/' % cls.server.server_address[1]
        cls.play = sync_playwright().start()
        cls.browser = cls.play.firefox.launch(headless=True)
    @classmethod
    def tearDownClass(cls):
        cls.browser.close(); cls.play.stop(); cls.server.shutdown(); cls.server.server_close()
    def setUp(self):
        self.context = self.browser.new_context(viewport={'width': 390, 'height': 844})
        self.page = self.context.new_page()
        self.mode = 'normal'
        def route(r):
            url = r.request.url
            if url.startswith(self.base.rsplit('/27/', 1)[0]): return r.continue_()
            if not url.startswith(API): return r.abort()
            path = url[len(API):]
            if path == '/api/types':
                if self.mode == 'down': return r.abort()
                return r.fulfill(json={'types': [{'id':'early-bird','name':"BFF'27 Early Bird pass",'priceSats':55555,'onSale':self.mode != 'soldout','remaining':0 if self.mode == 'soldout' else 100}]})
            if path == '/api/codes/check':
                if self.mode == 'codecheck': return r.fulfill(status=404, json={'error':'not found'})
                return r.fulfill(json={'ok':True,'code':'TEST','unitSats':21000,'listSats':55555})
            if path == '/api/leads':
                return r.fulfill(status=201, json={'ok': True})
            if path == '/api/orders':
                if self.mode == 'html500': return r.fulfill(status=500, content_type='text/html', body='error')
                return r.fulfill(json={'ok':True,'orderId':OID,'amountSats':55555,'paymentRequest':'lnbc123test','invoiceQr':'https://evil.test/track' if self.mode == 'badqr' else API+'/api/orders/'+OID+'/invoice.svg','expiresAt':'2020-01-01T00:00:00Z' if self.mode == 'old' else '2099-01-01T00:00:00Z','ticketUrl':'javascript:alert(1)' if self.mode == 'badurl' else URL})
            if self.mode == 'paid' and path == '/api/orders/'+OID:
                return r.fulfill(json={'status':'paid','ticketUrl':URL,'tickets':[{'qr':API+'/api/tickets/'+('b'*32)+'/qr.svg'}]})
            return r.fulfill(json={'status':'pending'})
        self.page.route('**/*', route)
    def tearDown(self): self.context.close()
    def continue_to_payment(self):
        self.page.locator('#bff27-contact').fill('buyer@example.com')
        self.page.get_by_role('button', name='Get your pass').click()
        self.page.locator('#bff27-qty').wait_for()

    def test_ticket_terms_link_from_section_and_checkout(self):
        p = self.page
        p.goto(self.base)
        p.locator('#tickets a[href$="/27/ticket-terms/"]').click()
        p.wait_for_url('**/27/ticket-terms/')
        self.assertIn('mandatory consumer rights', p.locator('article').inner_text())
        p.goto(self.base)
        p.locator('#tickets [data-bff27-buy]').click()
        p.locator('dialog a[href="ticket-terms/"]').click()
        p.wait_for_url('**/27/ticket-terms/')
        self.assertIn('Telegram', p.locator('article').inner_text())

    def test_pass_is_named_pre_release_pass_while_api_id_is_early_bird(self):
        # The API still returns the stored D1 name; the page must show the new one.
        p = self.page
        p.goto(self.base)
        self.assertIn('Pre-Release Pass', p.locator('#tickets').inner_text())
        self.assertNotIn('early', p.locator('#tickets').inner_text().lower())
        seen = []
        p.on('request', lambda r: seen.append(r.post_data) if r.url.endswith('/api/orders') else None)
        p.locator('#tickets [data-bff27-buy]').click()
        self.assertEqual(p.locator('#bff27-checkout-title').inner_text(), 'Pre-Release Pass')
        self.assertNotIn('early', p.locator('dialog').inner_text().lower())
        self.continue_to_payment()
        p.locator('dialog button[type=submit]').click()
        p.locator('dialog a[href="'+URL+'"]').wait_for()
        self.assertEqual(json.loads(seen[0])['type'], 'early-bird')   # internal id preserved

    def test_paid_ticket_is_recoverable_after_closing_and_reloading(self):
        self.mode = 'paid'
        p = self.page
        p.goto(self.base)
        p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment()
        p.locator('dialog button[type=submit]').click()
        p.locator('dialog a[href="'+URL+'"]').wait_for()
        p.get_by_text('Paid. See you in Warsaw.').wait_for()
        p.keyboard.press('Escape')
        p.reload()
        p.locator('#tickets a[href="'+URL+'"]').wait_for()

    def test_soldout_and_unavailable_are_not_sold_as_on_sale(self):
        for mode, text in [('soldout', 'Sold out'), ('down', 'Checkout not loading · Retry')]:
            self.mode = mode
            self.page.goto(self.base)
            button = self.page.locator('#tickets [data-bff27-buy]').filter(has_text=text)
            button.wait_for()
            self.assertEqual(button.is_disabled(), mode == 'soldout')
            self.assertIn(text.lower(), self.page.locator('#tickets').inner_text().lower())
            self.assertNotIn('are on sale', self.page.locator('#tickets').inner_text().lower())

    def test_no_javascript_has_disabled_buttons_and_help(self):
        c = self.browser.new_context(java_script_enabled=False)
        p = c.new_page()
        p.route('**/*', lambda r: r.continue_() if r.request.url.startswith(self.base.rsplit('/27/', 1)[0]) else r.abort())
        p.goto(self.base)
        self.assertTrue(p.locator('#tickets [data-bff27-buy]').is_disabled())
        self.assertIn('javascript', p.locator('#tickets').inner_text().lower())
        self.assertTrue(p.locator('#tickets a[href^="mailto:"]').count())
        c.close()

    def test_html_error_focus_and_invoice_copy_fallback(self):
        self.mode = 'html500'
        p = self.page; p.goto(self.base); p.locator('#tickets [data-bff27-buy]').click()
        self.assertEqual(p.evaluate('document.activeElement.id'), 'bff27-contact')
        self.continue_to_payment(); p.locator('dialog button[type=submit]').click()
        p.locator('dialog [role=alert]').filter(has_text='Your e-mail is saved').wait_for()
        self.mode = 'normal'
        p.locator('dialog button[type=submit]').click()
        self.assertEqual(p.locator('#bff27-invoice').input_value(), 'lnbc123test')
        self.assertTrue(p.locator('dialog .bff27-checkout-status').evaluate('(e) => document.activeElement === e'))

    def test_unsafe_links_never_render(self):
        self.mode = 'badurl'
        p = self.page; p.goto(self.base)
        p.evaluate("localStorage.setItem('bff27-tickets', JSON.stringify(['javascript:alert(1)','https://evil.test/t/" + OID + "']))")
        p.reload(); p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment(); p.locator('dialog button[type=submit]').click()
        p.locator('dialog [role=alert]').filter(has_text='safe ticket link').wait_for()
        self.assertEqual(p.locator('a[href^="javascript:"]').count(), 0)
        self.assertEqual(p.locator('#bff27-saved-tickets a').count(), 0)
        self.assertIn('safe ticket link', p.locator('[role=alert]').inner_text())

    def test_discount_code_box_is_hidden_and_url_code_is_not_sent(self):
        p = self.page; seen = []
        p.on('request', lambda r: seen.append(r.post_data) if r.url.endswith('/api/orders') else None)
        p.goto(self.base + '?code=PLEBS21'); p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment()
        self.assertEqual(p.locator('dialog summary').count(), 0)
        self.assertEqual(p.locator('#bff27-code').count(), 0)
        p.locator('dialog button[type=submit]').click(); p.locator('#bff27-invoice').wait_for()
        self.assertNotIn('code', json.loads(seen[0]))

    def test_expired_reservation_does_not_poll_forever(self):
        self.mode = 'old'
        p = self.page; p.goto(self.base); p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment(); p.locator('dialog button[type=submit]').click()
        p.get_by_text('The reservation time has ended', exact=False).wait_for(timeout=5000)
        self.assertEqual(p.locator('dialog a[href="'+URL+'"]').count(), 1)

    def test_untrusted_qr_is_not_loaded(self):
        self.mode = 'badqr'
        p = self.page; p.goto(self.base); p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment(); p.locator('dialog button[type=submit]').click()
        p.get_by_text('Save your ticket page now').wait_for()
        self.assertEqual(p.locator('dialog img[src^="https://evil.test"]').count(), 0)
        self.assertIn('invoice', p.locator('dialog').inner_text().lower())

    def test_paid_ticket_renders_trusted_qr_and_link(self):
        self.mode = 'paid'
        p = self.page; p.goto(self.base); p.locator('#tickets [data-bff27-buy]').click()
        self.continue_to_payment(); p.locator('dialog button[type=submit]').click()
        p.get_by_text('Paid. See you in Warsaw.').wait_for(timeout=10000)
        self.assertEqual(p.locator('dialog img[alt="Ticket QR code 1"]').count(), 1)
        self.assertEqual(p.locator('dialog a[href="'+URL+'"]').count(), 1)

if __name__ == '__main__': unittest.main()