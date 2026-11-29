def response_send_code(req):
    code = req.args.get('code')
    return code
