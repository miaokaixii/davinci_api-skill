# Folder API

CLI object key: `folder`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetClipList` | `--object folder --method GetClipList` | `GetClipList()` | `[clips...]` | Returns a list of clips (items) within the folder. |
| `GetName` | `--object folder --method GetName` | `GetName()` | `string` | Returns the media folder name. |
| `GetSubFolderList` | `--object folder --method GetSubFolderList` | `GetSubFolderList()` | `[folders...]` | Returns a list of subfolders in the folder. |
| `GetIsFolderStale` | `--object folder --method GetIsFolderStale` | `GetIsFolderStale()` | `bool` | Returns true if folder is stale in collaboration mode, false otherwise |
| `GetUniqueId` | `--object folder --method GetUniqueId` | `GetUniqueId()` | `string` | Returns a unique ID for the media pool folder |
| `Export` | `--object folder --method Export` | `Export(filePath)` | `bool` | Returns true if export of DRB folder to filePath is successful, false otherwise |
| `TranscribeAudio` | `--object folder --method TranscribeAudio` | `TranscribeAudio()` | `Bool` | Transcribes audio of the MediaPoolItems within the folder and nested folders. Returns True if successful; False otherwise |
| `ClearTranscription` | `--object folder --method ClearTranscription` | `ClearTranscription()` | `Bool` | Clears audio transcription of the MediaPoolItems within the folder and nested folders. Returns True if successful; False otherwise. |
