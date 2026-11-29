import os

from flask import request, jsonify
from lxml import etree


class InnerClass:
    def class_function(self, password, path):
        tree = etree.parse(path)
        xpath_evaluator = etree.XPathEvaluator(tree)
        expression = ".//user[@pass=$password]"
        return xpath_evaluator(expression, password=password)


def authenticate_08():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    cl = InnerClass()
    result = cl.class_function(password, xml_file_path)
    return jsonify(data=result[0].text)
