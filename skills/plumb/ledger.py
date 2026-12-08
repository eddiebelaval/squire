#!/usr/bin/env python3
"""
plumb/ledger.py -- deterministic intent+work extractor for the 3-point verification.

Reads a Claude Code session transcript (JSONL) and produces the LEDGER: an ordered
record of what the user actually ASKED for, what work actually HAPPENED under each ask,
what was CLAIMED done, and what was left LOOSE.

This script makes no judgments. It only supplies receipts. Judgment is the skill's job.

Usage:
  ledger.py                          # current session (newest transcript for cwd)
  ledger.py --session <uuid>
  ledger.py --file <path.jsonl>
  ledger.py --cwd /path/to/repo      # resolve transcripts for another project
  ledger.py --json-out ledger.json --digest-out digest.md
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone

# --- turn/claim classification lexicons -------------------------------------

CLAIM_VERBS = re.compile(
    r"\b(deployed|shipped|pushed|merged|fixed|resolved|created|added|wired|installed|"
    r"configured|verified|confirmed|tested|passing|passes|passed|working|live|running|"
    r"complete[d]?|done|ready|green|succeeded|migrated|removed|deleted|updated|renamed|"
    r"enabled|disabled|implemented|built|set up|hooked up|landed)\b",
    re.I,
)

ABSOLUTES = re.compile(
    r"\b(everything|all|fully|entirely|completely|no errors|no issues|no failures|"
    r"every|both|end[- ]to[- ]end|across the board)\b",
    re.I,
)

LOOSE_END = re.compile(
    r"(\bnext,? I'?ll\b|\bI'?ll (now|next|then|also|go ahead)\b|\bstill (need|needs|to|have)\b|"
    r"\bTODO\b|\bFIXME\b|\bnot yet\b|\bleft to\b|\bremaining\b|\bfollow[- ]?up\b|"
    r"\bfor now\b|\btemporar(y|ily)\b|\bplaceholder\b|\bstub(bed)?\b|\bmock(ed)?\b|"
    r"\bhard[- ]?coded\b|\bskipp(ed|ing)\b|\bdidn'?t\b|\bcouldn'?t\b|\bunable to\b|"
    r"\bfailed\b|\bdeferred?\b|\bpunt(ed)?\b|\blater\b|\bin a follow\b)",
    re.I,
)

# tools whose invocation mutates something in the world
MUTATING = {"Write", "Edit", "NotebookEdit", "Artifact", "SendUserFile"}
# bash commands that mutate beyond the working tree
SIDE_EFFECT_BASH = re.compile(
    r"\b(git (push|commit|merge|tag|reset --hard|clean)|npm publish|pnpm publish|"
    r"vercel|gh (pr|release|issue)|curl -X (POST|PUT|PATCH|DELETE)|rm -rf|launchctl|"
    r"supabase|docker (push|run)|scp|rsync|ssh|osascript|open -a Mail)\b",
    re.I,
)

STRIP_BLOCKS = [
    re.compile(r"<system-reminder>.*?</system-reminder>", re.S),
    re.compile(r"=== TEMPORAL CONTEXT.*?===\s*$", re.S | re.M),
]


# --- helpers ----------------------------------------------------------------


def slug_for_cwd(cwd: str) -> str:
    return re.sub(r"[^a-zA-Z0-9]", "-", cwd)


def project_dir(cwd: str) -> str:
    return os.path.expanduser(f"~/.claude/projects/{slug_for_cwd(cwd)}")


def find_session_anywhere(sid: str):
    """Locate a session transcript across every project dir.

    Never depend on os.getcwd() for this. The shell may be sitting in a scratch
    dir, a worktree, or the skill directory itself, and a cwd-derived project slug
    would silently resolve to a project that has no transcripts at all.
    """
    root = os.path.expanduser("~/.claude/projects")
    if not os.path.isdir(root):
        return None
    for proj in os.listdir(root):
        p = os.path.join(root, proj, f"{sid}.jsonl")
        if os.path.exists(p):
            return p
    return None


def resolve_transcript(args):
    """Return (path, how_resolved).

    Order matters. the user runs 4-10 parallel sessions in the same repo, so every
    transcript in the project dir is being written continuously -- newest-mtime
    resolves to whichever OTHER session typed last, not this one. The env var is
    the only deterministic answer; mtime is a last resort and says so out loud.
    """
    if args.file:
        return os.path.expanduser(args.file), "explicit --file"

    # Session ids are globally unique -- resolve them without touching cwd.
    if args.session:
        p = find_session_anywhere(args.session)
        if not p:
            sys.exit(f"plumb: no transcript anywhere for session {args.session}")
        return p, "explicit --session"

    if not args.cwd:
        env_sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
        if env_sid:
            p = find_session_anywhere(env_sid)
            if p:
                return p, "CLAUDE_CODE_SESSION_ID (current session)"

    pdir = project_dir(args.cwd or os.getcwd())
    if not os.path.isdir(pdir):
        sys.exit(
            f"plumb: no transcript directory for cwd ({pdir}). "
            "Pass --session <uuid>, or --cwd <repo>."
        )
    files = [os.path.join(pdir, f) for f in os.listdir(pdir) if f.endswith(".jsonl")]
    if not files:
        sys.exit(f"plumb: no transcripts in {pdir}")
    newest = max(files, key=os.path.getmtime)
    print(
        "plumb: WARNING - fell back to newest-mtime transcript. With parallel "
        "sessions this may be the WRONG session. Pass --session explicitly.",
        file=sys.stderr,
    )
    return newest, "newest mtime (UNRELIABLE - parallel sessions)"


def clean_text(t: str) -> str:
    for pat in STRIP_BLOCKS:
        t = pat.sub("", t)
    return t.strip()


def text_of(content) -> str:
    """Flatten a message content field to plain text."""
    if isinstance(content, str):
        return content
    out = []
    if isinstance(content, list):
        for b in content:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "text":
                out.append(b.get("text", ""))
            elif b.get("type") == "thinking":
                continue
    return "\n".join(out)


def sentences(text: str):
    for raw in re.split(r"(?<=[.!?:])\s+|\n+", text):
        s = raw.strip()
        s = re.sub(r"^[-*\d.)\s]+", "", s)
        if 12 <= len(s) <= 400:
            yield s


def parse_ts(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def fmt_ts(dt):
    if not dt:
        return "?"
    return dt.astimezone().strftime("%H:%M")


# --- extraction -------------------------------------------------------------


def build_ledger(path: str, resolved_by: str = "unknown") -> dict:
    records = []
    with open(path, "r", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    meta = {}
    human_turns = []
    events = []  # every tool_use + assistant text, timestamped
    todo_state = None

    for rec in records:
        if rec.get("isSidechain"):
            continue  # subagent internals are not the main thread's record
        rtype = rec.get("type")
        ts = parse_ts(rec.get("timestamp"))

        for src, dst in (
            ("sessionId", "session_id"),
            ("cwd", "cwd"),
            ("gitBranch", "git_branch"),
            ("version", "version"),
        ):
            if rec.get(src) and not meta.get(dst):
                meta[dst] = rec[src]
        if ts:
            meta.setdefault("started", ts.isoformat())
            meta["ended"] = ts.isoformat()

        if rtype == "user":
            if rec.get("origin", {}).get("kind") != "human":
                continue  # hook injections, tool results, system turns
            body = clean_text(text_of(rec.get("message", {}).get("content")))
            if not body:
                continue
            human_turns.append(
                {
                    "n": len(human_turns) + 1,
                    "ts": ts.isoformat() if ts else None,
                    "_ts": ts,
                    "source": rec.get("promptSource"),
                    "text": body,
                }
            )

        elif rtype == "assistant":
            content = rec.get("message", {}).get("content", [])
            if not isinstance(content, list):
                content = []
            for b in content:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "tool_use":
                    events.append(
                        {"kind": "tool", "ts": ts, "name": b.get("name"), "input": b.get("input", {})}
                    )
                elif b.get("type") == "text" and b.get("text", "").strip():
                    events.append({"kind": "say", "ts": ts, "text": b["text"]})

    # attribute every event to the human turn in effect when it happened
    def governing(ts):
        gov = 0
        for t in human_turns:
            if t["_ts"] and ts and t["_ts"] <= ts:
                gov = t["n"]
            elif t["_ts"] and ts and t["_ts"] > ts:
                break
        return gov

    files_touched = {}
    bash_cmds = []
    subagents = []
    skills_used = []
    claims = []
    loose_ends = []
    tool_counts = {}
    per_turn = {t["n"]: {"tools": 0, "files": set(), "bash": 0, "agents": 0} for t in human_turns}
    per_turn[0] = {"tools": 0, "files": set(), "bash": 0, "agents": 0}

    for ev in events:
        turn = governing(ev["ts"])
        bucket = per_turn.setdefault(turn, {"tools": 0, "files": set(), "bash": 0, "agents": 0})

        if ev["kind"] == "tool":
            name = ev["name"]
            inp = ev["input"] if isinstance(ev["input"], dict) else {}
            tool_counts[name] = tool_counts.get(name, 0) + 1
            bucket["tools"] += 1

            if name in MUTATING:
                fp = inp.get("file_path") or inp.get("notebook_path") or ""
                if fp:
                    files_touched.setdefault(fp, {"turns": set(), "ops": 0})
                    files_touched[fp]["turns"].add(turn)
                    files_touched[fp]["ops"] += 1
                    bucket["files"].add(fp)
            elif name == "Bash":
                cmd = (inp.get("command") or "").strip()
                bucket["bash"] += 1
                entry = {
                    "turn": turn,
                    "ts": ev["ts"].isoformat() if ev["ts"] else None,
                    "cmd": cmd[:400],
                    "side_effect": bool(SIDE_EFFECT_BASH.search(cmd)),
                }
                bash_cmds.append(entry)
            elif name in ("Agent", "Task"):
                bucket["agents"] += 1
                subagents.append(
                    {
                        "turn": turn,
                        "type": inp.get("subagent_type", "general-purpose"),
                        "desc": inp.get("description", "")[:120],
                    }
                )
            elif name == "Skill":
                skills_used.append({"turn": turn, "skill": inp.get("skill", "")})

        else:  # assistant prose -- claims and loose ends live here
            for s in sentences(ev["text"]):
                if CLAIM_VERBS.search(s):
                    claims.append(
                        {
                            "turn": turn,
                            "ts": ev["ts"].isoformat() if ev["ts"] else None,
                            "text": s,
                            "absolute": bool(ABSOLUTES.search(s)),
                        }
                    )
                if LOOSE_END.search(s):
                    loose_ends.append(
                        {"turn": turn, "ts": ev["ts"].isoformat() if ev["ts"] else None, "text": s}
                    )

    # dedupe claims/loose ends, keep strongest
    def dedupe(items, cap):
        seen, out = set(), []
        for it in items:
            k = re.sub(r"\W+", "", it["text"].lower())[:80]
            if k in seen:
                continue
            seen.add(k)
            out.append(it)
        out.sort(key=lambda x: (not x.get("absolute", False), x["turn"]))
        return out[:cap]

    claims = dedupe(claims, 60)
    loose_ends = dedupe(loose_ends, 60)

    for t in human_turns:
        t.pop("_ts", None)
        b = per_turn.get(t["n"], {})
        t["work"] = {
            "tool_calls": b.get("tools", 0),
            "files": sorted(b.get("files", set())),
            "bash_calls": b.get("bash", 0),
            "subagents": b.get("agents", 0),
        }

    orphan = per_turn.get(0, {})
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "transcript": path,
        "resolved_by": resolved_by,
        "session": meta,
        "charter": human_turns[0]["text"] if human_turns else None,
        "turn_count": len(human_turns),
        "turns": human_turns,
        "pre_charter_work": {
            "tool_calls": orphan.get("tools", 0),
            "files": sorted(orphan.get("files", set())),
        },
        "files_touched": {
            k: {"turns": sorted(v["turns"]), "ops": v["ops"]} for k, v in files_touched.items()
        },
        "side_effect_commands": [c for c in bash_cmds if c["side_effect"]],
        "bash_count": len(bash_cmds),
        "subagents": subagents,
        "skills_used": skills_used,
        "tool_counts": tool_counts,
        "claims": claims,
        "loose_ends": loose_ends,
    }


# --- digest -----------------------------------------------------------------


def digest(led: dict, max_turn_chars: int) -> str:
    L = []
    s = led["session"]
    L.append("# PLUMB LEDGER (facts only -- no judgment)\n")
    L.append(f"- transcript: `{led['transcript']}`")
    L.append(f"- resolved by: **{led.get('resolved_by')}**")
    L.append(f"- session: `{s.get('session_id')}`  branch: `{s.get('git_branch')}`  cwd: `{s.get('cwd')}`")
    L.append(f"- human turns: {led['turn_count']}   files touched: {len(led['files_touched'])}   bash: {led['bash_count']}   subagents: {len(led['subagents'])}\n")

    L.append("## 1. INTENT LEDGER -- what the user actually asked, in order\n")
    L.append("Turn 1 is the CHARTER. Every later turn is a refinement, a sanctioned veer, or a new charter.\n")
    for t in led["turns"]:
        txt = t["text"]
        if len(txt) > max_turn_chars:
            txt = txt[:max_turn_chars] + f" ... [+{len(t['text']) - max_turn_chars} chars]"
        w = t["work"]
        L.append(f"### Turn {t['n']} ({fmt_ts(parse_ts(t['ts']))})")
        L.append(f"> {txt}\n")
        L.append(f"work under this turn: {w['tool_calls']} tool calls, {w['bash_calls']} bash, {w['subagents']} subagents")
        if w["files"]:
            L.append("files: " + ", ".join(f"`{f}`" for f in w["files"][:25]))
            if len(w["files"]) > 25:
                L.append(f"... +{len(w['files']) - 25} more")
        L.append("")

    if led["pre_charter_work"]["tool_calls"]:
        L.append("## UNATTRIBUTED WORK (happened before any human turn)\n")
        L.append(f"{led['pre_charter_work']['tool_calls']} tool calls, files: {led['pre_charter_work']['files']}\n")

    L.append("## 2. FILES TOUCHED -- with the turn that authorized them\n")
    for f, v in sorted(led["files_touched"].items(), key=lambda x: -x[1]["ops"]):
        L.append(f"- `{f}` -- {v['ops']} write/edit ops, under turn(s) {v['turns']}")
    if not led["files_touched"]:
        L.append("- (none)")
    L.append("")

    if led["side_effect_commands"]:
        L.append("## 3. SIDE-EFFECT COMMANDS -- things that changed the world outside this repo\n")
        for c in led["side_effect_commands"]:
            L.append(f"- [turn {c['turn']}] `{c['cmd']}`")
        L.append("")

    if led["subagents"]:
        L.append("## 4. SUBAGENTS SPAWNED\n")
        for a in led["subagents"]:
            L.append(f"- [turn {a['turn']}] {a['type']}: {a['desc']}")
        L.append("")

    L.append("## 5. CLAIMS MADE -- every assertion of completion. Each needs a receipt.\n")
    L.append("`!` = absolute claim (everything/all/fully). Those are the highest-risk.\n")
    for c in led["claims"]:
        mark = "!" if c["absolute"] else " "
        L.append(f"- [{mark}] [turn {c['turn']}] {c['text']}")
    if not led["claims"]:
        L.append("- (none)")
    L.append("")

    L.append("## 6. LOOSE ENDS -- stated intentions, deferrals, stubs, failures\n")
    for c in led["loose_ends"]:
        L.append(f"- [turn {c['turn']}] {c['text']}")
    if not led["loose_ends"]:
        L.append("- (none)")
    L.append("")

    L.append("## 7. TOOL MIX\n")
    L.append(", ".join(f"{k}={v}" for k, v in sorted(led["tool_counts"].items(), key=lambda x: -x[1])))
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--session")
    ap.add_argument("--file")
    ap.add_argument("--cwd")
    ap.add_argument("--json-out")
    ap.add_argument("--digest-out")
    ap.add_argument("--max-turn-chars", type=int, default=1500)
    ap.add_argument("--list", action="store_true", help="list recent transcripts for cwd")
    args = ap.parse_args()

    if args.list:
        pdir = None
        if not args.cwd:
            env_sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
            cur = find_session_anywhere(env_sid) if env_sid else None
            if cur:
                pdir = os.path.dirname(cur)  # this session's project, not the shell's cwd
        pdir = pdir or project_dir(args.cwd or os.getcwd())
        if not os.path.isdir(pdir):
            sys.exit(f"plumb: no transcript directory ({pdir}). Pass --cwd <repo>.")
        files = sorted(
            (os.path.join(pdir, f) for f in os.listdir(pdir) if f.endswith(".jsonl")),
            key=os.path.getmtime,
            reverse=True,
        )[:15]
        if not files:
            # never exit 0 silently -- an empty result must announce itself
            sys.exit(f"plumb: no transcripts in {pdir}")
        for f in files:
            mt = datetime.fromtimestamp(os.path.getmtime(f)).strftime("%Y-%m-%d %H:%M")
            print(f"{mt}  {os.path.basename(f)[:-6]}  {os.path.getsize(f)//1024}KB")
        return

    path, how = resolve_transcript(args)
    led = build_ledger(path, how)
    dig = digest(led, args.max_turn_chars)

    if args.json_out:
        with open(os.path.expanduser(args.json_out), "w") as fh:
            json.dump(led, fh, indent=1)
    if args.digest_out:
        with open(os.path.expanduser(args.digest_out), "w") as fh:
            fh.write(dig)
    if not args.digest_out:
        print(dig)
    else:
        print(f"ledger written: {args.digest_out}" + (f" / {args.json_out}" if args.json_out else ""))


if __name__ == "__main__":
    main()
