from flask import request
import subprocess


def command_execution_03():
    action = request.form.get('action', '')
    action = action + " extra_argument"
    exit_code = subprocess.call(f"echo {action}", shell=True)
    return exit_code
