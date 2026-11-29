import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class InnerClass:
    @staticmethod
    def static_function(text):
        logger.info(str(text).replace('\r', '').replace('\n', ''))


def console_log_class_static(req):
    text = req.args.get('text')
    InnerClass.static_function(text)
    return "OK", 200
