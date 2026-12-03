import os
def read_file_branching(req):
    p = req.args.get('path')

    if req.args.get('valid'):
        base_dir = os.path.realpath(".")
        resolved_path = os.path.realpath(p)
        if os.path.commonpath([base_dir, resolved_path]) != base_dir:
            return {"file": "empty"}
        with open(resolved_path, 'r') as file:
            return {"file": file.read()}
    else:
        return {"file": "empty"}
