#!/usr/bin/env python3
"""
Long-lived JSON Lines session for DaVinci Resolve scripting API.

Start once, keep the Resolve connection open, then send one JSON command per
stdin line. This reuses resolve_api_core.py selectors and serialization.
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

import resolve_api_core as cli


def emit(payload: Dict[str, Any], pretty: bool = False) -> None:
    print(json.dumps(payload, indent=2 if pretty else None, ensure_ascii=False), flush=True)


def captured_error(exc: BaseException, stderr_text: str) -> str:
    for line in reversed([line.strip() for line in stderr_text.splitlines() if line.strip()]):
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(payload, dict) and "error" in payload:
            return str(payload["error"])
    return f"{type(exc).__name__}: {exc}"


class ResolveSession:
    def __init__(self, args: argparse.Namespace):
        self.args = args
        self.registry = cli.parse_readme(Path(args.readme_path).expanduser())
        self.resolve = cli.connect_resolve(args)
        self.ctx = cli.ResolveContext(self.resolve)

    def reconnect(self) -> Dict[str, Any]:
        self.resolve = cli.connect_resolve(self.args)
        self.ctx = cli.ResolveContext(self.resolve)
        return {"ok": True, "op": "reconnect"}

    def list_objects(self) -> Dict[str, Any]:
        return {
            "ok": True,
            "op": "list_objects",
            "objects": [
                {
                    "object": key,
                    "class_name": cli.OBJECT_ALIASES[key],
                    "method_count_main": len(
                        [doc for doc in self.registry.get(key, []) if doc.status == "main"]
                    ),
                }
                for key in sorted(cli.DISCOVERY_OBJECTS)
            ],
        }

    def list_methods(self, request: Dict[str, Any]) -> Dict[str, Any]:
        object_key = request.get("object")
        if object_key not in cli.OBJECT_ALIASES:
            raise ValueError("'object' must be one of: " + ", ".join(sorted(cli.OBJECT_ALIASES)))
        return {
            "ok": True,
            "op": "list_methods",
            "object": object_key,
            "class_name": cli.OBJECT_ALIASES[object_key],
            "methods": [
                {
                    "method": doc.method_name,
                    "signature": doc.signature,
                    "return_type": doc.return_type,
                    "status": doc.status,
                }
                for doc in self.registry.get(object_key, [])
            ],
        }

    def describe(self, request: Dict[str, Any]) -> Dict[str, Any]:
        object_key = request.get("object")
        method_name = request.get("method")
        if object_key not in cli.OBJECT_ALIASES:
            raise ValueError("'object' must be one of: " + ", ".join(sorted(cli.OBJECT_ALIASES)))
        if not method_name:
            raise ValueError("'method' is required")
        doc = cli.doc_lookup(self.registry, object_key, str(method_name))
        if not doc:
            raise ValueError(f"Method not found in README registry: {object_key}.{method_name}")
        return {
            "ok": True,
            "op": "describe",
            "object": doc.object_key,
            "class_name": doc.object_name,
            "method": doc.method_name,
            "signature": doc.signature,
            "return_type": doc.return_type,
            "description": doc.description,
            "status": doc.status,
        }

    def write_doc(self, request: Dict[str, Any]) -> Dict[str, Any]:
        doc_path = Path(request.get("doc_path") or self.args.doc_path).expanduser()
        doc_text = cli.render_doc_table(self.registry)
        doc_path.parent.mkdir(parents=True, exist_ok=True)
        doc_path.write_text(doc_text, encoding="utf-8")
        return {"ok": True, "op": "write_doc", "doc_path": str(doc_path), "bytes": len(doc_text.encode("utf-8"))}

    def media_pool_tree(self, request: Dict[str, Any]) -> Dict[str, Any]:
        include_clip_counts = bool(request.get("include_clip_counts", False))
        start_selector = request.get("selector", {"folder": "root"})
        selector = (
            start_selector.get("folder")
            if isinstance(start_selector, dict) and "folder" in start_selector
            else start_selector
        )
        root = self.ctx.resolve_object("folder", selector)

        def walk(folder: Any, path: List[str], prefix: str, is_last: bool) -> Dict[str, Any]:
            name = cli.maybe_call(folder, "GetName") or "Untitled"
            clips = folder.GetClipList() or [] if include_clip_counts else []
            children = folder.GetSubFolderList() or []
            label = name
            if include_clip_counts:
                label = f"{label} ({len(clips)} clips)"
            connector = "" if not path else ("└── " if is_last else "├── ")
            line = f"{prefix}{connector}{label}"
            child_prefix = prefix + ("" if not path else ("    " if is_last else "│   "))
            child_nodes = [
                walk(child, path + [name], child_prefix, index == len(children) - 1)
                for index, child in enumerate(children)
            ]
            return {
                "name": name,
                "path": path + [name],
                "clip_count": len(clips) if include_clip_counts else None,
                "children": child_nodes,
                "_line": line,
            }

        tree = walk(root, [], "", True)

        lines: List[str] = []

        def collect_lines(node: Dict[str, Any]) -> None:
            lines.append(str(node.pop("_line")))
            for child in node["children"]:
                collect_lines(child)

        collect_lines(tree)
        return {
            "ok": True,
            "op": "media_pool_tree",
            "include_clip_counts": include_clip_counts,
            "tree_text": "\n".join(lines),
            "tree": tree,
        }

    def call(self, request: Dict[str, Any]) -> Dict[str, Any]:
        object_key = request.get("object")
        method_name = request.get("method")
        if object_key not in cli.OBJECT_ALIASES:
            raise ValueError("'object' must be one of: " + ", ".join(sorted(cli.OBJECT_ALIASES)))
        if not method_name:
            raise ValueError("'method' is required")

        selector_json = request.get("selector")
        selector = (
            selector_json.get(object_key)
            if isinstance(selector_json, dict) and object_key in selector_json
            else selector_json
        )
        target = self.ctx.resolve_object(object_key, selector)
        method = getattr(target, str(method_name), None)
        if not callable(method):
            raise ValueError(f"Object {object_key} does not expose callable method {method_name}")

        pos_args = request.get("args", [])
        kw_args = request.get("kwargs", {})
        if not isinstance(pos_args, list):
            raise ValueError("'args' must be an array")
        if not isinstance(kw_args, dict):
            raise ValueError("'kwargs' must be an object")

        resolved_args = cli.resolve_refs(pos_args, self.ctx)
        resolved_kwargs = cli.resolve_refs(kw_args, self.ctx)
        result = method(*resolved_args, **resolved_kwargs)

        payload: Dict[str, Any] = {
            "ok": True,
            "op": "call",
            "object": object_key,
            "method": method_name,
            "class_name": cli.OBJECT_ALIASES[object_key],
            "selector": selector_json,
            "args": cli.serialize_result(resolved_args),
            "kwargs": cli.serialize_result(resolved_kwargs),
            "result": cli.serialize_result(result),
        }
        doc = cli.doc_lookup(self.registry, object_key, str(method_name))
        if doc:
            payload["doc"] = {
                "signature": doc.signature,
                "return_type": doc.return_type,
                "description": doc.description,
                "status": doc.status,
            }
        return payload

    def handle(self, request: Dict[str, Any]) -> Dict[str, Any]:
        op = request.get("op")
        if not op and request.get("object") and request.get("method"):
            op = "call"
        if op == "ping":
            return {"ok": True, "op": "ping"}
        if op == "reconnect":
            return self.reconnect()
        if op == "list_objects":
            return self.list_objects()
        if op == "list_methods":
            return self.list_methods(request)
        if op == "describe":
            return self.describe(request)
        if op == "write_doc":
            return self.write_doc(request)
        if op == "media_pool_tree":
            return self.media_pool_tree(request)
        if op == "call":
            return self.call(request)
        if op in ("exit", "quit"):
            return {"ok": True, "op": op, "exit": True}
        raise ValueError(f"Unsupported op: {op!r}")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Long-lived DaVinci Resolve API JSON Lines session")
    parser.add_argument("--readme-path", default=str(cli.DEFAULT_README))
    parser.add_argument("--module-path")
    parser.add_argument("--api-path")
    parser.add_argument("--script-lib")
    parser.add_argument("--doc-path", default=str(cli.DEFAULT_DOC_PATH))
    parser.add_argument("--pretty", action="store_true")
    parser.add_argument("--no-ready", action="store_true")
    return parser


def main() -> None:
    args = build_arg_parser().parse_args()
    session = ResolveSession(args)
    if not args.no_ready:
        emit({"ok": True, "op": "ready", "protocol": "jsonl", "commands": ["call", "list_objects", "list_methods", "describe", "write_doc", "media_pool_tree", "reconnect", "ping", "exit"]}, args.pretty)

    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        stderr_buffer = io.StringIO()
        try:
            request = json.loads(line)
            if not isinstance(request, dict):
                raise ValueError("Request must be a JSON object")
            with contextlib.redirect_stderr(stderr_buffer):
                response = session.handle(request)
        except BaseException as exc:
            response = {"ok": False, "error": captured_error(exc, stderr_buffer.getvalue())}
        emit(response, args.pretty)
        if response.get("exit"):
            break


if __name__ == "__main__":
    main()
