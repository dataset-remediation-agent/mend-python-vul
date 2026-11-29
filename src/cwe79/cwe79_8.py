from markupsafe import escape


class InnerClass:
    def class_function(self, code):
        return escape(code)


def response_send_code_class(req):
    code = req.args.get('code')
    cl = InnerClass()
    return cl.class_function(code)
