class InnerClass:
    @staticmethod
    def static_function(code):
        return code


def response_send_code_class_static(req):
    code = req.args.get('code')
    return InnerClass.static_function(code)
