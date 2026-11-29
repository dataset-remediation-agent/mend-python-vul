import os
def read_file_concat(req):
    p = req.args.get('path')
    p = p + "_concat"
    base_dir = os.path.realpath('.')
    file_path = os.path.realpath(os.path.join(base_dir, p))
    if os.path.commonpath([base_dir, file_path]) != base_dir:
        raise ValueError("invalid path")
    with open(file_path, 'r') as file:
        return {"file": file.read()}
