from flask import redirect


class InnerClass:
    @staticmethod
    def static_function(url):
        return redirect(url)


def redirect_to_url_class_static(req):
    url = req.args.get('url')
    return InnerClass.static_function(url)
