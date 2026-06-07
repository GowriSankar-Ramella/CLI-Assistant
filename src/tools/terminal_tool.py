from langchain.tools import tool
import subprocess

@tool
def execute_terminal_command(command: str) -> str:
    """
        Executes a Windows terminal command.

        Use Windows commands such as:
        - dir
        - mkdir
        - type
        - cd

        Returns command output.
        """
    
    print(f"\nExecuting command: {command}\n")

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True
    )

    return result.stdout