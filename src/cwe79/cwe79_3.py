def response_send_code_concat(req):
    code = req.args.get('code')
    code = code + " extra text"
    return code
