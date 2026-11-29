from flask import request, jsonify
import pickle


class InnerClass:
    user_input_var = None

    @staticmethod
    def static_function():
        return pickle.loads(InnerClass.user_input_var)


def data_loader_11():
    InnerClass.user_input_var = request.data
    data = InnerClass.static_function()
    return jsonify(data=data)
