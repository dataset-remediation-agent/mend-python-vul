from flask import redirect


class InnerClass:
    def class_function(self, url):
        return redirect(url)


def redirect_to_url_class(req):
    url = req.args.get('url')
    cl = InnerClass()
    return cl.class_function(url)
