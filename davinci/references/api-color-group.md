# ColorGroup API

CLI object key: `color_group`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetName` | `--object color_group --method GetName` | `GetName()` | `String` | Returns the name (string) of the ColorGroup. |
| `SetName` | `--object color_group --method SetName` | `SetName(groupName)` | `Bool` | Renames ColorGroup to groupName (string). |
| `GetClipsInTimeline` | `--object color_group --method GetClipsInTimeline` | `GetClipsInTimeline(Timeline=CurrTimeline)` | `[TimelineItem]` | Returns a list of TimelineItem that are in colorGroup in the given Timeline. Timeline is Current Timeline by default. |
| `GetPreClipNodeGraph` | `--object color_group --method GetPreClipNodeGraph` | `GetPreClipNodeGraph()` | `Graph` | Returns the ColorGroup Pre-clip graph. |
| `GetPostClipNodeGraph` | `--object color_group --method GetPostClipNodeGraph` | `GetPostClipNodeGraph()` | `Graph` | Returns the ColorGroup Post-clip graph. |
