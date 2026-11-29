import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def console_log_inplace_concat(req):
    text = req.args.get('text')
    logger.info(text + " extra text")
    return "OK", 200
