from flask import request, jsonify
import pickle


class InnerClass:
    def class_function(self, user_input):
        return pickle.loads(user_input)


def data_loader_08():
    user_input = request.data
    cl = InnerClass()
    data = cl.class_function(user_input)
    return jsonify(data=data)
