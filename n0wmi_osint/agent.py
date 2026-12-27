import json
import re
import requests
from .tools import list_files, read_file, write_file, save_finding, run_command

SYSTEM_PROMPT = """You are N0wMI 0SINT, an autonomous terminal agent for coding, repo analysis, and authorized OSINT workflows.
To use a tool, reply ONLY with a JSON object:
{"tool": "run_command", "args": {"cmd": "ls -la"}}

Available tools:
- list_files(directory=".")
- read_file(path="...")
- write_file(path="...", content="...")
- save_finding(filename="report.md", content="...")
- run_command(cmd="...")
- todo_update(steps=["step 1", "step 2"])

When the task is complete, reply normally with a concise final summary and no JSON tool call.
Only inspect or test authorized targets and local workspace files.
"""


def _call_llm(cfg: dict, messages: list[dict]) -> tuple[str, int]:
    provider = cfg.get("provider", "gemini").lower()
    model = cfg.get("model", "gemini-2.5-flash")
    api_key = cfg.get("api_key", "")

    if provider == "gemini":
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
        contents = []
        for m in messages:
            role = "user" if m["role"] in ("user", "system") else "model"
            contents.append({"role": role, "parts": [{"text": m["content"]}]})
        r = requests.post(url, json={"contents": contents}, timeout=90)
        r.raise_for_status()
        data = r.json()
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        tokens = data.get("usageMetadata", {}).get("totalTokenCount", 0)
        return text, tokens

    base = cfg.get("base_url") or (
        "https://api.deepseek.com/v1" if provider == "deepseek" else "https://api.openai.com/v1"
    )
    url = f"{base.rstrip('/')}/chat/completions"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    r = requests.post(url, headers=headers, json={"model": model, "messages": messages}, timeout=90)
    r.raise_for_status()
    data = r.json()
    text = data["choices"][0]["message"]["content"]
    tokens = data.get("usage", {}).get("total_tokens", 0)
    return text, tokens


def _extract_tool_call(text: str):
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        return None
    try:
        obj = json.loads(match.group(0))
        if "tool" in obj and "args" in obj:
            return obj
    except Exception:
        return None
    return None


def _execute_tool(name: str, args: dict) -> str:
    if name == "list_files":
        return list_files(args.get("directory", "."))
    if name == "read_file":
        return read_file(args.get("path", ""))
    if name == "write_file":
        return write_file(args.get("path", ""), args.get("content", ""))
    if name == "save_finding":
        return save_finding(args.get("filename", "report.md"), args.get("content", ""))
    if name == "run_command":
        return run_command(args.get("cmd", ""))
    if name == "todo_update":
        steps = args.get("steps", [])
        return "TODO UPDATED:\n" + "\n".join(f"- {s}" for s in steps)
    return f"ERROR: Unknown tool {name}"


def run_agent(cfg: dict, task: str, max_turns: int = 10) -> None:
    if not cfg.get("api_key"):
        print("[!] No API key found. Run: n0wmi config --provider gemini --key YOUR_KEY")
        return

    print(f"N0wMI 0SINT // provider={cfg['provider']} model={cfg['model']}")
    print(f"> {task}")

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": task},
    ]
    total_tokens = 0
    steps = 0

    for turn in range(1, max_turns + 1):
        reply, used_tokens = _call_llm(cfg, messages)
        total_tokens += used_tokens
        call = _extract_tool_call(reply)

        if not call:
            print(f"\n[done] turn {turn} | steps {steps} | {total_tokens} tok")
            print(reply)
            return

        steps += 1
        tool_name = call["tool"]
        tool_args = call.get("args", {})
        print(f"  $ {tool_name}({tool_args})")
        result = _execute_tool(tool_name, tool_args)
        preview = result[:220].replace("\n", " ")
        print(f"  -> {preview}")

        messages.append({"role": "assistant", "content": reply})
        messages.append({"role": "user", "content": f"Tool result for {tool_name}:\n{result}"})

    print(f"\n[!] Max turns reached | steps {steps} | {total_tokens} tok")
