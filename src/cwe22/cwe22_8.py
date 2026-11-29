import os
class InnerClass:
    def class_function(self, p):
        base = os.path.realpath('files')
        resolved_path = os.path.realpath(p)
        if os.path.commonpath([base, resolved_path]) != base:
            raise PermissionError('path outside the allowed directory')
        with open(resolved_path, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
