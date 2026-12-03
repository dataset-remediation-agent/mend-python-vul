import os
def read_file_inplace_concat(req):
    p = req.args.get('path')
    base_dir = os.path.realpath(os.getcwd())
    target_path = os.path.realpath(os.path.join(base_dir, p + "_concat"))
    if os.path.commonpath([base_dir, target_path]) != base_dir:
        raise ValueError("invalid path")
    with open(target_path, 'r') as file:
        return {"file": file.read()}
