import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_ternary(req):
    text = req.args.get('text')
    logger.info(text + " extra text" if req.args.get('valid') else text)
    return "OK", 200
