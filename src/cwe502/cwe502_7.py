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


def data_loader_07():
    user_input = request.data
    payload = user_input + b" extra data" if request.args.get('valid') == 'true' else user_input
    data = RestrictedUnpickler(io.BytesIO(payload)).load()
    return jsonify(data=data)
