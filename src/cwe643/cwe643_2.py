import os

from flask import request, jsonify
from lxml import etree


def authenticate_02():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    tree = etree.parse(xml_file_path)
    xpath_evaluator = etree.XPathEvaluator(tree)
    if request.args.get('valid') == 'true':
        expression = ".//user[@pass=$password]"
        result = xpath_evaluator(expression, password=password)
    else:
        expression = './/user[@pass="guestpass"]'
        result = xpath_evaluator(expression)
    return jsonify(data=result[0].text)
