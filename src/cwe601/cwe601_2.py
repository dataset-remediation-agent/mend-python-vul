from flask import redirect


def redirect_to_url_branching(req):
    url = req.args.get('url')
    if req.args.get('valid'):
        if (not url or not url.startswith('/') or url.startswith(('//', '/\\')) or '://' in url
                or any(ord(c) < 32 or ord(c) == 127 for c in url)):
            return redirect("/home")
        return redirect(url)
    else:
        return redirect("/home")
    else:
        return redirect("/home")
