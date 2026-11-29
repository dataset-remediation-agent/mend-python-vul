from markupsafe import escape

def response_send_code_concat(req):
    code = req.args.get('code')
    code = escape(code) + " extra text"
    return code
