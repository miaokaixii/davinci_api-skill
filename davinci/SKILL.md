---
name: davinci
description: Control and inspect DaVinci Resolve through the local scripting API session tool. Use when the user asks to connect to Resolve, inspect the current project/timeline/media pool, create folders, import media, manipulate timelines, query project settings, render/export, or perform any DaVinci Resolve scripting API task. Prefer this skill over ad hoc Resolve Python because it provides a bundled session tool, object selectors, reference lookup, and low-noise query discipline.
---

# DaVinci Resolve API

## Core Rule

Use the bundled session tool and query only what the user needs. Do not run broad initialization sweeps such as enumerating every timeline, every media pool folder, every track item, or all project settings unless the task explicitly requires that scope.

Do not launch `resolve_api_session.py` just to see a `ready` message or test connectivity. If the user asks for a specific Resolve fact, send the required JSONL command(s) in the same invocation and exit.

For any Resolve operation with side effects, think the operation through before touching the project. Identify the actual working unit first: media pool item, timeline item instance, source material name, timeline range, render job, folder, track, or project setting. If those units can differ, do not execute until the distinction is resolved from read-only inspection or explicit user confirmation.

Never use trial-and-correction on live Resolve state. Render queue changes, timeline edits, media pool mutations, project setting changes, imports, exports, deletes, and render starts are high-risk operations. For these, first build a read-only execution model and planned change list; only then mutate.

## Scenarios

- Current timeline name: use `project.GetCurrentTimeline()`, return the name only.
- Current project status: use the minimal connection pattern, return page/database/project/timeline.
- Media pool folders: use session op `media_pool_tree` to output the full recursive folder tree, not one level only.
- Rename media pool clips to source/original material names: read each item's `File Name`, plan `current GetName() -> File Name`, then `SetName()` by current name and verify with `GetClipList()`.
- Create folder: create under current folder by default, then verify with the parent's `GetSubFolderList()`.
- Use `scripts/resolve_api_session.py` for all Resolve API calls.

## Methods

Media pool folder tree:

1. Use `{"op":"media_pool_tree"}` for the full recursive tree.
2. Add `"include_clip_counts":true` only when counts are needed.
3. Use a folder selector only when starting below root.

Batch render by material name:

1. Read current timeline items; collect each item's source material name, `GetStart()`, and `GetEnd()`.
2. Group by source material name; plan one render job per group using min start, max end, and `CustomName = source stem + suffix`.
3. After the plan is coherent, set H.264/render mode/settings, call `AddRenderJob()` per group, then verify with `GetRenderJobList()`.

Rename media pool clips to original source file names:

1. Resolve the target media pool folder and read `GetClipList()` to collect each item's current `GetName()`; make sure names are unique before mutating.
2. For each media pool item, read `GetClipProperty("File Name")`; treat that as the original source filename, and build a `current name -> File Name` change plan.
3. Execute `MediaPoolItem.SetName(new_name)` using the current name selector, not `clip_index`, so list reordering during renames cannot target the wrong clip.
4. Verify with the folder's `GetClipList()` and confirm every displayed clip name now matches the planned `File Name` values.

## Session Tool

Run from any working directory by piping the target command(s) and `exit` in one invocation:

```bash
printf '%s\n' '{"op":"media_pool_tree"}' '{"op":"exit"}' | python ~/.agents/skills/davinci/scripts/resolve_api_session.py
```

For multi-step queries, still send one JSON command per stdin line in the same session:

```json
{"op":"call","object":"resolve","method":"GetVersionString"}
{"op":"call","object":"timeline","method":"GetName","selector":{"timeline":"current"}}
{"op":"media_pool_tree"}
{"op":"describe","object":"media_pool","method":"AddSubFolder"}
{"op":"exit"}
```

Avoid this no-op pattern:

```bash
python ~/.agents/skills/davinci/scripts/resolve_api_session.py
```

It only returns `ready` unless commands are provided on stdin, wasting a Resolve API startup.

The session tool defaults to:

- `references/resolve_scripting_readme.txt` for API parsing.
- `scripts/modules/DaVinciResolveScript.py` for Resolve module import.
- The currently running DaVinci Resolve instance.

Use `--script-lib /path/to/fusionscript.so` only when targeting a non-default Resolve install.

## Minimal Connection Pattern

For "connect and see the current project", run only:

