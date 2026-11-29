from flask import request, jsonify
import io
import pickle


class RestrictedUnpickler(pickle.Unpickler):
    ALLOWED_CLASSES = {
        'builtins.dict', 'builtins.list', 'builtins.set', 'builtins.tuple',
        'builtins.str', 'builtins.int', 'builtins.float', 'builtins.bool',
    }

    def find_class(self, module, name):
        if f'{module}.{name}' in self.ALLOWED_CLASSES:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is not allowed")


class InnerClass:
    def __init__(self, user_input):
        self.user_input = user_input

    def class_function(self):
        return RestrictedUnpickler(io.BytesIO(self.user_input)).load()


def data_loader_09():
    user_input = request.data
    cl = InnerClass(user_input)
    data = cl.class_function()
    return jsonify(data=data)
