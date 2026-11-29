from flask import request, jsonify
import pickle


def inner_call(user_input):
    return pickle.loads(user_input)


def data_loader_05():
    user_input = request.data
    data = inner_call(user_input)
    return jsonify(data=data)
