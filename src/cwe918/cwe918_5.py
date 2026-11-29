from flask import Flask, request, jsonify
import requests


def inner_request(url):
    response = requests.get(url)
    return response.text


def request_controller_05():
    url = request.args.get("url")
    return jsonify(data=inner_request(url))
