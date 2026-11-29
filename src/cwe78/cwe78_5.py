from flask import request
import subprocess


def inner_call(action):
    exit_code = subprocess.call(f"echo {action}", shell=True)
    return exit_code


def command_execution_05():
    action = request.form.get('action', '')
    return inner_call(action)
