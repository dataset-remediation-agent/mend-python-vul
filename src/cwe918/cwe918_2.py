from flask import Flask, request, jsonify
from urllib.parse import urlparse
import requests


def request_controller_02():
    url = request.args.get("url")
    if request.args.get("valid") == "true":
        # The hosts this endpoint is allowed to call: list the application's real ones.
        allowed_domains = {"example.com", "api.example.com"}
        try:
            parsed_url = urlparse(url or "")
        except ValueError:
            return jsonify(error="Malformed URL"), 400
        if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
            return jsonify(error="Invalid or disallowed URL"), 400
        response = requests.get(parsed_url.geturl())
        return jsonify(data=response.text)
    else:
        return jsonify(data="Invalid request")
