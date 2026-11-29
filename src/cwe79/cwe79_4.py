

from markupsafe import escape
def response_send_code_substring(req):
    code = req.args.get('code')
    start_index = code.find("_") + 1
    end_index = code.find("-")
    code = code[start_index:end_index]
    return escape(code)
