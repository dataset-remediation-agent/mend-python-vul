import os
def read_file_inplace_concat(req):
    p = req.args.get('path')
    base_dir = os.getcwd()
    full_path = os.path.realpath(os.path.join(base_dir, p + "_concat"))
    base_dir = os.path.realpath(base_dir)
    if os.path.commonpath([base_dir, full_path]) != base_dir:
        raise ValueError("invalid path")
    with open(full_path, 'r') as file:
        return {"file": file.read()}
