import os

from flask import request, jsonify
from lxml import etree


class InnerClass:
    @staticmethod
    def static_function(password, path):
        tree = etree.parse(path)
        xpath_evaluator = etree.XPathEvaluator(tree)
        expression = ".//user[@pass=$password]"
        return xpath_evaluator(expression, password=password)


def authenticate_10():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    result = InnerClass.static_function(password, xml_file_path)
    return jsonify(data=result[0].text)
