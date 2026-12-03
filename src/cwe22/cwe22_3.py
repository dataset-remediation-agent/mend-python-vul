import os

BASE_DIR = "./test_input"


def read_file_concat(req):
    p = req.args.get('path')
    if p is None:
        return {"file": "empty"}
    base = os.path.realpath(BASE_DIR)
    candidate = os.path.realpath(os.path.join(base, os.path.basename(p) + "_concat"))
    if os.path.commonpath([base, candidate]) != base:
        return {"file": "empty"}
    with open(candidate, 'r') as file:
        return {"file": file.read()}
