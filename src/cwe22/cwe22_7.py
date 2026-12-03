import os
def read_file_ternary(req):
    p = req.args.get('path')
    file_path = p + "_concat" if req.args.get('valid') else p
    base_dir = os.path.realpath(os.getcwd())
    full_path = os.path.realpath(os.path.join(base_dir, file_path))
    if os.path.commonpath([base_dir, full_path]) != base_dir:
        raise ValueError("invalid file path")
    with open(full_path, 'r') as file:
        return {"file": file.read()}
