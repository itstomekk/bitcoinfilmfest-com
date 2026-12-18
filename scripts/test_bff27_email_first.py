"""Browser checks for the email-first checkout; no network writes outside the test."""
import json
import os
import unittest
from pathlib import Path
from scripts import test_bff27_checkout_browser as fixture

API = fixture.API


class EmailFirstTests(unittest.TestCase):
    setUpClass = classmethod(fixture.CheckoutTests.setUpClass.__func__)
    tearDownClass = classmethod(fixture.CheckoutTests.tearDownClass.__func__)
    tearDown = fixture.CheckoutTests.tearDown

    def setUp(self):
        fixture.CheckoutTests.setUp(self)
        self.leads = []
        self.orders = []
        self.capture_status = 201
        self.page.route(API + '/api/leads', self.route_capture)
        self.page.on('request', self.record_order)

    def route_capture(self, route):
        self.leads.append(json.loads(route.request.post_data))
        route.fulfill(status=self.capture_status, json={'ok': self.capture_status == 201, 'error': 'Could not save your e-mail.'})

    def record_order(self, request):
        if request.url == API + '/api/orders':
            self.orders.append(json.loads(request.post_data))

    def open_checkout(self):
        self.page.goto(self.base, wait_until='domcontentloaded')
        self.page.locator('#tickets [data-bff27-buy]').click()

    def enter_email(self):
        self.page.locator('#bff27-contact').fill('fan@example.com')
        self.page.get_by_role('button', name='Continue to payment').click(timeout=3000)

    def test_email_is_saved_before_payment_and_never_sent_again_by_browser(self):
        self.open_checkout()
        p = self.page
        self.assertEqual(p.locator('dialog input:not([hidden]):not([type=hidden])').count(), 1)
        self.assertEqual(p.locator('dialog #bff27-qty').count(), 0)
        self.enter_email()
        p.locator('#bff27-qty').wait_for()
        self.assertEqual(self.leads[0]['email'], 'fan@example.com')
        self.assertEqual(self.orders, [])
        p.get_by_role('button', name='Get Lightning invoice').click()
        p.locator('#bff27-invoice').wait_for()
        self.assertEqual(self.orders[0]['checkoutId'], self.leads[0]['checkoutId'])
        self.assertNotIn('email', self.orders[0])

    def test_capture_error_never_attempts_payment_and_can_retry(self):
        self.capture_status = 503
        self.open_checkout()
        self.enter_email()
        self.page.locator('dialog [role=alert]').filter(has_text='Could not save your e-mail.').wait_for()
        self.assertEqual(self.orders, [])
        self.capture_status = 201
        self.page.get_by_role('button', name='Continue to payment').click()
        self.page.locator('#bff27-qty').wait_for()
        self.assertEqual(self.leads[0]['checkoutId'], self.leads[1]['checkoutId'])

    def test_reopen_starts_blank_even_after_an_invoice(self):
        self.open_checkout()
        p = self.page
        self.enter_email()
        p.get_by_role('button', name='Get Lightning invoice').click()
        p.locator('#bff27-invoice').wait_for()
        p.keyboard.press('Escape')
        p.locator('#tickets [data-bff27-buy]').click()
        self.assertEqual(p.locator('#bff27-contact').input_value(), '')
        self.assertEqual(p.locator('#bff27-saved-tickets a').count(), 0)
        self.enter_email()
        p.get_by_role('button', name='Get Lightning invoice').wait_for()
        self.assertNotEqual(self.leads[0]['checkoutId'], self.leads[1]['checkoutId'])

    def test_capture_deadline_covers_a_stalled_json_body(self):
        self.page.add_init_script('''
            const realFetch = window.fetch;
            window.fetch = (url, options) => String(url).endsWith('/api/leads')
                ? Promise.resolve({ status: 201, ok: true, json: () => new Promise(() => {}) })
                : realFetch(url, options);
        ''')
        self.open_checkout()
        self.enter_email()
        self.page.locator('dialog [role=alert]').filter(has_text='Could not save your e-mail.').wait_for(timeout=13000)
        self.assertTrue(self.page.get_by_role('button', name='Continue to payment').is_enabled())
        self.assertEqual(self.orders, [])

    def test_invoice_failure_opens_manual_fallback_and_keeps_payment_step(self):
        self.mode = 'html500'
        self.open_checkout()
        self.enter_email()
        p = self.page
        p.get_by_role('button', name='Get Lightning invoice').click()
        p.get_by_text('Your e-mail is saved', exact=False).wait_for()
        self.assertTrue(p.locator('#bff27-manual-pay').evaluate('(e) => e.open'))
        self.mode = 'normal'
        p.get_by_role('button', name='Get Lightning invoice').click()
        p.locator('#bff27-invoice').wait_for()
        self.assertEqual(len(self.leads), 1)
        self.assertEqual(self.orders[0]['checkoutId'], self.orders[1]['checkoutId'])

    def test_checkout_dialog_at_phone_and_desktop(self):
        folder = os.environ.get('BFF27_SCREENSHOTS')
        for width, height in ((390, 844), (1280, 900)):
            with self.subTest(width=width):
                p = self.page
                p.set_viewport_size({'width': width, 'height': height})
                errors = []
                p.on('pageerror', lambda error: errors.append(str(error)))
                self.open_checkout()
                for step, selector in (('email', '#bff27-contact'), ('payment', '#bff27-qty')):
                    p.locator(selector).wait_for()
                    b = p.locator(selector).bounding_box()
                    self.assertIsNotNone(b)
                    self.assertGreaterEqual(b['x'], 0)
                    self.assertLessEqual(b['x'] + b['width'], width)
                    self.assertLessEqual(b['y'] + b['height'], height)
                    if folder and width == 390:
                        path = Path(folder) / f'bff27-{step}.png'
                        path.parent.mkdir(parents=True, exist_ok=True)
                        p.locator('dialog').screenshot(path=str(path), animations='disabled')
                    if step == 'email': self.enter_email()
                self.assertEqual(errors, [])
                p.keyboard.press('Escape')


if __name__ == '__main__': unittest.main()