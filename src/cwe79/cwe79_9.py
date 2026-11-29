class InnerClass:
    def __init__(self, code):
        self.code = code

    def class_function(self):
        return self.code


def response_send_code_class_state(req):
    code = req.args.get('code')
    cl = InnerClass(code)
    return cl.class_function()
