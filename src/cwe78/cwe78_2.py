from flask import request
import subprocess


def command_execution_02():
    action = request.form.get('action', '')
    if request.form.get('valid', '') == 'true':
        exit_code = subprocess.call(["echo", action], shell=False)
    else:
        exit_code = subprocess.call("echo default action", shell=True)
    return exit_code
