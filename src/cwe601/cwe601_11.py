from flask import redirect


class InnerClass:
    url_var = None

    @staticmethod
    def static_function():
        url = InnerClass.url_var
        if (not url or not url.startswith('/') or url.startswith(('//', '/\\')) or '://' in url
                or any(ord(c) < 32 or ord(c) == 127 for c in url)):
            return 'URL is not a local path', 400
        return redirect(url)


def redirect_to_url_class_static_state(req):
    InnerClass.url_var = req.args.get('url')
    return InnerClass.static_function()
