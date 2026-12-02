import os
class InnerClass:
    def class_function(self, p):
        base_dir = os.path.realpath(os.getcwd())
        resolved_path = os.path.realpath(os.path.join(base_dir, p))
        if os.path.commonpath([base_dir, resolved_path]) != base_dir:
            raise ValueError("invalid file path")
        with open(resolved_path, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
