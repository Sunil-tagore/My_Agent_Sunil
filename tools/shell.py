# tools/shell.py
import subprocess

def run_command(command):
    confirmation = input(f"Confirm running command: {command} [y/N]: ")
    if confirmation.lower() == 'y':
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.stdout
    else:
        return "Command aborted"
