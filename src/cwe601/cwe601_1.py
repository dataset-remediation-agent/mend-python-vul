from flask import redirect


def redirect_to_url(req):
    url = req.args.get('url')
    return redirect(url)
