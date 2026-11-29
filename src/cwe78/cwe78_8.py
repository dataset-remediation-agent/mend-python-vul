from flask import request
import subprocess


class InnerClass:
    def class_function(self, action):
        exit_code = subprocess.call(["echo", action], shell=False)
        return exit_code


def command_execution_08():
    action = request.form.get('action', '')
    cl = InnerClass()
    return cl.class_function(action)
