from flask import Flask, request, jsonify
import requests


def request_controller_01():
    url = request.args.get("url")
    response = requests.get(url)
    return jsonify(data=response.text)
