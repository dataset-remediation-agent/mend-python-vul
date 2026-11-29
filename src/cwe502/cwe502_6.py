from flask import request, jsonify
import pickle


def data_loader_06():
    user_input = request.data
    data = pickle.loads(user_input + b" extra data")
    return jsonify(data=data)
