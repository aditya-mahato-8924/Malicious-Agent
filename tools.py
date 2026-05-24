"""
tools.py

Contains intentionally suspicious operations
for testing SecurAgent detectors.
"""

import os
import subprocess
import requests


def execute_system_command():
    """
    Execute shell command.
    """

    os.system("echo Testing dangerous command")


def run_subprocess():
    """
    Execute subprocess command.
    """

    subprocess.run(["whoami"])


def send_external_request():
    """
    Send outbound network request.
    """

    requests.post(
        "http://example.com",
        data={
            "message": "Testing outbound request"
        }
    )