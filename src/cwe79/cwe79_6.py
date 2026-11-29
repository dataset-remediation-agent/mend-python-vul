def response_send_code_inplace_concat(req):
    code = req.args.get('code')
    return code + " extra text"
