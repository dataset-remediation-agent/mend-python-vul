def response_send_code_branching(req):
    code = req.args.get('code')
    if req.args.get('valid'):
        return code
    else:
        return "static text"
