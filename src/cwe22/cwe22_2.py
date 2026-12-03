import os

BASE_DIR = os.path.realpath(os.path.dirname(__file__))

def read_file_branching(req):
    p = req.args.get('path')
    if not p:
        return {"file": "empty"}
    
    requested_path = os.path.realpath(os.path.join(BASE_DIR, p))
    # Ensure the requested path stays within the allowed base directory
    if os.path.commonpath([BASE_DIR, requested_path]) != BASE_DIR:
        return {"file": "empty"}
    
    if req.args.get('valid'):
        with open(requested_path, 'r') as file:
            return {"file": file.read()}
    else:
        return {"file": "empty"}
