from flask import request
import shlex
import subprocess


def command_execution_06():
    action = request.form.get('action', '')
    safe_action = shlex.quote(action)
    exit_code = subprocess.call(f"echo {safe_action} extra_argument", shell=True)
    return exit_code