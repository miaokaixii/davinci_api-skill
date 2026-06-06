# MediaPoolItem API

CLI object key: `media_pool_item`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetName` | `--object media_pool_item --method GetName` | `GetName()` | `string` | Returns the clip name. |
| `SetName` | `--object media_pool_item --method SetName` | `SetName(name)` | `bool` | Sets the clip's name to name(string). Returns True if successful |
| `SetMetadata` | `--object media_pool_item --method SetMetadata` | `SetMetadata(metadataType, metadataValue)` | `Bool` | Sets the given metadata to metadataValue (string). Returns True if successful. |
| `SetMetadata` | `--object media_pool_item --method SetMetadata` | `SetMetadata({metadata})` | `Bool` | Sets the item metadata with specified 'metadata' dict. Returns True if successful. |
| `SetThirdPartyMetadata` | `--object media_pool_item --method SetThirdPartyMetadata` | `SetThirdPartyMetadata(metadataType, metadataValue)` | `Bool` | Sets/Add the given third party metadata to metadataValue (string). Returns True if successful. |
| `SetThirdPartyMetadata` | `--object media_pool_item --method SetThirdPartyMetadata` | `SetThirdPartyMetadata({metadata})` | `Bool` | Sets/Add the item third party metadata with specified 'metadata' dict. Returns True if successful. |
| `GetMediaId` | `--object media_pool_item --method GetMediaId` | `GetMediaId()` | `string` | Returns the unique ID for the MediaPoolItem. |
| `AddMarker` | `--object media_pool_item --method AddMarker` | `AddMarker(frameId, color, name, note, duration,` | `Bool` | Creates a new marker at given frameId position and with given marker information. 'customData' is optional and helps to attach user specific data to the marker. |
| `GetMarkers` | `--object media_pool_item --method GetMarkers` | `GetMarkers()` | `{markers...}` | Returns a dict (frameId -> {information}) of all markers and dicts with their information. Example of output format: {96.0: {'color': 'Green', 'duration': 1.0, 'note': '', 'name': 'Marker 1', 'customData': ''}, ...} In the above example - there is one 'Green' marker at offset 96 (position of the marker) |
| `GetMarkerByCustomData` | `--object media_pool_item --method GetMarkerByCustomData` | `GetMarkerByCustomData(customData)` | `{markers...}` | Returns marker {information} for the first matching marker with specified customData. |
| `UpdateMarkerCustomData` | `--object media_pool_item --method UpdateMarkerCustomData` | `UpdateMarkerCustomData(frameId, customData)` | `Bool` | Updates customData (string) for the marker at given frameId position. CustomData is not exposed via UI and is useful for scripting developer to attach any user specific data to markers. |
| `GetMarkerCustomData` | `--object media_pool_item --method GetMarkerCustomData` | `GetMarkerCustomData(frameId)` | `string` | Returns customData string for the marker at given frameId position. |
| `DeleteMarkersByColor` | `--object media_pool_item --method DeleteMarkersByColor` | `DeleteMarkersByColor(color)` | `Bool` | Delete all markers of the specified color from the media pool item. "All" as argument deletes all color markers. |
| `DeleteMarkerAtFrame` | `--object media_pool_item --method DeleteMarkerAtFrame` | `DeleteMarkerAtFrame(frameNum)` | `Bool` | Delete marker at frame number from the media pool item. |
| `DeleteMarkerByCustomData` | `--object media_pool_item --method DeleteMarkerByCustomData` | `DeleteMarkerByCustomData(customData)` | `Bool` | Delete first matching marker with specified customData. |
| `AddFlag` | `--object media_pool_item --method AddFlag` | `AddFlag(color)` | `Bool` | Adds a flag with given color (string). |
| `GetFlagList` | `--object media_pool_item --method GetFlagList` | `GetFlagList()` | `[colors...]` | Returns a list of flag colors assigned to the item. |
| `ClearFlags` | `--object media_pool_item --method ClearFlags` | `ClearFlags(color)` | `Bool` | Clears the flag of the given color if one exists. An "All" argument is supported and clears all flags. |
| `GetClipColor` | `--object media_pool_item --method GetClipColor` | `GetClipColor()` | `string` | Returns the item color as a string. |
| `SetClipColor` | `--object media_pool_item --method SetClipColor` | `SetClipColor(colorName)` | `Bool` | Sets the item color based on the colorName (string). |
| `ClearClipColor` | `--object media_pool_item --method ClearClipColor` | `ClearClipColor()` | `Bool` | Clears the item color. |
| `SetClipProperty` | `--object media_pool_item --method SetClipProperty` | `SetClipProperty(propertyName, propertyValue)` | `Bool` | Sets the given property to propertyValue (string). Check the section below for more information. |
| `LinkProxyMedia` | `--object media_pool_item --method LinkProxyMedia` | `LinkProxyMedia(proxyMediaFilePath)` | `Bool` | Links proxy media located at path specified by arg 'proxyMediaFilePath' with the current clip. 'proxyMediaFilePath' should be absolute clip path. |
| `LinkFullResolutionMedia` | `--object media_pool_item --method LinkFullResolutionMedia` | `LinkFullResolutionMedia(fullResMediaPath)` | `Bool` | Links proxy media to full resolution media files specified via its path. |
| `UnlinkProxyMedia` | `--object media_pool_item --method UnlinkProxyMedia` | `UnlinkProxyMedia()` | `Bool` | Unlinks any proxy media associated with clip. |
| `ReplaceClip` | `--object media_pool_item --method ReplaceClip` | `ReplaceClip(filePath)` | `Bool` | Replaces the underlying asset and metadata of MediaPoolItem with the specified absolute clip path. |
| `ReplaceClipPreserveSubClip` | `--object media_pool_item --method ReplaceClipPreserveSubClip` | `ReplaceClipPreserveSubClip(filePath)` | `Bool` | Replaces the underlying asset and metadata of a video or audio clip with the specified absolute clip path, preserving original sub clip extents. |
| `GetUniqueId` | `--object media_pool_item --method GetUniqueId` | `GetUniqueId()` | `string` | Returns a unique ID for the media pool item |
| `TranscribeAudio` | `--object media_pool_item --method TranscribeAudio` | `TranscribeAudio()` | `Bool` | Transcribes audio of the MediaPoolItem. Returns True if successful; False otherwise |
| `ClearTranscription` | `--object media_pool_item --method ClearTranscription` | `ClearTranscription()` | `Bool` | Clears audio transcription of the MediaPoolItem. Returns True if successful; False otherwise. |
| `GetAudioMapping` | `--object media_pool_item --method GetAudioMapping` | `GetAudioMapping()` | `json formatted string` | Returns a string with MediaPoolItem's audio mapping information. Check 'Audio Mapping' section below for more information. |
| `GetMarkInOut` | `--object media_pool_item --method GetMarkInOut` | `GetMarkInOut()` | `{mark}` | Returns dict of in/out marks set (keys omitted if not set), example: {'video': {'in': 0, 'out': 134}, 'audio': {'in': 0, 'out': 134}} |
| `SetMarkInOut` | `--object media_pool_item --method SetMarkInOut` | `SetMarkInOut(in, out, type="all")` | `Bool` | Sets mark in/out of type "video", "audio" or "all" (default). |
| `ClearMarkInOut` | `--object media_pool_item --method ClearMarkInOut` | `ClearMarkInOut(type="all")` | `Bool` | Clears mark in/out of type "video", "audio" or "all" (default). |
| `MonitorGrowingFile` | `--object media_pool_item --method MonitorGrowingFile` | `MonitorGrowingFile()` | `Bool` | Monitor a file as long as it keeps growing (stops if the file does not grow for some time). |
