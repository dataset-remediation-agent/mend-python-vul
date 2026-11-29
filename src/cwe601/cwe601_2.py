from flask import redirect


def redirect_to_url_branching(req):
    url = req.args.get('url')
    if req.args.get('valid'):
        return redirect(url)
    else:
        return redirect("/home")
