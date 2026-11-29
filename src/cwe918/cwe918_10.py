from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse


class InnerClass:
    @staticmethod
    def static_function(url):
        # The hosts this endpoint is allowed to call: list the application's real ones.
        allowed_domains = {"example.com", "api.example.com"}
        try:
            parsed_url = urlparse(url or "")
        except ValueError:
            # Let the caller decide how to handle malformed URLs
            raise ValueError("Malformed URL")
        if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
            raise ValueError("Invalid or disallowed URL")
        response = requests.get(url)
        return response.text


def request_controller_10():
    url = request.args.get("url")
    data = InnerClass.static_function(url)
    return jsonify(data=data)
