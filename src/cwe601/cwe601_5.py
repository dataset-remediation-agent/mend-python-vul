from flask import redirect


def redirect_to_url_call_chain(req):
    url = req.args.get('url')
    return inner_call(url)


    def inner_call(url):
        # Only allow local paths to prevent open redirect attacks
        if url and url.startswith('/') and not url.startswith(('//', '/\\')) and '://' not in url and not any(c in url for c in '\t\r\n'):
            return redirect(url)
        return redirect('/')
