from markupsafe import escape


def response_send_code_ternary(req):
    code = req.args.get('code')
    if code is None:
        return ""
    code = code + " extra text" if req.args.get('valid') else code
    return escape(code)
