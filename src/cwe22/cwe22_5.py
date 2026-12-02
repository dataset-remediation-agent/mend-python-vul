import os
def read_file_call_chain(req):
    p = req.args.get('path')
    return inner_call(p)


    def inner_call(p):
        base_dir = os.path.realpath(".")
        resolved_path = os.path.realpath(os.path.join(base_dir, p))
        if os.path.commonpath([base_dir, resolved_path]) != base_dir:
            raise ValueError("Invalid file path")
        with open(resolved_path, 'r') as file:
            return {"file": file.read()}
