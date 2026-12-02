import os
def read_file_branching(req):
    p = req.args.get('path')

    if req.args.get('valid'):
        base_dir = os.path.realpath(".")
        requested_path = os.path.realpath(os.path.join(base_dir, p))
        if os.path.commonpath([base_dir, requested_path]) != base_dir:
            raise ValueError("invalid file path")
        with open(requested_path, 'r') as file:
            return {"file": file.read()}
    else:
        return {"file": "empty"}
