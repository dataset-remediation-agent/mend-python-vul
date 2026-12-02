import os

def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    base_dir = os.path.realpath(".")
    resolved_path = os.path.realpath(os.path.join(base_dir, p))
    if os.path.commonpath([base_dir, resolved_path]) != base_dir:
        raise ValueError("invalid file path")
    with open(resolved_path, 'r') as file:
        return {"file": file.read()}
