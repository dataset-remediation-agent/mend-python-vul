import unittest
from unittest.mock import Mock, patch
from src.cwe117.cwe117_1 import console_log
from src.cwe117.cwe117_2 import console_log_branching
from src.cwe117.cwe117_3 import console_log_concat
from src.cwe117.cwe117_4 import console_log_substring
from src.cwe117.cwe117_5 import console_log_call_chain
from src.cwe117.cwe117_6 import console_log_inplace_concat
from src.cwe117.cwe117_7 import console_log_ternary
from src.cwe117.cwe117_8 import console_log_class
from src.cwe117.cwe117_9 import console_log_class_state
from src.cwe117.cwe117_10 import console_log_class_static
from src.cwe117.cwe117_11 import console_log_class_static_state


class TestLogMessage(unittest.TestCase):
    @patch('logging.Logger.info')
    def test_console_log(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_branching(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_branching(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_concat(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_concat(req)

        mock_info.assert_called_once_with("Test log message extra text")

    @patch('logging.Logger.info')
    def test_console_log_substring(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="prefix_content-suffix")

        console_log_substring(req)

        mock_info.assert_called_once_with("content")

    @patch('logging.Logger.info')
    def test_console_log_call_chain(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_call_chain(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_inplace_concat(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_inplace_concat(req)

        mock_info.assert_called_once_with("Test log message extra text")

    @patch('logging.Logger.info')
    def test_console_log_ternary(self, mock_info):
        req = Mock()
        req.args.get = Mock(
            side_effect=lambda key: "Test log message" if key == "text" else True)

        console_log_ternary(req)
        mock_info.assert_called_once_with("Test log message extra text")
        mock_info.reset_mock()
        req.args.get = Mock(
            side_effect=lambda key: "Test log message" if key == "text" else False)

        console_log_ternary(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_class(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_class(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_class_state(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_class_state(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_class_static(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_class_static(req)

        mock_info.assert_called_once_with("Test log message")

    @patch('logging.Logger.info')
    def test_console_log_class_static_state(self, mock_info):
        req = Mock()
        req.args.get = Mock(return_value="Test log message")

        console_log_class_static_state(req)

        mock_info.assert_called_once_with("Test log message")
