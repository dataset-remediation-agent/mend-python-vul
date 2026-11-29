import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_branching(req):
    text = req.args.get('text')
    if req.args.get('valid'):
        logger.info(str(text).replace('\r', '').replace('\n', ''))
    else:
        print("static text")
    return "OK", 200
