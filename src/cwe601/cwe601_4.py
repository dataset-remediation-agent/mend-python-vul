from flask import redirect


def redirect_to_url_substring(req):
    url = req.args.get('url')
    url = url[url.index("_") + 1:url.index("-")]
    return redirect(url)
