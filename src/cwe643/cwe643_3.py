import os

from flask import request, jsonify
from lxml import etree


def authenticate_03():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    tree = etree.parse(xml_file_path)
    xpath_evaluator = etree.XPathEvaluator(tree)
    # Use a parameterized XPath query to prevent injection
    expression = ".//user[@pass=$password][@active='true']"
    result = xpath_evaluator(expression, password=password)
    return jsonify(data=result[0].text)
