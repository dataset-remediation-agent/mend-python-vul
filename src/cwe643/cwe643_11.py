import os

from flask import request, jsonify
from lxml import etree


class InnerClass:
    password_var = None
    xml_file_path = None

    @staticmethod
    def static_function():
        tree = etree.parse(InnerClass.xml_file_path)
        xpath_evaluator = etree.XPathEvaluator(tree)
        expression = ".//user[@pass=$password]"
        return xpath_evaluator(expression, password=InnerClass.password_var)


def authenticate_11():
    InnerClass.password_var = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    InnerClass.xml_file_path = os.path.join(path, "resources", "users.xml")
    result = InnerClass.static_function()
    return jsonify(data=result[0].text)
