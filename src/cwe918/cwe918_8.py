from flask import Flask, request, jsonify
import requests


class InnerClass:
    def class_function(self, url):
        response = requests.get(url)
        return response.text


def request_controller_08():
    url = request.args.get("url")
    cl = InnerClass()
    data = cl.class_function(url)
    return jsonify(data=data)
