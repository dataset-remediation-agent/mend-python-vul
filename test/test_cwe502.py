import pickle
import unittest
from unittest.mock import patch
from flask import Flask
from src.cwe502.cwe502_1 import data_loader_01
from src.cwe502.cwe502_2 import data_loader_02
from src.cwe502.cwe502_3 import data_loader_03
from src.cwe502.cwe502_4 import data_loader_04
from src.cwe502.cwe502_5 import data_loader_05
from src.cwe502.cwe502_6 import data_loader_06
from src.cwe502.cwe502_7 import data_loader_07
from src.cwe502.cwe502_8 import data_loader_08
from src.cwe502.cwe502_9 import data_loader_09
from src.cwe502.cwe502_10 import data_loader_10
from src.cwe502.cwe502_11 import data_loader_11

app = Flask(__name__)


class TestUntrustedData(unittest.TestCase):
    def test_data_loader_01(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_01()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_02(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data, query_string={'valid': 'true'}):
            response = data_loader_02()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

        with app.test_request_context(data=pickled_data):
            response = data_loader_02()
            self.assertEqual(response.json["data"], {"message": "static data"})

    def test_data_loader_03(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_03()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_04(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)
        data_with_prefix_and_suffix = b"prefix_" + pickled_data + b"-suffix"

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=data_with_prefix_and_suffix):
            response = data_loader_04()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_05(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_05()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_06(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_06()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_07(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data, query_string={'valid': 'true'}):
            response = data_loader_07()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_07()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_08(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_08()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_09(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_09()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_10(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_10()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)

    def test_data_loader_11(self):
        # Create a test data object.
        original_data = {"message": "hello", "numbers": [1, 2, 3]}
        # Pickle the object.
        pickled_data = pickle.dumps(original_data)

        # Use Flask's test_request_context to simulate an HTTP request with the pickled data.
        with app.test_request_context(method="POST", data=pickled_data):
            response = data_loader_11()
            # The response is a Flask Response object from jsonify.
            # Extract the JSON data.
            result = response.get_json()
            # Verify that the unpickled data matches the original object.
            self.assertEqual(result["data"], original_data)


if __name__ == "__main__":
    unittest.main()
