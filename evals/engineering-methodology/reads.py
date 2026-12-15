"""Identify successful local skill reads in one Codex thread's events."""
import json
import re
from pathlib import Path


def observed(path, thread_id, skills):
    """Return per-turn evidence only for a matching session and paired tool output."""
    reads = {}
    calls = {}
    turn = None
    with Path(path).open(encoding="utf-8") as stream:
        meta = json.loads(next(stream))
        if meta["type"] != "session_meta" or meta["payload"]["id"] != thread_id:
            raise ValueError("unexpected thread identity")
        for line in stream:
            item = json.loads(line)["payload"]
            kind = item.get("type")
            if kind == "task_started":
                turn = item["turn_id"]
                reads[turn] = set()
            elif kind == "task_complete":
                turn = None
            elif turn and kind in {"custom_tool_call", "function_call"}:
                command = item.get("input", item.get("arguments", ""))
                if re.search(r"\b(cat|sed|head|read_file)\b", command):
                    calls[item["call_id"]] = (turn, str(command))
            elif turn and kind in {"custom_tool_call_output", "function_call_output"}:
                source, command = calls.pop(item["call_id"], (None, ""))
                if source != turn:
                    continue
                output = item.get("output", "")
                if isinstance(output, list):
                    output = "\n".join(x.get("text", "") for x in output)
                if ("AGENTS.md" in command and "## Containers" in output
                        and "## Evidence storage is never a Git workspace" in output):
                    reads[turn].add("workspace")
                for skill in skills:
                    paths = re.findall(r"/skills/([a-zA-Z0-9,{}_-]+)/SKILL[.]md", command)
                    if (any(skill in path.strip("{}").split(",") for path in paths) and
                            re.search(r"(?m)^name: +"+re.escape(skill)+r"\s*$", output)):
                        reads[turn].add(skill)
    return reads
