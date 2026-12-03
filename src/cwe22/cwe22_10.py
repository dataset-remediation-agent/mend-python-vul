import os


class InnerClass:
    @staticmethod
    def static_function(p):
        base_dir = os.path.realpath(os.path.dirname(__file__))
        requested_path = os.path.realpath(os.path.join(base_dir, p))
        if os.path.commonpath([base_dir, requested_path]) != base_dir:
            raise ValueError("invalid path")
        with open(requested_path, 'r') as file:
            return file.read()


def read_file_class_static(req):
    p = req.args.get('path')
    file = InnerClass.static_function(p)
    return {"file": file}
