import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class InnerClass:
    def __init__(self, text):
        self.text = text

    def class_function(self):
        logger.info(str(self.text).replace('\r', '').replace('\n', ''))


def console_log_class_state(req):
    text = req.args.get('text')
    cl = InnerClass(text)
    cl.class_function()
    return "OK", 200
