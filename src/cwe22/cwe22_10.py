import os
class InnerClass:
    @staticmethod
    def static_function(p):
        base_dir = os.path.realpath(".")
        full_path = os.path.realpath(os.path.join(base_dir, p))
        if os.path.commonpath([base_dir, full_path]) != base_dir:
            raise ValueError("invalid path")
        with open(full_path, 'r') as file:
            return file.read()


def read_file_class_static(req):
    p = req.args.get('path')
    file = InnerClass.static_function(p)
    return {"file": file}
