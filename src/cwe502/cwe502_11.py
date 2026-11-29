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
    user_input_var = None

    @staticmethod
    def static_function():
        return RestrictedUnpickler(io.BytesIO(InnerClass.user_input_var)).load()


def data_loader_11():
    InnerClass.user_input_var = request.data
    data = InnerClass.static_function()
    return jsonify(data=data)
