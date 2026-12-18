from pathlib import Path
import unittest

ROOT = Path(__file__).parents[1]


class TicketTermsTests(unittest.TestCase):
    def test_policy_and_privacy_are_disclosed(self):
        path = ROOT / 'site' / '27-ticket-terms.md'
        self.assertTrue(path.is_file(), 'Ticket terms page is missing')
        text = path.read_text(encoding='utf-8')
        for phrase in ('permalink: /27/ticket-terms/', 'one person', 'four days',
                       'attendee list', 'cancellation or rescheduling', 'sats',
                       'mandatory consumer rights', 'event information', 'Telegram',
                       'hello@bitcoinfilmfest.com', 'Lightning invoice description',
                       'anyone you share the invoice with', 'even if you do not buy a pass',
                       'deletion after 30 days', 'Invoices and orders are recorded separately',
                       'do not send reminders about unfinished checkouts'):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)
        self.assertNotIn('sent by e-mail', text)

    def test_link_available_before_checkout_and_in_form(self):
        page = (ROOT / 'site' / '27.md').read_text(encoding='utf-8')
        js = (ROOT / 'site' / 'assets' / 'js' / 'bff27-checkout.js').read_text(encoding='utf-8')
        self.assertIn("'/27/ticket-terms/' | relative_url", page)
        self.assertIn("href: 'ticket-terms/'", js)

    def test_copy_matches_ticket_email(self):
        js = (ROOT / 'site' / 'assets' / 'js' / 'bff27-checkout.js').read_text(encoding='utf-8')
        page = (ROOT / 'site' / '27.md').read_text(encoding='utf-8')
        terms = (ROOT / 'site' / '27-ticket-terms.md').read_text(encoding='utf-8')
        self.assertNotIn('e-mail delivery is not available', js)
        self.assertIn('we e-mail you the link to your ticket', js.lower())
        self.assertIn('we also e-mail it to you after payment', page)
        self.assertIn('we e-mail you the link to your private ticket page', terms)


if __name__ == '__main__':
    unittest.main()
