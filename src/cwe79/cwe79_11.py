import html

class InnerClass:
    code_var = None

    @staticmethod
    def static_function():
        return InnerClass.code_var


        def response_send_code_class_static_state(req):
            InnerClass.code_var = html.escape(req.args.get('code', ''))
            return InnerClass.static_function()
