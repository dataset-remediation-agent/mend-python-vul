import unittest
from unittest.mock import Mock, patch
from src.cwe22.cwe22_1 import read_file
from src.cwe22.cwe22_2 import read_file_branching
from src.cwe22.cwe22_3 import read_file_concat
from src.cwe22.cwe22_4 import read_file_substring
from src.cwe22.cwe22_5 import read_file_call_chain
from src.cwe22.cwe22_6 import read_file_inplace_concat
from src.cwe22.cwe22_7 import read_file_ternary
from src.cwe22.cwe22_8 import read_file_class
from src.cwe22.cwe22_9 import read_file_class_state
from src.cwe22.cwe22_10 import read_file_class_static
from src.cwe22.cwe22_11 import read_file_class_static_state


class TestReadFile(unittest.TestCase):

    @patch('builtins.open', unittest.mock.mock_open(read_data='read file'))
    def test_read_file(self):
        req = Mock()
        req.args = {'path': './test_input/file1'}

        response = read_file(req)
        self.assertEqual(response['file'], 'read file')

    @patch('builtins.open', unittest.mock.mock_open(read_data='branching'))
    def test_read_file_branching(self):
        req = Mock()
        req.args = {'path': './test_input/file1', 'valid': True}

        response = read_file_branching(req)
        self.assertEqual(response['file'], 'branching')

    @patch('builtins.open', unittest.mock.mock_open(read_data='concat'))
    def test_read_file_concat(self):
        req = Mock()
        req.args = {'path': './test_input/file1'}

        response = read_file_concat(req)
        self.assertEqual(response['file'], 'concat')

    @patch('builtins.open', unittest.mock.mock_open(read_data='substring'))
    def test_read_file_substring(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_substring(req)
        self.assertEqual(response['file'], 'substring')

    @patch('builtins.open', unittest.mock.mock_open(read_data='callchain'))
    def test_read_file_call_chain(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_call_chain(req)
        self.assertEqual(response['file'], 'callchain')

    @patch('builtins.open', unittest.mock.mock_open(read_data='inplaceconcat'))
    def test_read_file_inplace_concat(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_inplace_concat(req)
        self.assertEqual(response['file'], 'inplaceconcat')

    @patch('builtins.open', unittest.mock.mock_open(read_data='ternary'))
    def test_read_file_ternary(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_ternary(req)
        self.assertEqual(response['file'], 'ternary')

    @patch('builtins.open', unittest.mock.mock_open(read_data='class'))
    def test_read_file_class(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_class(req)
        self.assertEqual(response['file'], 'class')

    @patch('builtins.open', unittest.mock.mock_open(read_data='class_state'))
    def test_read_file_class_state(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_class_state(req)
        self.assertEqual(response['file'], 'class_state')

    @patch('builtins.open', unittest.mock.mock_open(read_data='class_static'))
    def test_read_file_class_static(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_class_static(req)
        self.assertEqual(response['file'], 'class_static')

    @patch('builtins.open', unittest.mock.mock_open(read_data='class_static_state'))
    def test_read_file_class_static_state(self):
        req = Mock()
        req.args = {'path': './test_input/example_path-concat'}

        response = read_file_class_static_state(req)
        self.assertEqual(response['file'], 'class_static_state')


if __name__ == '__main__':
    unittest.main()
