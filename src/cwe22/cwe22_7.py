def read_file_ternary(req):
    p = req.args.get('path')
    file_path = p + "_concat" if req.args.get('valid') else p
    with open(file_path, 'r') as file:
        return {"file": file.read()}
