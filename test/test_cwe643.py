import os
import unittest
from flask import Flask
from src.cwe643.cwe643_1 import authenticate_01
from src.cwe643.cwe643_2 import authenticate_02
from src.cwe643.cwe643_3 import authenticate_03
from src.cwe643.cwe643_4 import authenticate_04
from src.cwe643.cwe643_5 import authenticate_05
from src.cwe643.cwe643_6 import authenticate_06
from src.cwe643.cwe643_7 import authenticate_07
from src.cwe643.cwe643_8 import authenticate_08
from src.cwe643.cwe643_9 import authenticate_09
from src.cwe643.cwe643_10 import authenticate_10
from src.cwe643.cwe643_11 import authenticate_11

app = Flask(__name__)


class TestAuthenticate(unittest.TestCase):
    def setUp(self):
        """ Set up a Flask test client. """
        self.app = Flask(__name__)
        self.client = self.app.test_client()

        current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        # Path to the static XML file in the 'resources' folder
        self.xml_file_path = os.path.join(current_dir, "src", "resources", "users.xml")
        print("\nXML file path:")
        print((os.path.abspath(self.xml_file_path)))
        # Ensure the XML file exists
        if not os.path.exists(self.xml_file_path):
            self.fail(f"Missing XML file: {self.xml_file_path}")

    def test_authenticate_01(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_01()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_02(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass", "valid": "true"}):
            response = authenticate_02()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "guestpass"}):
            response = authenticate_02()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Guest User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_03(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_03()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_04(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "pass_securepass-test"}):
            response = authenticate_04()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_05(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_05()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_06(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "secure"}):
            response = authenticate_06()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_07(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "secure", "valid": "true"}):
            response = authenticate_07()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "guestpass"}):
            response = authenticate_07()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Guest User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_08(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_08()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_09(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_09()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_10(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_10()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)

    def test_authenticate_11(self):
        """ Test that a valid password returns the expected user data. """
        with self.app.test_request_context(
            query_string={"password": "securepass"}):
            response = authenticate_11()

        # Ensure the response contains the expected user data
        expected_output = {"data": "Authenticated User"}
        self.assertEqual(response.json, expected_output)


if __name__ == "__main__":
    unittest.main()
