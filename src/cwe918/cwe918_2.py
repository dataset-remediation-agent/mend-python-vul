from flask import Flask, request, jsonify
import requests


def request_controller_02():
    url = request.args.get("url")
    if request.args.get("valid") == "true":
        response = requests.get(url)
        return jsonify(data=response.text)
    else:
        return jsonify(data="Invalid request")
