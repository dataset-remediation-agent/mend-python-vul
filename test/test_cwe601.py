import unittest
from unittest.mock import Mock
from src.cwe601.cwe601_1 import redirect_to_url
from src.cwe601.cwe601_2 import redirect_to_url_branching
from src.cwe601.cwe601_3 import redirect_to_url_concat
from src.cwe601.cwe601_4 import redirect_to_url_substring
from src.cwe601.cwe601_5 import redirect_to_url_call_chain
from src.cwe601.cwe601_6 import redirect_to_url_inplace_concat
from src.cwe601.cwe601_7 import redirect_to_url_ternary
from src.cwe601.cwe601_8 import redirect_to_url_class
from src.cwe601.cwe601_9 import redirect_to_url_class_state
from src.cwe601.cwe601_10 import redirect_to_url_class_static
from src.cwe601.cwe601_11 import redirect_to_url_class_static_state


class TestRedirectToUrl(unittest.TestCase):

    def test_redirect_to_url(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_branching(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_branching(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_concat(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_concat(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1/update")

    def test_redirect_to_url_concat(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_concat(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1/update")

    def test_redirect_to_url_substring(self):
        req = Mock()
        req.args.get = Mock(return_value="prefix_user-1")

        result = redirect_to_url_substring(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "user")

    def test_redirect_to_url_call_chain(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_call_chain(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_inplace_concat(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_inplace_concat(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1/update")

    def test_redirect_to_url_ternary(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_ternary(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_ternary(self):
        req = Mock()
        req.args.get = Mock(
            side_effect=lambda key: "/user/1" if key == "url" else True)

        result = redirect_to_url_ternary(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1/delete")

        req.args.get = Mock(
            side_effect=lambda key: "/user/1" if key == "url" else False)

        result = redirect_to_url_ternary(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_class(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_class(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_class_state(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_class_state(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_class_static(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_class_static(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")

    def test_redirect_to_url_class_static_state(self):
        req = Mock()
        req.args.get = Mock(return_value="/user/1")

        result = redirect_to_url_class_static_state(req)

        self.assertEqual(result.status_code, 302)
        self.assertEqual(result.location, "/user/1")


if __name__ == '__main__':
    unittest.main()
