# Graph API

CLI object key: `graph`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetNumNodes` | `--object graph --method GetNumNodes` | `GetNumNodes()` | `int` | Returns the number of nodes in the graph |
| `SetLUT` | `--object graph --method SetLUT` | `SetLUT(nodeIndex, lutPath)` | `Bool` | Sets LUT on the node mapping the node index provided, 1 <= nodeIndex <= self.GetNumNodes(). The lutPath can be an absolute path, or a relative path (based off custom LUT paths or the master LUT path). The operation is successful for valid lut paths that Resolve has already discovered (see Project.RefreshLUTList). |
| `GetLUT` | `--object graph --method GetLUT` | `GetLUT(nodeIndex)` | `String` | Gets relative LUT path based on the node index provided, 1 <= nodeIndex <= total number of nodes. |
| `SetNodeCacheMode` | `--object graph --method SetNodeCacheMode` | `SetNodeCacheMode(nodeIndex, cache_value)` | `Bool` | Sets the cache mode type on the node mapping the node index provided. Refer to "Cache Mode" section below to find the possible values of cache_value. |
| `GetNodeCacheMode` | `--object graph --method GetNodeCacheMode` | `GetNodeCacheMode(nodeIndex)` | `cache_value` | Returns the cache mode type on the node mapping the node index provided. |
| `GetNodeLabel` | `--object graph --method GetNodeLabel` | `GetNodeLabel(nodeIndex)` | `string` | Returns the label of the node at nodeIndex. |
| `GetToolsInNode` | `--object graph --method GetToolsInNode` | `GetToolsInNode(nodeIndex)` | `[toolsList]` | Returns toolsList (list of strings) of the tools used in the node indicated by given nodeIndex (int). |
| `SetNodeEnabled` | `--object graph --method SetNodeEnabled` | `SetNodeEnabled(nodeIndex, isEnabled)` | `Bool` | Sets the node at the given nodeIndex (int) to isEnabled (bool). 1 <= nodeIndex <= self.GetNumNodes(). |
| `ApplyGradeFromDRX` | `--object graph --method ApplyGradeFromDRX` | `ApplyGradeFromDRX(path, gradeMode)` | `Bool` | Loads a still from given file path (string) and applies grade to graph with gradeMode (int): 0 - “No keyframes”, 1 - “Source Timecode aligned”, 2 - “Start Frames aligned”. |
| `ApplyArriCdlLut` | `--object graph --method ApplyArriCdlLut` | `ApplyArriCdlLut()` | `Bool` | Applies ARRI CDL and LUT. Returns True if successful, False otherwise. |
| `ResetAllGrades` | `--object graph --method ResetAllGrades` | `ResetAllGrades()` | `Bool` | Returns True if all grades were reset successfully, False otherwise. |
