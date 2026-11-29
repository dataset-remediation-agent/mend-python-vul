from flask import request, jsonify
import pickle
import io




class RestrictedUnpickler(pickle.Unpickler):
    ALLOWED_CLASSES = {
        'builtins.dict', 'builtins.list', 'builtins.set', 'builtins.tuple',
        'builtins.str', 'builtins.int', 'builtins.float', 'builtins.bool',
    }

    def find_class(self, module, name):
        if f'{module}.{name}' in self.ALLOWED_CLASSES:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"Global '{module}.{name}' is not allowed")
def data_loader_02():
    user_input = request.data
    if request.args.get('valid') == 'true':
        data = RestrictedUnpickler(io.BytesIO(user_input)).load()
    else:
        data = {"message": "static data"}
    return jsonify(data=data)
