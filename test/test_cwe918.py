import unittest
from unittest.mock import patch
from flask import Flask
from src.cwe918.cwe918_1 import request_controller_01
from src.cwe918.cwe918_2 import request_controller_02
from src.cwe918.cwe918_3 import request_controller_03
from src.cwe918.cwe918_4 import request_controller_04
from src.cwe918.cwe918_5 import request_controller_05
from src.cwe918.cwe918_6 import request_controller_06
from src.cwe918.cwe918_7 import request_controller_07
from src.cwe918.cwe918_8 import request_controller_08
from src.cwe918.cwe918_9 import request_controller_09
from src.cwe918.cwe918_10 import request_controller_10
from src.cwe918.cwe918_11 import request_controller_11


app = Flask(__name__)


class TestRequestForgery(unittest.TestCase):
    @patch('requests.get')
    def test_request_forgery(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_01()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_branching(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com&valid=true'):
            response = request_controller_02()
            self.assertEqual(response.json["data"], "Mocked response")

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_02()
            self.assertEqual(response.json["data"], "Invalid request")

    @patch('requests.get')
    def test_request_forgery_concat(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_03()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_substring(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=prefix_http://example.com-suffix'):
            response = request_controller_04()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_call_chain(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_05()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_inplace_concat(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_06()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_ternary(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com&valid=true'):
            response = request_controller_07()
            self.assertEqual(response.json["data"], "Mocked response")

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_07()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_class(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_08()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_class_state(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_09()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_class_static(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_10()
            self.assertEqual(response.json["data"], "Mocked response")

    @patch('requests.get')
    def test_request_forgery_class_static_state(self, mock_get):
        mock_get.return_value.text = "Mocked response"

        with app.test_request_context('/?url=http://example.com'):
            response = request_controller_11()
            self.assertEqual(response.json["data"], "Mocked response")


if __name__ == "__main__":
    unittest.main()
