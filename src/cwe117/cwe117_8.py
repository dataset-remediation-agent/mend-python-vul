import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class InnerClass:
    def class_function(self, text):
        logger.info(str(text).replace('\r', '').replace('\n', ''))


def console_log_class(req):
    text = req.args.get('text')
    cl = InnerClass()
    cl.class_function(text)
    return "OK", 200
