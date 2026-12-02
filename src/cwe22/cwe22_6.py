import os
def read_file_inplace_concat(req):
    p = req.args.get('path')
    safe_base = os.path.realpath(os.getcwd())
    target_path = os.path.realpath(os.path.join(safe_base, p + "_concat"))
    if not target_path.startswith(safe_base + os.sep):
        raise PermissionError("path outside the allowed directory")
    with open(target_path, 'r') as file:
        return {"file": file.read()}
