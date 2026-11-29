def read_file(req):
    p = req.args.get('path')
    with open(p, 'r') as file:
        return {"file": file.read()}
