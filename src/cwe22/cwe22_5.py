import os
def read_file_call_chain(req):
    p = req.args.get('path')
    return inner_call(p)


def inner_call(p):
    base_dir = os.path.realpath(".")
    target_path = os.path.realpath(p)
    if os.path.commonpath([base_dir, target_path]) != base_dir:
        raise ValueError("invalid path")
    with open(target_path, 'r') as file:
        return {"file": file.read()}
