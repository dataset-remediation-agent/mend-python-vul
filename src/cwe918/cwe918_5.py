from flask import Flask, request, jsonify
from urllib.parse import urlparse
import requests


def inner_request(url):
    # The hosts this endpoint is allowed to call: list the application's real ones.
    allowed_domains = {"example.com", "api.example.com"}
    try:
        parsed_url = urlparse(url or "")
    except ValueError:
        raise ValueError("Malformed URL")
    if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
        raise ValueError("Invalid or disallowed URL")
    response = requests.get(parsed_url.geturl())
    return response.text


def request_controller_05():
    url = request.args.get("url")
    return jsonify(data=inner_request(url))
