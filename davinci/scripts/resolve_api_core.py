#!/usr/bin/env python3
"""
Shared core helpers for DaVinci Resolve scripting API tools.
"""

from __future__ import annotations

import importlib
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence, Tuple


SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_README = SKILL_DIR / "references" / "resolve_scripting_readme.txt"
DEFAULT_MODULE_PATH = SKILL_DIR / "scripts" / "modules"
DEFAULT_DOC_PATH = SKILL_DIR / "references" / "resolve_api_cli_full.md"

OBJECT_ALIASES = {
    "resolve": "Resolve",
    "project_manager": "ProjectManager",
    "project": "Project",
    "media_storage": "MediaStorage",
    "media_pool": "MediaPool",
    "folder": "Folder",
    "media_pool_item": "MediaPoolItem",
    "timeline": "Timeline",
    "timeline_item": "TimelineItem",
    "gallery": "Gallery",
    "gallery_still_album": "GalleryStillAlbum",
    "graph": "Graph",
    "color_group": "ColorGroup",
}

CLASS_TO_SELECTOR_KEY = {
    "Resolve": "resolve",
    "ProjectManager": "project_manager",
    "Project": "project",
    "MediaStorage": "media_storage",
    "MediaPool": "media_pool",
    "Folder": "folder",
    "MediaPoolItem": "media_pool_item",
    "Timeline": "timeline",
    "TimelineItem": "timeline_item",
    "Gallery": "gallery",
    "GalleryStillAlbum": "gallery_still_album",
    "Graph": "graph",
    "ColorGroup": "color_group",
}

DISCOVERY_OBJECTS = tuple(OBJECT_ALIASES.keys())

STRUCTURAL_HEADERS = {
    "DaVinci Resolve API",
    "List and Dict Data Structures",
    "Looking up Project and Clip properties",
    "Looking up Render Settings",
    "Looking up timeline export properties",
    "Looking up Timeline item properties",
    "ExportLUT notes",
    "Deprecated Resolve API Functions",
    "Unsupported Resolve API Functions",
    "Cloud Projects Settings",
    "Audio Sync Settings",
    "Audio Mapping",
    "Auto Caption Settings",
    "Cache Mode information",
    "Keyframe Mode information",
    "Unsupported exportType types",
}


@dataclass
class MethodDoc:
    object_name: str
    object_key: str
    method_name: str
    signature: str
    return_type: str
    description: str
    status: str


def fail(message: str, code: int = 1) -> None:
    print(json.dumps({"ok": False, "error": message}, ensure_ascii=False), file=sys.stderr)
    raise SystemExit(code)


def to_object_key(object_name: str) -> Optional[str]:
    for key, value in OBJECT_ALIASES.items():
        if value == object_name:
            return key
    return None


def parse_readme(readme_path: Path) -> Dict[str, List[MethodDoc]]:
    if not readme_path.exists():
        fail(f"README not found: {readme_path}")

    lines = readme_path.read_text(encoding="utf-8", errors="ignore").splitlines()
    methods: Dict[str, List[MethodDoc]] = {}
    current_section = "main"
    current_object: Optional[str] = None
    i = 0

    object_header_re = re.compile(r"^[A-Za-z][A-Za-z0-9 ]+$")
    method_start_re = re.compile(r"^  ([A-Za-z_][A-Za-z0-9_]*)\((.*)$")

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped == "Deprecated Resolve API Functions":
            current_section = "deprecated"
            current_object = None
            i += 1
            continue
        if stripped == "Unsupported Resolve API Functions":
            current_section = "unsupported"
            current_object = None
            i += 1
            continue

        if object_header_re.match(stripped) and stripped not in STRUCTURAL_HEADERS:
            object_key = to_object_key(stripped)
            current_object = stripped if object_key else None
            i += 1
            continue

        match = method_start_re.match(line)
        if match and current_object:
            method_name = match.group(1)
            j = i
            header_lines: List[str] = []
            while j < len(lines):
                header_lines.append(lines[j].strip())
                if "-->" in lines[j]:
                    break
                j += 1
            if j >= len(lines) or "-->" not in lines[j]:
                i += 1
                continue

            joined_header = " ".join(part for part in header_lines if part)
            before_arrow, after_arrow = joined_header.split("-->", 1)
            before_arrow = before_arrow.strip()
            if before_arrow.startswith(method_name + "("):
                signature = before_arrow
            else:
                signature = before_arrow
            if "#" in after_arrow:
                return_part, desc_part = after_arrow.split("#", 1)
            else:
                return_part, desc_part = after_arrow, ""
            return_type = return_part.strip()
            description_parts = [desc_part.strip()]

            j += 1
            while j < len(lines):
                next_line = lines[j]
                if method_start_re.match(next_line):
                    break
                next_stripped = next_line.strip()
                if next_stripped in STRUCTURAL_HEADERS:
                    break
                if object_header_re.match(next_stripped) and next_stripped not in STRUCTURAL_HEADERS:
                    break
                if next_line.startswith("                 "):
                    fragment = next_stripped
                    if fragment.startswith("#"):
                        fragment = fragment[1:].strip()
                    if fragment:
                        description_parts.append(fragment)
                j += 1

            object_key = to_object_key(current_object)
            if object_key:
                methods.setdefault(object_key, []).append(
                    MethodDoc(
                        object_name=current_object,
                        object_key=object_key,
                        method_name=method_name,
                        signature=signature,
                        return_type=return_type,
                        description=" ".join(part for part in description_parts if part),
                        status=current_section,
                    )
                )
            i = j
            continue

        i += 1

    return methods


