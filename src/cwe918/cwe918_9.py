from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse


class InnerClass:
    def __init__(self, url):
        self.url = url

        def class_function(self):
            # Only allow requests to specific hosts over HTTP(S)
            allowed_domains = {"example.com", "api.example.com"}
            try:
                parsed_url = urlparse(self.url or "")
            except ValueError:
                raise ValueError("Malformed URL")
            if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
                raise ValueError("Invalid or disallowed URL")
            response = requests.get(parsed_url.geturl())
        return response.text


def request_controller_09():
    url = request.args.get("url")
    cl = InnerClass(url)
    data = cl.class_function()
    return jsonify(data=data)
