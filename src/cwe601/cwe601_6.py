from flask import redirect


def redirect_to_url_inplace_concat(req):
    url = req.args.get('url')
    return redirect(url + "/update")
