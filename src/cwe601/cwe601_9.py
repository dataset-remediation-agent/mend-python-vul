from flask import redirect


class InnerClass:
    def __init__(self, url):
        self.url = url

        def class_function(self):
            url = self.url
            if url and url.startswith('/') and not url.startswith(('//', '/\\')) and '://' not in url and not any(c in url for c in '\t\r\n'):
                return redirect(url)
            return redirect('/')


def redirect_to_url_class_state(req):
    url = req.args.get('url')
    cl = InnerClass(url)
    return cl.class_function()
