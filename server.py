import subprocess
import sys
import tempfile
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("python-executor")


def _run(code: str, timeout: int = 60) -> dict:
    with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
        f.write(code)
        tmp_path = f.name
    try:
        result = subprocess.run(
            [sys.executable, tmp_path],
            capture_output=True, text=True, timeout=timeout
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except subprocess.TimeoutExpired:
        return {"stdout": "", "stderr": f"Timed out after {timeout}s", "returncode": -1}
    finally:
        os.unlink(tmp_path)


@mcp.tool()
def run_python_code(code: str, timeout: int = 60) -> dict:
    """Execute a string of Python code on the local machine and return stdout/stderr."""
    return _run(code, timeout)


@mcp.tool()
def run_python_file(filepath: str, args: list[str] = [], timeout: int = 60) -> dict:
    """Execute a Python script file on the local machine and return stdout/stderr."""
    try:
        result = subprocess.run(
            [sys.executable, filepath, *args],
            capture_output=True, text=True, timeout=timeout
        )
        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }
    except FileNotFoundError:
        return {"stdout": "", "stderr": f"File not found: {filepath}", "returncode": -1}
    except subprocess.TimeoutExpired:
        return {"stdout": "", "stderr": f"Timed out after {timeout}s", "returncode": -1}


@mcp.tool()
def install_python_package(package: str) -> dict:
    """Install a Python package using pip into the current environment."""
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", package],
        capture_output=True, text=True
    )
    return {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }


if __name__ == "__main__":
    mcp.run()
