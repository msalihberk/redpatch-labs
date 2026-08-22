import subprocess

def execute_command(target_host: str):
    # Vulnerable implementation using shell=True and direct string concatenation/passing
    command_run = f"ping -c 2 {target_host}"
    
    try:
        # Vulnerable to command injection because shell=True allows operators like ;, &&, |
        process = subprocess.run(
            command_run,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5
        )
        output = process.stdout + process.stderr
        return output, command_run, process.returncode
    except Exception as e:
        return str(e), command_run, 1
    