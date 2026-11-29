import unittest
from unittest.mock import patch
from flask import Flask
from src.cwe78.cwe78_1 import command_execution_01
from src.cwe78.cwe78_2 import command_execution_02
from src.cwe78.cwe78_3 import command_execution_03
from src.cwe78.cwe78_4 import command_execution_04
from src.cwe78.cwe78_5 import command_execution_05
from src.cwe78.cwe78_6 import command_execution_06
from src.cwe78.cwe78_7 import command_execution_07
from src.cwe78.cwe78_8 import command_execution_08
from src.cwe78.cwe78_9 import command_execution_09
from src.cwe78.cwe78_10 import command_execution_10
from src.cwe78.cwe78_11 import command_execution_11


app = Flask(__name__)


class TestCommandExecution(unittest.TestCase):
    def test_command_execution(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_01()
            self.assertEqual(exit_code, 0)

    def test_command_execution_branching(self):
        with app.test_request_context(data={'action': 'run', 'valid': 'true'}):
            exit_code = command_execution_02()
            self.assertEqual(exit_code, 0)

        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_02()
            self.assertEqual(exit_code, 0)

    def test_command_execution_concat(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_03()
            self.assertEqual(exit_code, 0)

    def test_command_execution_substring(self):
        with app.test_request_context(data={'action': 'run_this-action'}):
            exit_code = command_execution_04()
            self.assertEqual(exit_code, 0)

    def test_command_execution_call_chain(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_05()
            self.assertEqual(exit_code, 0)

    def test_command_execution_inplace_concat(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_06()
            self.assertEqual(exit_code, 0)

    def test_command_execution_ternary(self):
        with app.test_request_context(data={'action': 'run', 'valid': 'true'}):
            exit_code = command_execution_07()
            self.assertEqual(exit_code, 0)

        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_07()
            self.assertEqual(exit_code, 0)

    def test_command_execution_class(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_08()
            self.assertEqual(exit_code, 0)

    def test_command_execution_class_state(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_09()
            self.assertEqual(exit_code, 0)

    def test_command_execution_class_static(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_10()
            self.assertEqual(exit_code, 0)

    def test_command_execution_class_static_state(self):
        with app.test_request_context(data={'action': 'run'}):
            exit_code = command_execution_11()
            self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
