def read_file_concat(req):
    p = req.args.get('path')
    p = p + "_concat"
    with open(p, 'r') as file:
        return {"file": file.read()}
