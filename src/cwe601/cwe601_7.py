from flask import redirect


def redirect_to_url_ternary(req):
    url = req.args.get('url')
    url = url + "/delete" if req.args.get('valid') else url
    if (not url.startswith('/') or url.startswith(('//', '/\\')) or '://' in url
            or any(c in url for c in '\t\r\n')):
        return 'URL is not a local path', 400
    return redirect(url)
