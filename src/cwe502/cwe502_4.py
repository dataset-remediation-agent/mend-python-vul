from flask import request, jsonify
import pickle


def data_loader_04():
    user_input = request.data
    user_input = user_input[user_input.index(b"_") + 1:user_input.index(b"-")]
    data = pickle.loads(user_input)
    return jsonify(data=data)
