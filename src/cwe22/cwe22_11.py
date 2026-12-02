import os
class InnerClass:
    path_var = None

    @staticmethod
    def static_function():
        if InnerClass.path_var is None:
            raise ValueError("path_var is not set")
            base_dir = os.path.realpath("./")
            resolved_path = os.path.realpath(InnerClass.path_var)
            if os.path.commonpath([base_dir, resolved_path]) != base_dir:
                raise ValueError("invalid path")
            with open(resolved_path, 'r') as file:
                return file.read()


def read_file_class_static_state(req):
    InnerClass.path_var = req.args.get('path')
    file = InnerClass.static_function()
    return {"file": file}
