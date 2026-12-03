import os
def read_file_inplace_concat(req):
    p = req.args.get('path')
    base_dir = os.path.realpath(".")
    requested_path = os.path.realpath(os.path.join(base_dir, p + "_concat"))
    if os.path.commonpath([base_dir, requested_path]) != base_dir:
        raise ValueError("Invalid path")
    with open(requested_path, 'r') as file:
        return {"file": file.read()}
