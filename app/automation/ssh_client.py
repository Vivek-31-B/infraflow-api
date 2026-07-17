import os

import paramiko
from flask import current_app


class SSHAutomationClient:
    def execute(self, host, port, username, command):
        private_key_path = os.getenv("SSH_PRIVATE_KEY_PATH")
        if not private_key_path:
            raise RuntimeError("SSH_PRIVATE_KEY_PATH is not configured")

        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.RejectPolicy())

        try:
            client.load_system_host_keys()
            client.connect(
                hostname=host,
                port=port,
                username=username,
                key_filename=private_key_path,
                timeout=current_app.config["SSH_CONNECT_TIMEOUT"],
                banner_timeout=current_app.config["SSH_CONNECT_TIMEOUT"],
            )

            _, stdout, stderr = client.exec_command(
                command,
                timeout=current_app.config["SSH_COMMAND_TIMEOUT"],
            )

            return {
                "stdout": stdout.read().decode("utf-8").strip(),
                "stderr": stderr.read().decode("utf-8").strip(),
                "exit_status": stdout.channel.recv_exit_status(),
            }
        finally:
            client.close()