def load_resolve_module(args: argparse.Namespace):
    script_lib = args.script_lib
    module_path = Path(args.module_path).expanduser() if args.module_path else None
    api_path = Path(args.api_path).expanduser() if args.api_path else None

    if script_lib:
        os.environ["RESOLVE_SCRIPT_LIB"] = str(Path(script_lib).expanduser())
    if api_path and not module_path:
        module_path = api_path / "Modules"
    if module_path:
        sys.path.insert(0, str(module_path))
    elif str(DEFAULT_MODULE_PATH) not in sys.path:
        sys.path.insert(0, str(DEFAULT_MODULE_PATH))

    try:
        return importlib.import_module("DaVinciResolveScript")
    except Exception as exc:
        fail(
            "Unable to import DaVinciResolveScript. "
            f"module_path={module_path or DEFAULT_MODULE_PATH}, "
            f"script_lib={os.environ.get('RESOLVE_SCRIPT_LIB', '')}, error={exc}"
        )


def connect_resolve(args: argparse.Namespace):
    module = load_resolve_module(args)
    try:
        resolve = module.scriptapp("Resolve")
    except Exception as exc:
        fail(f"Unable to call scriptapp('Resolve'): {exc}")
    if not resolve:
        fail("scriptapp('Resolve') returned no object. Check that DaVinci Resolve is running.")
    return resolve


def maybe_call(obj: Any, method_name: str) -> Any:
    method = getattr(obj, method_name, None)
    if callable(method):
        try:
            return method()
        except Exception:
            return None
    return None


def summarize_remote_object(obj: Any) -> Dict[str, Any]:
    class_name = type(obj).__name__
    summary: Dict[str, Any] = {
        "object_type": class_name,
        "selector_key": CLASS_TO_SELECTOR_KEY.get(class_name),
    }
    for key, method_name in [
        ("name", "GetName"),
        ("unique_id", "GetUniqueId"),
        ("media_id", "GetMediaId"),
        ("current_folder", "GetCurrentFolder"),
        ("track_type_and_index", "GetTrackTypeAndIndex"),
    ]:
        value = maybe_call(obj, method_name)
        if value not in (None, "", [], {}):
            summary[key] = value
    return summary


def serialize_result(value: Any) -> Any:
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(key): serialize_result(val) for key, val in value.items()}
    if isinstance(value, (list, tuple)):
        return [serialize_result(item) for item in value]
    return summarize_remote_object(value)


