# Resolve API Reference Index

Use this index to choose the smallest object-specific reference to read. For exact API behavior, prefer the session `describe` op for `<object>.<method>` before reading the large full table.

| Object | CLI object key | Methods | Reference |
| --- | --- | ---: | --- |
| ColorGroup | `color_group` | 5 | `api-color-group.md` |
| Folder | `folder` | 8 | `api-folder.md` |
| Gallery | `gallery` | 8 | `api-gallery.md` |
| GalleryStillAlbum | `gallery_still_album` | 6 | `api-gallery-still-album.md` |
| Graph | `graph` | 11 | `api-graph.md` |
| MediaPool | `media_pool` | 32 | `api-media-pool.md` |
| MediaPoolItem | `media_pool_item` | 35 | `api-media-pool-item.md` |
| MediaStorage | `media_storage` | 9 | `api-media-storage.md` |
| Project | `project` | 45 | `api-project.md` |
| ProjectManager | `project_manager` | 25 | `api-project-manager.md` |
| Resolve | `resolve` | 22 | `api-resolve.md` |
| Timeline | `timeline` | 59 | `api-timeline.md` |
| TimelineItem | `timeline_item` | 80 | `api-timeline-item.md` |

Other references:

- `resolve_api_cli_full.md`: complete generated Markdown table. Use `rg` against this file when object-level files are insufficient.
- `resolve_scripting_readme.txt`: upstream Resolve scripting README used by the CLI parser.
