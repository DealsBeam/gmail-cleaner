import unittest
from unittest.mock import patch, MagicMock
import gmail_api

class TestGmailApi(unittest.TestCase):

    @patch('gmail_api.get_gmail_service')
    def test_delete_emails_by_sender_removes_sender(self, mock_get_gmail_service):
        # Mock the Gmail service
        mock_service = MagicMock()
        mock_get_gmail_service.return_value = (mock_service, None)

        # Mock the delete_scan_results list
        gmail_api.delete_scan_results = [
            {"email": "sender1@example.com", "msg_ids": ["1", "2"]},
            {"email": "sender2@example.com", "msg_ids": ["3", "4"]},
        ]

        # Call the function to be tested
        result = gmail_api.delete_emails_by_sender("sender1@example.com")

        # Assertions
        self.assertTrue(result["success"])
        self.assertEqual(len(gmail_api.delete_scan_results), 1)
        self.assertEqual(gmail_api.delete_scan_results[0]["email"], "sender2@example.com")

if __name__ == '__main__':
    unittest.main()
