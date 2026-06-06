# MediaStorage API

CLI object key: `media_storage`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetMountedVolumeList` | `--object media_storage --method GetMountedVolumeList` | `GetMountedVolumeList()` | `[paths...]` | Returns list of folder paths corresponding to mounted volumes displayed in Resolve’s Media Storage. |
| `GetSubFolderList` | `--object media_storage --method GetSubFolderList` | `GetSubFolderList(folderPath)` | `[paths...]` | Returns list of folder paths in the given absolute folder path. |
| `GetFileList` | `--object media_storage --method GetFileList` | `GetFileList(folderPath)` | `[paths...]` | Returns list of media and file listings in the given absolute folder path. Note that media listings may be logically consolidated entries. |
| `RevealInStorage` | `--object media_storage --method RevealInStorage` | `RevealInStorage(path)` | `Bool` | Expands and displays given file/folder path in Resolve’s Media Storage. |
| `AddItemListToMediaPool` | `--object media_storage --method AddItemListToMediaPool` | `AddItemListToMediaPool(item1, item2, ...)` | `[clips...]` | Adds specified file/folder paths from Media Storage into current Media Pool folder. Input is one or more file/folder paths. Returns a list of the MediaPoolItems created. |
| `AddItemListToMediaPool` | `--object media_storage --method AddItemListToMediaPool` | `AddItemListToMediaPool([items...])` | `[clips...]` | Adds specified file/folder paths from Media Storage into current Media Pool folder. Input is an array of file/folder paths. Returns a list of the MediaPoolItems created. |
| `AddItemListToMediaPool` | `--object media_storage --method AddItemListToMediaPool` | `AddItemListToMediaPool([{itemInfo}, ...])` | `[clips...]` | Adds list of itemInfos specified as dict of "media", "startFrame" (int), "endFrame" (int) from Media Storage into current Media Pool folder. Returns a list of the MediaPoolItems created. |
| `AddClipMattesToMediaPool` | `--object media_storage --method AddClipMattesToMediaPool` | `AddClipMattesToMediaPool(MediaPoolItem, [paths], stereoEye)` | `Bool` | Adds specified media files as mattes for the specified MediaPoolItem. StereoEye is an optional argument for specifying which eye to add the matte to for stereo clips ("left" or "right"). Returns True if successful. |
| `AddTimelineMattesToMediaPool` | `--object media_storage --method AddTimelineMattesToMediaPool` | `AddTimelineMattesToMediaPool([paths])` | `[MediaPoolItems]` | Adds specified media files as timeline mattes in current media pool folder. Returns a list of created MediaPoolItems. |
