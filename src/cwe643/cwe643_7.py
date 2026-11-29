import os

from flask import request, jsonify
from lxml import etree


def authenticate_07():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    valid = request.args.get('valid', '') == 'true'
    tree = etree.parse(xml_file_path)
    xpath_evaluator = etree.XPathEvaluator(tree)
    if valid:
        expression = ".//user[@pass=$password]"
        password_value = f"{password}pass"
    else:
        expression = ".//user[@pass=$password]"
        password_value = password
    result = xpath_evaluator(expression, password=password_value)
    return jsonify(data=result[0].text)
