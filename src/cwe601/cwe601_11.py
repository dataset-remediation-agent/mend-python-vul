from flask import redirect


class InnerClass:
    url_var = None

    @staticmethod
    def static_function():
        return redirect(InnerClass.url_var)


def redirect_to_url_class_static_state(req):
    InnerClass.url_var = req.args.get('url')
    return InnerClass.static_function()
