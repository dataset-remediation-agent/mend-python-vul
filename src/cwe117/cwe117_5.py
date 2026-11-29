import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


def inner_call(text):
    logger.info(text)


def console_log_call_chain(req):
    text = req.args.get('text')
    return inner_call(text)
