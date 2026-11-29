import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log(req):
    text = req.args.get('text')
    logger.info(text)
    return "OK", 200
