import os

BASE_DIR = os.path.realpath("files")

def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    full_path = os.path.realpath(os.path.join(BASE_DIR, p))
    if os.path.commonpath([BASE_DIR, full_path]) != BASE_DIR:
        return {"file": ""}
    with open(full_path, 'r') as file:
        return {"file": file.read()}
