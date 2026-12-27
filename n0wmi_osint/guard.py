from pathlib import Path
import yaml

OUT_OF_SCOPE_FILE = Path("out-of-scope.yaml")


def is_command_blocked(cmd: str) -> bool:
    if not OUT_OF_SCOPE_FILE.exists():
        return False
    try:
        data = yaml.safe_load(OUT_OF_SCOPE_FILE.read_text(encoding="utf-8")) or {}
        for bad in data.get("blocked_commands", []):
            if bad and bad in cmd:
                return True
    except Exception:
        pass
    return False
