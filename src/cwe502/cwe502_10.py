from flask import request, jsonify
import pickle


class InnerClass:
    @staticmethod
    def static_function(user_input):
        return pickle.loads(user_input)


def data_loader_10():
    user_input = request.data
    data = InnerClass.static_function(user_input)
    return jsonify(data=data)
