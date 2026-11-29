import html
def response_send_code_branching(req):
def response_send_code_branching(req):
    code = req.args.get('code')
    if req.args.get('valid'):
        return html.escape(code)
    else:
        return "static text"