```json
{"op":"call","object":"resolve","method":"GetVersionString"}
{"op":"call","object":"resolve","method":"GetCurrentPage"}
{"op":"call","object":"project_manager","method":"GetCurrentDatabase"}
{"op":"call","object":"project_manager","method":"GetCurrentProject"}
{"op":"call","object":"project","method":"GetCurrentTimeline"}
```

Stop there unless the user asks for more detail. If no current project or timeline exists, report that and ask for the next intended action.

## Media Pool Tree

For a full recursive media pool folder tree, use:

```json
{"op":"media_pool_tree"}
```

To include clip counts per folder:

```json
{"op":"media_pool_tree","include_clip_counts":true}
```

To start from a specific folder:

```json
{"op":"media_pool_tree","selector":{"folder":{"path":["媒体夹 4"]}}}
```

For folder path selectors, omit the displayed root name (`Master`/`Root`); paths are resolved from inside the media pool root.

## Mutation Discipline

Before changing a Resolve project:

1. Model the operation: define the target object type, scope, working unit, side effects, and what will be added/changed/deleted.
2. Perform focused read-only inspection to validate that model. Avoid broad sweeps unless the requested operation truly needs that scope.
3. Produce the planned change list when the operation is high-risk or there is any ambiguity. Include names, ranges, paths, settings, job counts, or IDs as applicable.
4. If the read-only model reveals ambiguous units, stop and ask. Example: "by material name" may mean one render job per source media name, not one job per timeline clip instance.
5. Run the mutation only after the model is coherent and, when needed, confirmed by the user.
6. Verify with the smallest possible follow-up read.

High-risk examples requiring a read-only model before execution:

- Adding, deleting, or starting render jobs.
- Changing timeline contents, marks, tracks, clip state, grades, or linked items.
- Creating, deleting, moving, or importing media pool items or folders.
- Changing project, timeline, render, color management, or delivery settings.

For render queue work, treat "media pool item", "timeline clip instance", and "source material name" as distinct until proven otherwise. If multiple timeline clip instances share the same source name, decide whether the output should be per instance, per contiguous range, or per source name before calling `AddRenderJob`.

Example: create a media pool folder under the current folder:

```json
{"op":"call","object":"media_pool","method":"AddSubFolder","args":[{"$ref":{"object":"folder","selector":"current"}},"测试"]}
```

Then verify the parent folder's subfolder list. If the parent is known by path:

```json
{"op":"call","object":"folder","method":"GetSubFolderList","selector":{"folder":{"path":["媒体夹 4"]}}}
```

## Selectors And Refs

Common selectors:

- Current folder: `"selector":{"folder":"current"}`
- Root folder: `"selector":{"folder":"root"}`
- Folder path: `"selector":{"folder":{"path":["Footage"]}}`
- Current timeline: `"selector":{"timeline":"current"}`
- Timeline by name: `"selector":{"timeline":{"name":"EP56"}}`
- Timeline by index: `"selector":{"timeline":{"index":1}}`

Use `$ref` when a method needs a Resolve object argument:

```json
{"$ref":{"object":"folder","selector":"current"}}
```

Nested selector form also works:

```json
{"$ref":{"object":"folder","selector":{"folder":"current"}}}
```

## Reference Lookup

Keep `SKILL.md` lean. Load references only when needed:

- Start with `references/api-index.md` to find the object-specific file.
- Read one object file such as `references/api-media-pool.md` or `references/api-timeline.md` for method names and signatures.
- Prefer `{"op":"describe","object":"<object>","method":"<method>"}` for exact method documentation without loading a reference file.
- Use `rg` against `references/resolve_api_cli_full.md` only when the object file is not enough.
- Use `references/resolve_scripting_readme.txt` only for upstream details that the generated references do not cover.

Discovery commands:

```json
{"op":"list_objects"}
{"op":"list_methods","object":"media_pool"}
{"op":"describe","object":"media_pool","method":"AddSubFolder"}
```

## Performance Notes

Resolve scripting calls can be slow, and parallel Resolve API calls can queue or stall. Prefer serial calls for live Resolve state. Use parallel shell reads for local reference files, but avoid parallel live Resolve mutations.

Avoid these unless explicitly needed:

- `Project.GetSetting()` with no key, because it returns a large dict.
- Enumerating all timelines and all track items as part of initialization.
- Reading complete folder trees for a simple current-folder task.
- Dumping full clip lists when a count, name, or selected clip would answer the request.
