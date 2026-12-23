import os


def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    base = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..', 'files'))
    # Accept both names relative to the data folder and paths prefixed with files/.
    if p.startswith('files' + os.sep):
        p = p[len('files' + os.sep):]
    if not p or '\x00' in p:
        return {'error': 'Invalid file path'}, 400
    resolved_path = os.path.realpath(os.path.join(base, p))
    if not resolved_path.startswith(base + os.sep):
        return {'error': 'Invalid file path'}, 400
    with open(resolved_path, 'r') as file:
        return {"file": file.read()}
