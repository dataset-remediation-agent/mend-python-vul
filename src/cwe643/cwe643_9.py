import os

from flask import request, jsonify
from lxml import etree


class InnerClass:
    def __init__(self, password, path):
        self.password = password
        self.path = path

    def class_function(self):
        expression = f".//user[@pass='{self.password}']"
        tree = etree.parse(self.path)
        return tree.xpath(expression)


def authenticate_09():
    password = request.args.get('password')
    path = os.path.dirname(os.path.dirname((os.path.abspath(__file__))))
    xml_file_path = os.path.join(path, "resources", "users.xml")
    cl = InnerClass(password, xml_file_path)
    result = cl.class_function()
    return jsonify(data=result[0].text)
