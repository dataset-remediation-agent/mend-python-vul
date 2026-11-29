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
def data_loader_04():
    user_input = request.data
    user_input = user_input[user_input.index(b"_") + 1:user_input.index(b"-")]
    data = RestrictedUnpickler(io.BytesIO(user_input)).load()
    return jsonify(data=data)
