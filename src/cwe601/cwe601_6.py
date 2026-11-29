from flask import redirect


def redirect_to_url_inplace_concat(req):
    url = req.args.get('url')
    target = (url or '') + "/update"
    if (not target.startswith('/') or target.startswith(('//', '/\\')) or '://' in target
            or any(ord(c) < 32 or ord(c) == 127 for c in target)):
        return 'URL is not a local path', 400
    return redirect(target)
