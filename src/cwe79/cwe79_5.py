from markupsafe import escape


def response_send_code_call_chain(req):
    code = req.args.get('code')
    return inner_call(code)


def inner_call(code):
    return escape(code)
