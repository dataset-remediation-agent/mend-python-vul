import os
class InnerClass:
    path_var = None

    @staticmethod
    def static_function():
        if InnerClass.path_var is None:
            raise ValueError("path_var is not set")
            base = os.path.realpath(os.getcwd())  # no base directory in this code: the working directory
            path = os.path.realpath(InnerClass.path_var)
            if not path.startswith(base + os.sep):
                raise PermissionError('path outside the allowed directory')
            with open(path, 'r') as file:
                return file.read()


def read_file_class_static_state(req):
    InnerClass.path_var = req.args.get('path')
    file = InnerClass.static_function()
    return {"file": file}
