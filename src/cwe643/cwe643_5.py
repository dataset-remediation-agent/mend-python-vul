import os

from flask import request, jsonify
from lxml import etree


def inner_call(expression, path):
    tree = etree.parse(path)
    return tree.xpath(expression)


def authenticate_05():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    expression = f".//user[@pass='{password}']"
    result = inner_call(expression, xml_file_path)
    return jsonify(data=result[0].text)
