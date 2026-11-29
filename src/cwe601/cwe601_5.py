from flask import redirect


def redirect_to_url_call_chain(req):
    url = req.args.get('url')
    return inner_call(url)


def inner_call(url):
    return redirect(url)
