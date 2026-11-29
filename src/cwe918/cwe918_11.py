from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse


class InnerClass:
    url_var = None

    @staticmethod
    def static_function():
        # The hosts this endpoint is allowed to call: list the application's real ones.
        allowed_domains = {"example.com", "api.example.com"}
        url = InnerClass.url_var or ""
        try:
            parsed_url = urlparse(url)
        except ValueError:
            raise ValueError("Malformed URL")
        if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
            raise ValueError("Invalid or disallowed URL")
        response = requests.get(url)
        return response.text


def request_controller_11():
    InnerClass.url_var = request.args.get("url")
    data = InnerClass.static_function()
    return jsonify(data=data)
