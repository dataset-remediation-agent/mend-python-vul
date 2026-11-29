from flask import request
import subprocess


def command_execution_04():
    action = request.form.get('action', '')
    action = action[action.index("_") + 1:action.index("-")]
    exit_code = subprocess.call(f"echo {action}", shell=True)
    return exit_code
