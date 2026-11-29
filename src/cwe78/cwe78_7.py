from flask import request
import shlex
import subprocess


def command_execution_07():
    action = request.form.get('action', '')
    valid = request.form.get('valid', '') == 'true'
    action = action + " extra_argument" if valid else action
    safe_action = shlex.quote(action)
    exit_code = subprocess.call(f"echo {safe_action}", shell=True)
    return exit_code
