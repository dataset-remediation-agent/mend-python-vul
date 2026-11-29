import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_concat(req):
    text = req.args.get('text')
    text = text + " extra text"
    logger.info(str(text).replace('\r', '').replace('\n', ''))

    return "OK", 200
