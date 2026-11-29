import os

class InnerClass:
    def class_function(self, p):
        base = os.path.realpath(os.getcwd())  # no base directory in this code: use the working directory
        resolved = os.path.realpath(p)
        if os.path.commonpath([base, resolved]) != base:
            raise PermissionError('path outside the allowed directory')
        with open(resolved, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
