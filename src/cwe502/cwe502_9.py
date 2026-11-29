from flask import request, jsonify
import pickle


class InnerClass:
    def __init__(self, user_input):
        self.user_input = user_input

    def class_function(self):
        return pickle.loads(self.user_input)


def data_loader_09():
    user_input = request.data
    cl = InnerClass(user_input)
    data = cl.class_function()
    return jsonify(data=data)
