from flask import request
import subprocess


def command_execution_06():
    action = request.form.get('action', '')
    exit_code = subprocess.call(f"echo {action} extra_argument", shell=True)
    return exit_code