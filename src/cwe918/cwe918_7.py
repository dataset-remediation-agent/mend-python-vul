from flask import Flask, request, jsonify
import requests


def request_controller_07():
    url = request.args.get("url")
    response = requests.get(
        url + " extra" if request.args.get("valid") else url)
    return jsonify(data=response.text)
