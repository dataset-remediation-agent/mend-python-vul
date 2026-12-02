import os
def read_file_concat(req):
    p = req.args.get('path')
    p = p + "_concat"
    base_dir = os.path.realpath(os.getcwd())
    full_path = os.path.realpath(os.path.join(base_dir, p))
    if os.path.commonpath([base_dir, full_path]) != base_dir:
        raise ValueError("Invalid file path")
    with open(full_path, 'r') as file:
        return {"file": file.read()}
