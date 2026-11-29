from flask import request
import shlex
import subprocess


class InnerClass:
    @staticmethod
    def static_function(action):
        safe_action = shlex.quote(action)
        exit_code = subprocess.call(f"echo {safe_action}", shell=True)
        return exit_code


def command_execution_10():
    action = request.form.get('action', '')
    return InnerClass.static_function(action)
