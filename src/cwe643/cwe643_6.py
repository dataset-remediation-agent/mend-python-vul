import os

from flask import request, jsonify
from lxml import etree


def authenticate_06():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    tree = etree.parse(xml_file_path)
    xpath_evaluator = etree.XPathEvaluator(tree)
    expression = ".//user[@pass=$passwordpass]"
    result = xpath_evaluator(expression, passwordpass=password + "pass")
    return jsonify(data=result[0].text)
