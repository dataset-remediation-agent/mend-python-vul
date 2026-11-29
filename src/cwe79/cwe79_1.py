from markupsafe import escape

def response_send_code(req):
    code = req.args.get('code')
    return escape(code or "")
