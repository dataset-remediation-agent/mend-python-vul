import os

class InnerClass:
    path_var = None

    @staticmethod
    def static_function():
        if InnerClass.path_var is None:
            raise ValueError("path_var is not set")
        base_dir = os.path.realpath(os.path.dirname(__file__))
        requested_path = os.path.realpath(os.path.join(base_dir, InnerClass.path_var))
        if os.path.commonpath([base_dir, requested_path]) != base_dir:
            raise ValueError("invalid file path")
        with open(requested_path, 'r') as file:
            return file.read()


def read_file_class_static_state(req):
    InnerClass.path_var = req.args.get('path')
    file = InnerClass.static_function()
    return {"file": file}
