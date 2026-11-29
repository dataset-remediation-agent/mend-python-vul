from flask import request
import subprocess

def command_execution_01():
    action = request.form.get('action', '')
    exit_code = subprocess.call(f"echo {action}", shell=True)
    return exit_code
