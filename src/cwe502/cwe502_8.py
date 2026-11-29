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
    def class_function(self, user_input):
        return RestrictedUnpickler(io.BytesIO(user_input)).load()


def data_loader_08():
    user_input = request.data
    cl = InnerClass()
    data = cl.class_function(user_input)
    return jsonify(data=data)
