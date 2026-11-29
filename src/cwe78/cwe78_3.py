from flask import request
import subprocess


def command_execution_03():
    action = request.form.get('action', '')
    action = action + " extra_argument"
    exit_code = subprocess.call(["echo", action], shell=False)
    return exit_code
