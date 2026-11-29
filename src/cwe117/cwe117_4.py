import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_substring(req):
    text = req.args.get('text')
    text = text[text.index("_") + 1:text.index("-")]
    logger.info(str(text).replace('\r', '').replace('\n', ''))
    return "OK", 200
