from flask import Flask, request, jsonify
import requests
from urllib.parse import urlparse


class InnerClass:
    def class_function(self, url):
        response = requests.get(url)
        return response.text


        def request_controller_08():
            url = request.args.get("url")
            # The hosts this endpoint is allowed to call: list the application's real ones.
            allowed_domains = {"example.com", "api.example.com"}
            try:
                parsed_url = urlparse(url or "")
            except ValueError:
                return jsonify(error="Malformed URL"), 400
            if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
                return jsonify(error="Invalid or disallowed URL"), 400
            cl = InnerClass()
            data = cl.class_function(parsed_url.geturl())
            return jsonify(data=data)
