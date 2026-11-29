from flask import Flask, request, jsonify
import requests


def request_controller_03():
    url = request.args.get("url")
    url = url + " extra"
    response = requests.get(url)
    return jsonify(data=response.text)
