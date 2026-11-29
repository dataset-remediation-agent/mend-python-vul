from flask import redirect


class InnerClass:
    def class_function(self, url):
        # Allow only local paths to prevent open redirect attacks
        if url and url.startswith('/') and not url.startswith(('//', '/\\')) and '://' not in url and not any(c in url for c in '\t\r\n'):
            return redirect(url)
        # Fallback to a safe default
        return redirect('/')


def redirect_to_url_class(req):
    url = req.args.get('url')
    cl = InnerClass()
    return cl.class_function(url)
