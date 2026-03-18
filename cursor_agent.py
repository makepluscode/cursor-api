#!/usr/bin/env python3
"""Cursor Cloud Agents API - Minimal Example

Usage:
    python cursor_agent.py whoami
    python cursor_agent.py models
    python cursor_agent.py list
    python cursor_agent.py launch "Add a README.md with project overview"
    python cursor_agent.py status <agent_id>
    python cursor_agent.py conversation <agent_id>
    python cursor_agent.py stop <agent_id>
    python cursor_agent.py delete <agent_id>
"""

import argparse
import json
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "https://api.cursor.com"


def get_api_key():
    key = os.getenv("CURSOR_API_KEY")
    if not key:
        print("Error: CURSOR_API_KEY not set. Copy .env.example to .env and fill in your key.")
        sys.exit(1)
    return key


def api(method, path, **kwargs):
    url = f"{BASE_URL}{path}"
    resp = requests.request(method, url, auth=(get_api_key(), ""), **kwargs)

    if resp.status_code >= 400:
        print(f"[{resp.status_code}] {resp.text}")
        sys.exit(1)

    data = resp.json()
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return data


# ── Commands ──────────────────────────────────────────────────────

def cmd_whoami(_args):
    """GET /v0/me — show API key info."""
    api("GET", "/v0/me")


def cmd_models(_args):
    """GET /v0/models — list available models."""
    api("GET", "/v0/models")


def cmd_list(_args):
    """GET /v0/agents — list cloud agents."""
    api("GET", "/v0/agents", params={"limit": 10})


def cmd_launch(args):
    """POST /v0/agents — launch a new agent."""
    repo = os.getenv("GITHUB_REPO")
    if not repo:
        print("Error: GITHUB_REPO not set in .env")
        sys.exit(1)

    body = {
        "prompt": {"text": args.prompt},
        "source": {"repository": repo, "ref": args.ref},
        "target": {"autoCreatePr": args.pr},
    }
    api("POST", "/v0/agents", json=body)


def cmd_status(args):
    """GET /v0/agents/:id — get agent status."""
    api("GET", f"/v0/agents/{args.agent_id}")


def cmd_conversation(args):
    """GET /v0/agents/:id/conversation — get agent conversation."""
    api("GET", f"/v0/agents/{args.agent_id}/conversation")


def cmd_stop(args):
    """POST /v0/agents/:id/stop — stop a running agent."""
    api("POST", f"/v0/agents/{args.agent_id}/stop")


def cmd_delete(args):
    """DELETE /v0/agents/:id — delete an agent."""
    api("DELETE", f"/v0/agents/{args.agent_id}")


# ── CLI ───────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Cursor Cloud Agents API example")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("whoami", help="Show API key info")
    sub.add_parser("models", help="List available models")
    sub.add_parser("list", help="List cloud agents")

    p_launch = sub.add_parser("launch", help="Launch a new agent")
    p_launch.add_argument("prompt", help="Task instruction for the agent")
    p_launch.add_argument("--ref", default="main", help="Git ref (default: main)")
    p_launch.add_argument("--pr", action="store_true", help="Auto-create PR on completion")

    p_status = sub.add_parser("status", help="Get agent status")
    p_status.add_argument("agent_id", help="Agent ID (e.g. bc_abc123)")

    p_conv = sub.add_parser("conversation", help="Get agent conversation")
    p_conv.add_argument("agent_id", help="Agent ID")

    p_stop = sub.add_parser("stop", help="Stop a running agent")
    p_stop.add_argument("agent_id", help="Agent ID")

    p_delete = sub.add_parser("delete", help="Delete an agent")
    p_delete.add_argument("agent_id", help="Agent ID")

    args = parser.parse_args()

    dispatch = {
        "whoami": cmd_whoami,
        "models": cmd_models,
        "list": cmd_list,
        "launch": cmd_launch,
        "status": cmd_status,
        "conversation": cmd_conversation,
        "stop": cmd_stop,
        "delete": cmd_delete,
    }
    dispatch[args.command](args)


if __name__ == "__main__":
    main()
