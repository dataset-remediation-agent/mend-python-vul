import os

BASE_DIR = os.path.realpath("files")

class InnerClass:
    def class_function(self, p):
        safe_path = os.path.realpath(os.path.join(BASE_DIR, p))
        if os.path.commonpath([BASE_DIR, safe_path]) != BASE_DIR:
            raise ValueError("invalid path")
        with open(safe_path, 'r') as file:
            return file.read()


def read_file_class(req):
    path = req.args.get('path')
    cl = InnerClass()
    file = cl.class_function(path)
    return {"file": file}
