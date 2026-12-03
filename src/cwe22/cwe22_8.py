import os
class InnerClass:
    def class_function(self, p):
        base_dir = os.path.realpath(".")
        resolved_path = os.path.realpath(p)
        if os.path.commonpath([base_dir, resolved_path]) != base_dir:
            raise ValueError("invalid path")
        with open(resolved_path, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
