from flask import request
import subprocess


class InnerClass:
    @staticmethod
    def static_function(action):
        exit_code = subprocess.call(f"echo {action}", shell=True)
        return exit_code


def command_execution_10():
    action = request.form.get('action', '')
    return InnerClass.static_function(action)
