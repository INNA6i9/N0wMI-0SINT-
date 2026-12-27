import subprocess
from pathlib import Path
from .guard import is_command_blocked


def list_files(directory: str = ".") -> str:
    p = Path(directory)
    if not p.exists():
        return f"ERROR: Directory not found: {directory}"
    items = sorted(str(x) for x in p.iterdir())
    return "\n".join(items[:250])


def read_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        return f"ERROR: File not found: {path}"
    try:
        return p.read_text(encoding="utf-8")[:15000]
    except Exception as e:
        return f"ERROR: {e}"


def write_file(path: str, content: str) -> str:
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")
        return f"OK: Wrote {len(content)} bytes to {path}"
    except Exception as e:
        return f"ERROR: {e}"


def save_finding(filename: str, content: str) -> str:
    target = Path("findings") / filename
    return write_file(str(target), content)


def run_command(cmd: str) -> str:
    if is_command_blocked(cmd):
        return f"BLOCKED: Command matches out-of-scope policy: {cmd}"
    try:
        res = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=90,
        )
        out = (res.stdout or "") + ("\nSTDERR:\n" + res.stderr if res.stderr else "")
        return f"EXIT {res.returncode}\n{out[:10000]}"
    except subprocess.TimeoutExpired:
        return "ERROR: Command timed out after 90s."
    except Exception as e:
        return f"ERROR: {e}"
