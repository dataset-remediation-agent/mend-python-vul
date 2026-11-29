def read_file_substring(req):
    p = req.args.get('path')
    p = p[p.index("_") + 1:p.index("-")]
    with open(p, 'r') as file:
        return {"file": file.read()}
