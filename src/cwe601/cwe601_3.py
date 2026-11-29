from flask import redirect


def redirect_to_url_concat(req):
    url = req.args.get('url')
    url = url + "/update"
    return redirect(url)
