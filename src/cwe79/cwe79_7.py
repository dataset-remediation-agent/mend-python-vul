def response_send_code_ternary(req):
    code = req.args.get('code')
    code = code + " extra text" if req.args.get('valid') else code
    return code
