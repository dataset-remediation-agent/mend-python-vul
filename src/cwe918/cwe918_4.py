from flask import Flask, request, jsonify
import requests


def request_controller_04():
    url = request.args.get("url")
    url = url[url.index("_") + 1:url.index("-")]
    response = requests.get(url)
    return jsonify(data=response.text)
