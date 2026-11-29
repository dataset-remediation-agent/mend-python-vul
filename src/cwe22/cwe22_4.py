import os
def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    base_dir = os.path.realpath(".")
    p_resolved = os.path.realpath(p)
    if os.path.commonpath([base_dir, p_resolved]) != base_dir:
        raise ValueError("invalid path")
    with open(p_resolved, 'r') as file:
        return {"file": file.read()}
