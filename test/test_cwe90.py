# import unittest
# from unittest.mock import patch
# from flask import Flask
# from src.cwe90.cwe90_1 import ldap_query
# from src.cwe90.cwe90_2 import ldap_branching
# from src.cwe90.cwe90_3 import ldap_concat
# from src.cwe90.cwe90_4 import ldap_substring
# from src.cwe90.cwe90_5 import ldap_call_chain
# from src.cwe90.cwe90_6 import ldap_inplace_concat
# from src.cwe90.cwe90_7 import ldap_ternary
# from src.cwe90.cwe90_8 import ldap_class
# from src.cwe90.cwe90_9 import ldap_class_state
# from src.cwe90.cwe90_10 import ldap_class_static
# from src.cwe90.cwe90_11 import ldap_class_static_state
#
# app = Flask(__name__)
#
#
# class TestLDAP(unittest.TestCase):
#     @patch('ldap.initialize')
#     def test_ldap(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_query()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_branching(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example&valid=true'):
#             response = ldap_branching()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#         mock_conn.search_s.reset_mock()
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_branching()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=default", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_concat(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_concat()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=exampleextra", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_substring(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=prefix_example-suffix'):
#             response = ldap_substring()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_call_chain(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_call_chain()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_inplace_concat(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_inplace_concat()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=exampleextra", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_ternary(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example&valid=true'):
#             response = ldap_ternary()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=exampleextra", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#         mock_conn.search_s.reset_mock()
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_ternary()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=default", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_class(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_class()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_class_state(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_class_state()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_class_static(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_class_static()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#     @patch('ldap.initialize')
#     def test_ldap_class_static_state(self, mock_ldap):
#         mock_conn = mock_ldap.return_value
#         mock_conn.SCOPE_SUBTREE = 2
#         mock_conn.search_s.return_value = ["result1"]
#
#         with app.test_request_context('/?username=test_user&dc=example'):
#             response = ldap_class_static_state()
#             self.assertEqual(response.json["data"], ["result1"])
#             mock_conn.search_s.assert_called_once_with(
#                 "dc=example", mock_conn.SCOPE_SUBTREE, "(uid=test_user)"
#             )
#
#
# if __name__ == "__main__":
#     unittest.main()
