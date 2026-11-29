from flask import redirect


def redirect_to_url_ternary(req):
    url = req.args.get('url')
    url = url + "/delete" if req.args.get('valid') else url
    return redirect(url)
