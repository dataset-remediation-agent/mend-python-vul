from flask import redirect


def redirect_to_url_concat(req):
    url = req.args.get('url')
    url = url + "/update"
    # Allow only local paths: one leading '/', not '//', not '/\\', no scheme, no control chars
    if (not url.startswith('/') or url.startswith(('//', '/\\')) or '://' in url
            or any(ord(c) < 32 or ord(c) == 127 for c in url)):
        return 'URL is not a local path', 400
    return redirect(url)
