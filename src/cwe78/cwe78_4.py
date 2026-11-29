from flask import request
import shlex
import subprocess


def command_execution_04():
    action = request.form.get('action', '')
    action = action[action.index("_") + 1:action.index("-")]
    safe_action = shlex.quote(action)
    exit_code = subprocess.call(f"echo {safe_action}", shell=True)
    return exit_code
