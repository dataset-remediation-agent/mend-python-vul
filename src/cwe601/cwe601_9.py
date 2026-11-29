from flask import redirect


class InnerClass:
    def __init__(self, url):
        self.url = url

    def class_function(self):
        return redirect(self.url)


def redirect_to_url_class_state(req):
    url = req.args.get('url')
    cl = InnerClass(url)
    return cl.class_function()
