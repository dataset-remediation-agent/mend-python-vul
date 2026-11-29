import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_ternary(req):
    text = req.args.get('text')
    safe_text = str(text).replace('\r', '').replace('\n', '')
    logger.info(safe_text + " extra text" if req.args.get('valid') else safe_text)
    return "OK", 200
