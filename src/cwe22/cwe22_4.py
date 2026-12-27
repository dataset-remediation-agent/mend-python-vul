import os


def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    files_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'files')
    base = os.path.realpath(files_dir)
    if p.startswith('files/'):
        p = p[len('files/'):]
    if not p or '\x00' in p:
        return {'error': 'Invalid file path'}, 400
    safe_path = os.path.realpath(os.path.join(base, p))
    if not safe_path.startswith(base + os.sep):
        return {'error': 'Invalid file path'}, 400
    with open(safe_path, 'r') as file:
        return {"file": file.read()}
