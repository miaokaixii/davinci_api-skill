# Project API

CLI object key: `project`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetMediaPool` | `--object project --method GetMediaPool` | `GetMediaPool()` | `MediaPool` | Returns the Media Pool object. |
| `GetTimelineCount` | `--object project --method GetTimelineCount` | `GetTimelineCount()` | `int` | Returns the number of timelines currently present in the project. |
| `GetTimelineByIndex` | `--object project --method GetTimelineByIndex` | `GetTimelineByIndex(idx)` | `Timeline` | Returns timeline at the given index, 1 <= idx <= project.GetTimelineCount() |
| `GetCurrentTimeline` | `--object project --method GetCurrentTimeline` | `GetCurrentTimeline()` | `Timeline` | Returns the currently loaded timeline. |
| `SetCurrentTimeline` | `--object project --method SetCurrentTimeline` | `SetCurrentTimeline(timeline)` | `Bool` | Sets given timeline as current timeline for the project. Returns True if successful. |
| `GetGallery` | `--object project --method GetGallery` | `GetGallery()` | `Gallery` | Returns the Gallery object. |
| `GetName` | `--object project --method GetName` | `GetName()` | `string` | Returns project name. |
| `SetName` | `--object project --method SetName` | `SetName(projectName)` | `Bool` | Sets project name if given projectName (string) is unique. |
| `GetPresetList` | `--object project --method GetPresetList` | `GetPresetList()` | `[presets...]` | Returns a list of presets and their information. |
| `SetPreset` | `--object project --method SetPreset` | `SetPreset(presetName)` | `Bool` | Sets preset by given presetName (string) into project. |
| `AddRenderJob` | `--object project --method AddRenderJob` | `AddRenderJob()` | `string` | Adds a render job based on current render settings to the render queue. Returns a unique job id (string) for the new render job. |
| `DeleteRenderJob` | `--object project --method DeleteRenderJob` | `DeleteRenderJob(jobId)` | `Bool` | Deletes render job for input job id (string). |
| `DeleteAllRenderJobs` | `--object project --method DeleteAllRenderJobs` | `DeleteAllRenderJobs()` | `Bool` | Deletes all render jobs in the queue. |
| `GetRenderJobList` | `--object project --method GetRenderJobList` | `GetRenderJobList()` | `[render jobs...]` | Returns a list of render jobs and their information. |
| `GetRenderPresetList` | `--object project --method GetRenderPresetList` | `GetRenderPresetList()` | `[presets...]` | Returns a list of render presets and their information. |
| `StartRendering` | `--object project --method StartRendering` | `StartRendering(jobId1, jobId2, ...)` | `Bool` | Starts rendering jobs indicated by the input job ids. |
| `StartRendering` | `--object project --method StartRendering` | `StartRendering([jobIds...], isInteractiveMode=False)` | `Bool` | Starts rendering jobs indicated by the input job ids. The optional "isInteractiveMode", when set, enables error feedback in the UI during rendering. |
| `StartRendering` | `--object project --method StartRendering` | `StartRendering(isInteractiveMode=False)` | `Bool` | Starts rendering all queued render jobs. The optional "isInteractiveMode", when set, enables error feedback in the UI during rendering. |
| `StopRendering` | `--object project --method StopRendering` | `StopRendering()` | `None` | Stops any current render processes. |
| `IsRenderingInProgress` | `--object project --method IsRenderingInProgress` | `IsRenderingInProgress()` | `Bool` | Returns True if rendering is in progress. |
| `LoadRenderPreset` | `--object project --method LoadRenderPreset` | `LoadRenderPreset(presetName)` | `Bool` | Sets a preset as current preset for rendering if presetName (string) exists. |
| `SaveAsNewRenderPreset` | `--object project --method SaveAsNewRenderPreset` | `SaveAsNewRenderPreset(presetName)` | `Bool` | Creates new render preset by given name if presetName(string) is unique. |
| `DeleteRenderPreset` | `--object project --method DeleteRenderPreset` | `DeleteRenderPreset(presetName)` | `Bool` | Delete render preset by provided name. |
| `SetRenderSettings` | `--object project --method SetRenderSettings` | `SetRenderSettings({settings})` | `Bool` | Sets given settings for rendering. Settings is a dict, with support for the keys: Refer to "Looking up render settings" section for information for supported settings |
| `GetRenderJobStatus` | `--object project --method GetRenderJobStatus` | `GetRenderJobStatus(jobId)` | `{status info}` | Returns a dict with job status and completion percentage of the job by given jobId (string). |
| `GetQuickExportRenderPresets` | `--object project --method GetQuickExportRenderPresets` | `GetQuickExportRenderPresets()` | `[preset_name..]` | Returns a list of Quick Export render presets by name |
| `RenderWithQuickExport` | `--object project --method RenderWithQuickExport` | `RenderWithQuickExport(preset_name, {param_dict})` | `{status info}` | Starts a quick export render for the current active timeline. preset_name from GetQuickExportRenderPresets list. param_dict supports render settings keys "TargetDir", "CustomName", "VideoQuality", and "EnableUpload". "EnableUpload" key enables direct upload for supported web presets. Returns a dict with job status and time taken to render, or an error string if render has failed or not attempted Refer to "Looking up Render Settings" section for information on the above supported settings |
| `GetSetting` | `--object project --method GetSetting` | `GetSetting(settingName)` | `string` | Returns value of project setting (indicated by settingName, string). Check the section below for more information. |
| `SetSetting` | `--object project --method SetSetting` | `SetSetting(settingName, settingValue)` | `Bool` | Sets the project setting (indicated by settingName, string) to the value (settingValue, string). Check the section below for more information. |
| `GetRenderFormats` | `--object project --method GetRenderFormats` | `GetRenderFormats()` | `{render formats..}` | Returns a dict (format -> file extension) of available render formats. |
| `GetRenderCodecs` | `--object project --method GetRenderCodecs` | `GetRenderCodecs(renderFormat)` | `{render codecs...}` | Returns a dict (codec description -> codec name) of available codecs for given render format (string). |
| `GetCurrentRenderFormatAndCodec` | `--object project --method GetCurrentRenderFormatAndCodec` | `GetCurrentRenderFormatAndCodec()` | `{format, codec}` | Returns a dict with currently selected format 'format' and render codec 'codec'. |
| `SetCurrentRenderFormatAndCodec` | `--object project --method SetCurrentRenderFormatAndCodec` | `SetCurrentRenderFormatAndCodec(format, codec)` | `Bool` | Sets given render format (string) and render codec (string) as options for rendering. |
| `GetCurrentRenderMode` | `--object project --method GetCurrentRenderMode` | `GetCurrentRenderMode()` | `int` | Returns the render mode: 0 - Individual clips, 1 - Single clip. |
| `SetCurrentRenderMode` | `--object project --method SetCurrentRenderMode` | `SetCurrentRenderMode(renderMode)` | `Bool` | Sets the render mode. Specify renderMode = 0 for Individual clips, 1 for Single clip. |
| `GetRenderResolutions` | `--object project --method GetRenderResolutions` | `GetRenderResolutions(format, codec)` | `[{Resolution}]` | Returns list of resolutions applicable for the given render format (string) and render codec (string). Returns full list of resolutions if no argument is provided. Each element in the list is a dictionary with 2 keys "Width" and "Height". |
| `RefreshLUTList` | `--object project --method RefreshLUTList` | `RefreshLUTList()` | `Bool` | Refreshes LUT List |
| `GetUniqueId` | `--object project --method GetUniqueId` | `GetUniqueId()` | `string` | Returns a unique ID for the project item |
| `InsertAudioToCurrentTrackAtPlayhead` | `--object project --method InsertAudioToCurrentTrackAtPlayhead` | `InsertAudioToCurrentTrackAtPlayhead(mediaPath,` | `Bool` | Inserts the media specified by mediaPath (string) with startOffsetInSamples (int) and durationInSamples (int) at the playhead on a selected track on the Fairlight page. Returns True if successful, otherwise False. |
| `LoadBurnInPreset` | `--object project --method LoadBurnInPreset` | `LoadBurnInPreset(presetName)` | `Bool` | Loads user defined data burn in preset for project when supplied presetName (string). Returns true if successful. |
| `ExportCurrentFrameAsStill` | `--object project --method ExportCurrentFrameAsStill` | `ExportCurrentFrameAsStill(filePath)` | `Bool` | Exports current frame as still to supplied filePath. filePath must end in valid export file format. Returns True if successful, False otherwise. |
| `GetColorGroupsList` | `--object project --method GetColorGroupsList` | `GetColorGroupsList()` | `[ColorGroups...]` | Returns a list of all group objects in the timeline. |
| `AddColorGroup` | `--object project --method AddColorGroup` | `AddColorGroup(groupName)` | `ColorGroup` | Creates a new ColorGroup. groupName must be a unique string. |
| `DeleteColorGroup` | `--object project --method DeleteColorGroup` | `DeleteColorGroup(colorGroup)` | `Bool` | Deletes the given color group and sets clips to ungrouped. |
| `ApplyFairlightPresetToCurrentTimeline` | `--object project --method ApplyFairlightPresetToCurrentTimeline` | `ApplyFairlightPresetToCurrentTimeline(name)` | `Bool` | Apply Fairlight Preset of given name to the current timeline, returns True if successful, False otherwise. |
