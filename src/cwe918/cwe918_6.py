from flask import Flask, request, jsonify
import requests


def request_controller_06():
    url = request.args.get("url")
    response = requests.get(url + " extra")
    return jsonify(data=response.text)
