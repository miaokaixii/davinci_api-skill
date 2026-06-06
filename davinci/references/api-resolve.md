# Resolve API

CLI object key: `resolve`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `Fusion` | `--object resolve --method Fusion` | `Fusion()` | `Fusion` | Returns the Fusion object. Starting point for Fusion scripts. |
| `GetMediaStorage` | `--object resolve --method GetMediaStorage` | `GetMediaStorage()` | `MediaStorage` | Returns the media storage object to query and act on media locations. |
| `GetProjectManager` | `--object resolve --method GetProjectManager` | `GetProjectManager()` | `ProjectManager` | Returns the project manager object for currently open database. |
| `OpenPage` | `--object resolve --method OpenPage` | `OpenPage(pageName)` | `Bool` | Switches to indicated page in DaVinci Resolve. Input can be one of ("media", "cut", "edit", "fusion", "color", "fairlight", "deliver"). |
| `GetCurrentPage` | `--object resolve --method GetCurrentPage` | `GetCurrentPage()` | `String` | Returns the page currently displayed in the main window. Returned value can be one of ("media", "cut", "edit", "fusion", "color", "fairlight", "deliver", None). |
| `GetProductName` | `--object resolve --method GetProductName` | `GetProductName()` | `string` | Returns product name. |
| `GetVersion` | `--object resolve --method GetVersion` | `GetVersion()` | `[version fields]` | Returns list of product version fields in [major, minor, patch, build, suffix] format. |
| `GetVersionString` | `--object resolve --method GetVersionString` | `GetVersionString()` | `string` | Returns product version in "major.minor.patch[suffix].build" format. |
| `LoadLayoutPreset` | `--object resolve --method LoadLayoutPreset` | `LoadLayoutPreset(presetName)` | `Bool` | Loads UI layout from saved preset named 'presetName'. |
| `UpdateLayoutPreset` | `--object resolve --method UpdateLayoutPreset` | `UpdateLayoutPreset(presetName)` | `Bool` | Overwrites preset named 'presetName' with current UI layout. |
| `ExportLayoutPreset` | `--object resolve --method ExportLayoutPreset` | `ExportLayoutPreset(presetName, presetFilePath)` | `Bool` | Exports preset named 'presetName' to path 'presetFilePath'. |
| `DeleteLayoutPreset` | `--object resolve --method DeleteLayoutPreset` | `DeleteLayoutPreset(presetName)` | `Bool` | Deletes preset named 'presetName'. |
| `SaveLayoutPreset` | `--object resolve --method SaveLayoutPreset` | `SaveLayoutPreset(presetName)` | `Bool` | Saves current UI layout as a preset named 'presetName'. |
| `ImportLayoutPreset` | `--object resolve --method ImportLayoutPreset` | `ImportLayoutPreset(presetFilePath, presetName)` | `Bool` | Imports preset from path 'presetFilePath'. The optional argument 'presetName' specifies how the preset shall be named. If not specified, the preset is named based on the filename. |
| `Quit` | `--object resolve --method Quit` | `Quit()` | `None` | Quits the Resolve App. |
| `ImportRenderPreset` | `--object resolve --method ImportRenderPreset` | `ImportRenderPreset(presetPath)` | `Bool` | Import a preset from presetPath (string) and set it as current preset for rendering. |
| `ExportRenderPreset` | `--object resolve --method ExportRenderPreset` | `ExportRenderPreset(presetName, exportPath)` | `Bool` | Export a preset to a given path (string) if presetName(string) exists. |
| `ImportBurnInPreset` | `--object resolve --method ImportBurnInPreset` | `ImportBurnInPreset(presetPath)` | `Bool` | Import a data burn in preset from a given presetPath (string) |
| `ExportBurnInPreset` | `--object resolve --method ExportBurnInPreset` | `ExportBurnInPreset(presetName, exportPath)` | `Bool` | Export a data burn in preset to a given path (string) if presetName (string) exists. |
| `GetKeyframeMode` | `--object resolve --method GetKeyframeMode` | `GetKeyframeMode()` | `keyframeMode` | Returns the currently set keyframe mode (int). Refer to section 'Keyframe Mode information' below for details. |
| `SetKeyframeMode` | `--object resolve --method SetKeyframeMode` | `SetKeyframeMode(keyframeMode)` | `Bool` | Returns True when 'keyframeMode'(enum) is successfully set. Refer to section 'Keyframe Mode information' below for details. |
| `GetFairlightPresets` | `--object resolve --method GetFairlightPresets` | `GetFairlightPresets()` | `[presetNames...].` | Returns a list of Fairlight presets by name |
