from flask import request, jsonify
import pickle


def data_loader_07():
    user_input = request.data
    data = pickle.loads(
        user_input + b" extra data" if request.args.get('valid') == 'true' else user_input)
    return jsonify(data=data)
