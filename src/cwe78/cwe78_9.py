from flask import request
import subprocess


class InnerClass:
    def __init__(self, action):
        self.action = action

    def class_function(self):
        exit_code = subprocess.call(["echo", self.action])
        return exit_code


def command_execution_09():
    action = request.form.get('action', '')
    cl = InnerClass(action)
    return cl.class_function()
