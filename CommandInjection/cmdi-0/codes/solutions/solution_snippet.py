import subprocess
import shlex

def execute_command(target_host: str):
    # Secure implementation using list arguments and avoiding shell=True
    # Alternatively, validate target_host with regex to ensure it's a valid IP/domain
    
    # Safe approach: pass arguments as a list and disable shell execution
    safe_args = ["ping", "-c", "2", target_host]
    command_run = " ".join(safe_args)
    
    try:
        process = subprocess.run(
            safe_args,
            shell=False,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=5
        )
        output = process.stdout + process.stderr
        return output, command_run, process.returncode
    except Exception as e:
        return str(e), command_run, 1
    