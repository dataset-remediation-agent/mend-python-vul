import os
class InnerClass:
    @staticmethod
    def static_function(p):
        base_dir = os.path.realpath(".")
        target_path = os.path.realpath(p)
        if os.path.commonpath([base_dir, target_path]) != base_dir:
            raise ValueError("invalid path")
        with open(target_path, 'r') as file:
            return file.read()


def read_file_class_static(req):
    p = req.args.get('path')
    file = InnerClass.static_function(p)
    return {"file": file}
