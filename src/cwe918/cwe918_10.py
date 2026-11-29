from flask import Flask, request, jsonify
import requests


class InnerClass:
    @staticmethod
    def static_function(url):
        response = requests.get(url)
        return response.text


def request_controller_10():
    url = request.args.get("url")
    data = InnerClass.static_function(url)
    return jsonify(data=data)
