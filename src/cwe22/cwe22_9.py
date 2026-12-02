import os
class InnerClass:
    def __init__(self, p):
        self.p = p

        def class_function(self):
            base_dir = os.path.realpath(".")
            requested_path = os.path.realpath(self.p)
            if os.path.commonpath([base_dir, requested_path]) != base_dir:
                raise ValueError("invalid path")
            with open(requested_path, 'r') as file:
                return file.read()


def read_file_class_state(req):
    p = req.args.get('path')
    cl = InnerClass(p)
    file = cl.class_function()
    return {"file": file}