class ResolveContext:
    def __init__(self, resolve: Any):
        self.resolve = resolve

    def project_manager(self):
        return self.resolve.GetProjectManager()

    def media_storage(self):
        return self.resolve.GetMediaStorage()

    def current_project(self):
        project = self.project_manager().GetCurrentProject()
        if not project:
            fail("No current project is open in Resolve.")
        return project

    def ensure_project(self, spec: Any = None):
        if spec in (None, "current"):
            return self.current_project()
        if isinstance(spec, dict):
            name = spec.get("name")
            if not name:
                fail("Project selector dict requires a 'name'.")
            current = self.project_manager().GetCurrentProject()
            if current and maybe_call(current, "GetName") == name:
                return current
            project = self.project_manager().LoadProject(name)
            if not project:
                fail(f"Unable to load project by name: {name}")
            return project
        if isinstance(spec, str):
            return self.ensure_project({"name": spec})
        fail(f"Unsupported project selector: {spec!r}")

    def timeline_by_name(self, project: Any, name: str):
        count = project.GetTimelineCount()
        for index in range(1, count + 1):
            timeline = project.GetTimelineByIndex(index)
            if timeline and maybe_call(timeline, "GetName") == name:
                return timeline
        return None

    def ensure_timeline(self, spec: Any = None):
        if spec in (None, "current"):
            timeline = self.current_project().GetCurrentTimeline()
            if not timeline:
                fail("No current timeline is active.")
            return timeline
        if isinstance(spec, dict):
            project = self.ensure_project(spec.get("project", "current"))
            if spec.get("current") is True:
                timeline = project.GetCurrentTimeline()
                if timeline:
                    return timeline
                fail("Project has no current timeline.")
            if "index" in spec:
                timeline = project.GetTimelineByIndex(int(spec["index"]))
                if not timeline:
                    fail(f"Unable to find timeline at index {spec['index']}.")
                return timeline
            if "name" in spec:
                timeline = self.timeline_by_name(project, str(spec["name"]))
                if not timeline:
                    fail(f"Unable to find timeline named {spec['name']}.")
                return timeline
        fail(f"Unsupported timeline selector: {spec!r}")

    def ensure_media_pool(self, spec: Any = None):
        if spec in (None, "current"):
            return self.current_project().GetMediaPool()
        if isinstance(spec, dict):
            project = self.ensure_project(spec.get("project", "current"))
            return project.GetMediaPool()
        fail(f"Unsupported media_pool selector: {spec!r}")

    def folder_from_path(self, media_pool: Any, path_parts: Sequence[str]):
        root = media_pool.GetRootFolder()
        if not path_parts:
            return root
        normalized = list(path_parts)
        if normalized and normalized[0] == "Root":
            normalized = normalized[1:]
        folder = root
        for part in normalized:
            candidates = folder.GetSubFolderList() or []
            next_folder = None
            for candidate in candidates:
                if maybe_call(candidate, "GetName") == part:
                    next_folder = candidate
                    break
            if not next_folder:
                fail(f"Unable to find folder path component '{part}' under '{maybe_call(folder, 'GetName') or 'Root'}'.")
            folder = next_folder
        return folder

    def ensure_folder(self, spec: Any = None):
        if spec in (None, "current"):
            folder = self.current_project().GetMediaPool().GetCurrentFolder()
            if not folder:
                fail("No current media pool folder is active.")
            return folder
        if spec == "root":
            return self.current_project().GetMediaPool().GetRootFolder()
        if isinstance(spec, dict):
            media_pool = self.ensure_media_pool({"project": spec.get("project", "current")})
            path_parts = spec.get("path", [])
            if isinstance(path_parts, str):
                path_parts = [part for part in path_parts.split("/") if part]
            return self.folder_from_path(media_pool, path_parts)
        fail(f"Unsupported folder selector: {spec!r}")

    def clip_from_folder(self, folder: Any, spec: Dict[str, Any]):
        clips = folder.GetClipList() or []
        if "clip_index" in spec:
            index = int(spec["clip_index"])
            if index < 1 or index > len(clips):
                fail(f"clip_index out of range: {index}")
            return clips[index - 1]
        if "name" in spec:
            name = str(spec["name"])
            matches = [clip for clip in clips if maybe_call(clip, "GetName") == name]
            if not matches:
                fail(f"Unable to find media pool item named '{name}'.")
            if len(matches) > 1:
                fail(f"Multiple media pool items named '{name}'. Use clip_index instead.")
            return matches[0]
        fail("media_pool_item selector requires 'clip_index' or 'name'.")

    def ensure_media_pool_item(self, spec: Any = None):
        if spec == "selected":
            clips = self.current_project().GetMediaPool().GetSelectedClips() or []
            if not clips:
                fail("No selected MediaPoolItem in current media pool.")
            if len(clips) > 1:
                fail("Multiple selected MediaPoolItems. Use an explicit selector.")
            return clips[0]
        if isinstance(spec, dict):
            folder_spec = {
                "project": spec.get("project", "current"),
                "path": spec.get("folder_path", []),
            }
            folder = self.ensure_folder(folder_spec)
            return self.clip_from_folder(folder, spec)
        fail(f"Unsupported media_pool_item selector: {spec!r}")

    def ensure_timeline_item(self, spec: Any = None):
        if spec in (None, "current_video_item"):
            item = self.ensure_timeline("current").GetCurrentVideoItem()
            if not item:
                fail("No current video timeline item is active.")
            return item
        if isinstance(spec, dict):
            timeline = self.ensure_timeline(spec.get("timeline", "current"))
            track_type = spec.get("track_type")
            track_index = spec.get("track_index")
            item_index = spec.get("item_index")
            if not all(value is not None for value in (track_type, track_index, item_index)):
                fail("timeline_item selector requires track_type, track_index, and item_index.")
            items = timeline.GetItemListInTrack(str(track_type), int(track_index)) or []
            idx = int(item_index)
            if idx < 1 or idx > len(items):
                fail(f"timeline_item item_index out of range: {idx}")
            return items[idx - 1]
        fail(f"Unsupported timeline_item selector: {spec!r}")

    def ensure_gallery(self, spec: Any = None):
        if spec in (None, "current"):
            return self.current_project().GetGallery()
        if isinstance(spec, dict):
            project = self.ensure_project(spec.get("project", "current"))
            return project.GetGallery()
        fail(f"Unsupported gallery selector: {spec!r}")

    def ensure_gallery_still_album(self, spec: Any = None):
        gallery = self.ensure_gallery("current")
        if spec in (None, "current"):
            album = gallery.GetCurrentStillAlbum()
            if not album:
                fail("No current gallery still album is active.")
            return album
        if isinstance(spec, dict):
            collection = gallery.GetGalleryPowerGradeAlbums() if spec.get("powergrade") else gallery.GetGalleryStillAlbums()
            collection = collection or []
            if "index" in spec:
                idx = int(spec["index"])
                if idx < 1 or idx > len(collection):
                    fail(f"gallery_still_album index out of range: {idx}")
                return collection[idx - 1]
            if "name" in spec:
                name = str(spec["name"])
                matches = [album for album in collection if gallery.GetAlbumName(album) == name]
                if not matches:
                    fail(f"Unable to find gallery album named '{name}'.")
                if len(matches) > 1:
                    fail(f"Multiple gallery albums named '{name}'. Use index instead.")
                return matches[0]
        fail(f"Unsupported gallery_still_album selector: {spec!r}")

    def ensure_color_group(self, spec: Any = None):
        if not isinstance(spec, dict):
            fail("color_group selector requires a dict with at least 'name'.")
        project = self.ensure_project(spec.get("project", "current"))
        timeline = self.ensure_timeline(spec.get("timeline", {"project": maybe_call(project, 'GetName') or 'current', "current": True}))
        name = spec.get("name")
        if not name:
            fail("color_group selector requires 'name'.")
        for group in project.GetColorGroupsList() or []:
            if maybe_call(group, "GetName") == name:
                return group
        for group in timeline.GetColorGroupsList() or []:
            if maybe_call(group, "GetName") == name:
                return group
        fail(f"Unable to find color group named '{name}'.")

    def ensure_graph(self, spec: Any = None):
        if not isinstance(spec, dict):
            fail("graph selector requires a dict.")
        if "timeline_item" in spec:
            item = self.ensure_timeline_item(spec["timeline_item"])
            layer_idx = spec.get("layer_idx")
            return item.GetNodeGraph(int(layer_idx)) if layer_idx is not None else item.GetNodeGraph()
        if "color_group" in spec:
            group = self.ensure_color_group(spec["color_group"])
            graph_scope = spec.get("scope", "pre")
            if graph_scope == "pre":
                return group.GetPreClipNodeGraph()
            if graph_scope == "post":
                return group.GetPostClipNodeGraph()
            fail("graph selector scope must be 'pre' or 'post'.")
        fail("graph selector must contain 'timeline_item' or 'color_group'.")

    def resolve_object(self, object_key: str, selector: Any = None):
        if object_key == "resolve":
            return self.resolve
        if object_key == "project_manager":
            return self.project_manager()
        if object_key == "project":
            return self.ensure_project(selector)
        if object_key == "media_storage":
            return self.media_storage()
        if object_key == "media_pool":
            return self.ensure_media_pool(selector)
        if object_key == "folder":
            return self.ensure_folder(selector)
        if object_key == "media_pool_item":
            return self.ensure_media_pool_item(selector)
        if object_key == "timeline":
            return self.ensure_timeline(selector)
        if object_key == "timeline_item":
            return self.ensure_timeline_item(selector)
        if object_key == "gallery":
            return self.ensure_gallery(selector)
        if object_key == "gallery_still_album":
            return self.ensure_gallery_still_album(selector)
        if object_key == "graph":
            return self.ensure_graph(selector)
        if object_key == "color_group":
            return self.ensure_color_group(selector)
        fail(f"Unsupported object key: {object_key}")


