class InnerClass:
    @staticmethod
    def static_function(code):
        # Encode the code value before returning it to avoid XSS when rendered in HTML
        from markupsafe import escape
        return escape(code)


def response_send_code_class_static(req):
    code = req.args.get('code')
    return InnerClass.static_function(code)
