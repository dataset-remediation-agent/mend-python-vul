from flask import request, jsonify
import pickle


def data_loader_03():
    user_input = request.data
    user_input = user_input + b" extra data"
    data = pickle.loads(user_input)
    return jsonify(data=data)
