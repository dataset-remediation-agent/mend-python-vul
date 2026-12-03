import os

class InnerClass:
    def __init__(self, p):
        self.p = p

        def class_function(self):
            # Resolve path and ensure it stays within the allowed base directory
            base_dir = os.path.realpath(os.getcwd())
            resolved_path = os.path.realpath(os.path.join(base_dir, self.p))
            if os.path.commonpath([base_dir, resolved_path]) != base_dir:
                raise ValueError("invalid path")
        
            with open(resolved_path, 'r') as file:
                return file.read()


def read_file_class_state(req):
    p = req.args.get('path')
    cl = InnerClass(p)
    file = cl.class_function()
    return {"file": file}
