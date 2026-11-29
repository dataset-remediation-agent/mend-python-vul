from flask import Flask, request, jsonify
from urllib.parse import urlparse
import requests


def request_controller_07():
    url = request.args.get("url")
    # The hosts this endpoint is allowed to call: list the application's real ones.
    allowed_domains = {"example.com", "api.example.com"}
    final_url = url + " extra" if request.args.get("valid") else url
    try:
        parsed_url = urlparse(final_url or "")
    except ValueError:
        return jsonify(error="Malformed URL"), 400
    if parsed_url.scheme not in ("http", "https") or parsed_url.hostname not in allowed_domains:
        return jsonify(error="Invalid or disallowed URL"), 400
    response = requests.get(parsed_url.geturl())
    return jsonify(data=response.text)
