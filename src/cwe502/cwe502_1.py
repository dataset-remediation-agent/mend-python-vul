from flask import request, jsonify
import pickle


def data_loader_01():
    user_input = request.data
    data = pickle.loads(user_input)
    return jsonify(data=data)
