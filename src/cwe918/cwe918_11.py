from flask import Flask, request, jsonify
import requests


class InnerClass:
    url_var = None

    @staticmethod
    def static_function():
        response = requests.get(InnerClass.url_var)
        return response.text


def request_controller_11():
    InnerClass.url_var = request.args.get("url")
    data = InnerClass.static_function()
    return jsonify(data=data)
