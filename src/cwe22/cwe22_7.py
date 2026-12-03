import os
def read_file_ternary(req):
    p = req.args.get('path')
    file_path = p + "_concat" if req.args.get('valid') else p
    base_dir = os.path.realpath(os.getcwd())
    resolved_path = os.path.realpath(file_path)
    if os.path.commonpath([base_dir, resolved_path]) != base_dir:
        raise ValueError("invalid file path")
    with open(resolved_path, 'r') as file:
        return {"file": file.read()}
