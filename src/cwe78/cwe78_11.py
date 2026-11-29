from flask import request
import subprocess
import shlex


class InnerClass:
    action_var = None

    @staticmethod
    def static_function():
        safe_action = shlex.quote(InnerClass.action_var)
        exit_code = subprocess.call(f"echo {safe_action}", shell=True)
        return exit_code


def command_execution_11():
    InnerClass.action_var = request.form.get('action', '')
    return InnerClass.static_function()
