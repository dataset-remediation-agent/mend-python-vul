def read_file_call_chain(req):
    p = req.args.get('path')
    return inner_call(p)


def inner_call(p):
    with open(p, 'r') as file:
        return {"file": file.read()}
