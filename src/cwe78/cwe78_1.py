from flask import request
import subprocess

def command_execution_01():
    action = request.form.get('action', '')
    exit_code = subprocess.call(["echo", action])
    return exit_code
