from flask import request
import subprocess


class InnerClass:
    action_var = None

    @staticmethod
    def static_function():
        exit_code = subprocess.call(f"echo {InnerClass.action_var}", shell=True)
        return exit_code


def command_execution_11():
    InnerClass.action_var = request.form.get('action', '')
    return InnerClass.static_function()
