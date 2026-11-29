import unittest
from unittest.mock import Mock

from src.cwe79.cwe79_1 import response_send_code
from src.cwe79.cwe79_2 import response_send_code_branching
from src.cwe79.cwe79_3 import response_send_code_concat
from src.cwe79.cwe79_4 import response_send_code_substring
from src.cwe79.cwe79_5 import response_send_code_call_chain
from src.cwe79.cwe79_6 import response_send_code_inplace_concat
from src.cwe79.cwe79_7 import response_send_code_ternary
from src.cwe79.cwe79_8 import response_send_code_class
from src.cwe79.cwe79_9 import response_send_code_class_state
from src.cwe79.cwe79_10 import response_send_code_class_static
from src.cwe79.cwe79_11 import response_send_code_class_static_state


class TestResponseSendCode(unittest.TestCase):

    def test_response_send_code_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_branching_xss(self):
        req = Mock()
        req.args = {'code': 'Code here', 'valid': True}

        response = response_send_code_branching(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_concat_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_concat(req)
        self.assertEqual(response, 'Code here extra text')

    def test_response_send_code_substring_xss(self):
        req = Mock()
        req.args = {'code': 'prefix_Code here-suffix'}

        response = response_send_code_substring(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_call_chain_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_call_chain(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_inplace_concat_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_inplace_concat(req)
        self.assertEqual(response, 'Code here extra text')

    def test_response_send_code_ternary_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_ternary(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_class_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_class(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_class_state_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_class_state(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_class_static_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_class_static(req)
        self.assertEqual(response, 'Code here')

    def test_response_send_code_class_static_state_xss(self):
        req = Mock()
        req.args = {'code': 'Code here'}

        response = response_send_code_class_static_state(req)
        self.assertEqual(response, 'Code here')


if __name__ == '__main__':
    unittest.main()
