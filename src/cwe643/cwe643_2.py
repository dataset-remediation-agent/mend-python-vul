import os

from flask import request, jsonify
from lxml import etree


def authenticate_02():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    if request.args.get('valid') == 'true':
        expression = f".//user[@pass='{password}']"
    else:
        expression = './/user[@pass="guestpass"]'
    tree = etree.parse(xml_file_path)
    result = tree.xpath(expression)
    return jsonify(data=result[0].text)
