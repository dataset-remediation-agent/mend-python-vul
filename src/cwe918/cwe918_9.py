from flask import Flask, request, jsonify
import requests


class InnerClass:
    def __init__(self, url):
        self.url = url

    def class_function(self):
        response = requests.get(self.url)
        return response.text


def request_controller_09():
    url = request.args.get("url")
    cl = InnerClass(url)
    data = cl.class_function()
    return jsonify(data=data)
