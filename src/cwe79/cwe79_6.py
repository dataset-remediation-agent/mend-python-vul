from markupsafe import escape


def response_send_code_inplace_concat(req):
    code = req.args.get('code')
    return escape(code) + " extra text"
