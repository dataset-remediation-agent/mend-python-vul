from flask import request, jsonify
import pickle


def data_loader_02():
    user_input = request.data
    if request.args.get('valid') == 'true':
        data = pickle.loads(user_input)
    else:
        data = {"message": "static data"}
    return jsonify(data=data)
