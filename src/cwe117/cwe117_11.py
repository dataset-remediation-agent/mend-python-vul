import logging


logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


class InnerClass:
    text_var = None

    @staticmethod
    def static_function():
        logger.info(str(InnerClass.text_var).replace('\r', '').replace('\n', ''))


def console_log_class_static_state(req):
    InnerClass.text_var = req.args.get('text')
    InnerClass.static_function()
    return "OK", 200
