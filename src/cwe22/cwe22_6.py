def read_file_inplace_concat(req):
    p = req.args.get('path')
    with open(p + "_concat", 'r') as file:
        return {"file": file.read()}
