from flask import redirect


class InnerClass:
    @staticmethod
    def static_function(url):
        if not (isinstance(url, str) and url.startswith('/') and not url.startswith(('//', '/\\'))
                and '://' not in url and not any(c in url for c in '\t\r\n')):
            return redirect('/')
        return redirect(url)


def redirect_to_url_class_static(req):
    url = req.args.get('url')
    return InnerClass.static_function(url)
