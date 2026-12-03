import os

BASE_DIR = os.path.realpath('.')

def inner_call(p):
    path = os.path.realpath(p)
    if os.path.commonpath([BASE_DIR, path]) != BASE_DIR:
        raise ValueError("invalid path")
    with open(path, 'r') as file:
        return {"file": file.read()}


def read_file_call_chain(req):
    p = req.args.get('path')
    return inner_call(p)