def parse_json_flag(raw: Optional[str], default: Any) -> Any:
    if raw is None:
        return default
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        fail(f"Invalid JSON: {raw!r}. {exc}")


def resolve_refs(value: Any, ctx: ResolveContext) -> Any:
    if isinstance(value, list):
        return [resolve_refs(item, ctx) for item in value]
    if isinstance(value, dict):
        if "$ref" in value:
            ref = value["$ref"]
            if not isinstance(ref, dict):
                fail("$ref must be a dict.")
            object_key = ref.get("object")
            if object_key not in OBJECT_ALIASES:
                fail(f"$ref object must be one of {sorted(OBJECT_ALIASES)}")
            raw_selector = ref.get("selector")
            selector = raw_selector.get(object_key) if isinstance(raw_selector, dict) else None
            if selector is None and ref.get("selector") == object_key:
                selector = ref["selector"]
            if selector is None and isinstance(ref.get("selector"), (str, dict)):
                selector = ref.get("selector")
            return ctx.resolve_object(object_key, selector)
        return {key: resolve_refs(val, ctx) for key, val in value.items()}
    return value


def render_doc_table(registry: Dict[str, List[MethodDoc]]) -> str:
    lines: List[str] = []
    lines.append("# Resolve API CLI")
    lines.append("")
    lines.append("## 使用总览")
    lines.append("")
    lines.append("- 默认连接当前运行中的 DaVinci Resolve。")
    lines.append("- 切换不同版本时，优先通过 `--script-lib` 指向目标版本的 `fusionscript.so/.dll`。")
    lines.append("- `object` 选择对象类型，`method` 选择方法，`selector` 负责定位当前对象。")
    lines.append("- `args` 使用 JSON 数组，`kwargs` 使用 JSON 对象。")
    lines.append("- 遇到需要 Resolve 原生对象的参数时，用 `$ref`。")
    lines.append("- 默认输出 JSON，加 `--pretty` 输出缩进格式。")
    lines.append("")
    lines.append("### 示例")
    lines.append("")
    lines.append("```bash")
    lines.append("python tools/resolve_api_session.py")
    lines.append('{"op":"call","object":"resolve","method":"GetVersionString"}')
    lines.append('{"op":"call","object":"timeline","method":"GetName","selector":{"timeline":"current"}}')
    lines.append('{"op":"call","object":"folder","method":"GetClipList","selector":{"folder":{"path":["Root","Footage"]}}}')
    lines.append("```")
    lines.append("")
    lines.append("### `$ref` 示例")
    lines.append("")
    lines.append("```json")
    lines.append("{")
    lines.append('  "$ref": {')
    lines.append('    "object": "media_pool_item",')
    lines.append('    "selector": {')
    lines.append('      "media_pool_item": {')
    lines.append('        "folder_path": ["Root"],')
    lines.append('        "clip_index": 1')
    lines.append("      }")
    lines.append("    }")
    lines.append("  }")
    lines.append("}")
    lines.append("```")
    lines.append("")
    lines.append("## API 总表")
    lines.append("")
    lines.append("| 对象 | 方法 | Session 调用 | 输入格式 | 输出 | 实际意义 | 备注 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for object_key in sorted(registry):
        docs = [doc for doc in registry[object_key] if doc.status == "main"]
        for doc in docs:
            cli_call = f'`{{"op":"call","object":"{doc.object_key}","method":"{doc.method_name}"}}`'
            input_fmt = f"`{doc.signature}`"
            output = f"`{doc.return_type}`"
            meaning = doc.description.replace("|", "\\|")
            lines.append(
                f"| {doc.object_name} | `{doc.method_name}` | {cli_call} | {input_fmt} | {output} | {meaning} | 主 API |"
            )
    lines.append("")
    lines.append("## 非主 API 状态")
    lines.append("")
    lines.append("- deprecated 和 unsupported 方法仍会从 README 中解析出来，用于 `--describe` 查询。")
    lines.append("- 该文档基于 `Scripting/README.txt`，版本标记为 `Last Updated: 7 Oct 2025`。")
    return "\n".join(lines) + "\n"


def doc_lookup(registry: Dict[str, List[MethodDoc]], object_key: str, method_name: str) -> Optional[MethodDoc]:
    for doc in registry.get(object_key, []):
        if doc.method_name == method_name:
            return doc
    return None
