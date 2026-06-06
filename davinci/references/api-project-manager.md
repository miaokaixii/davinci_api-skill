# ProjectManager API

CLI object key: `project_manager`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `ArchiveProject` | `--object project_manager --method ArchiveProject` | `ArchiveProject(projectName, filePath, isArchiveSrcMedia=True, isArchiveRenderCache=True, isArchiveProxyMedia=False)` | `Bool` | Archives project to provided file path with the configuration as provided by the optional arguments |
| `CreateProject` | `--object project_manager --method CreateProject` | `CreateProject(projectName, mediaLocationPath)` | `Project` | Creates and returns a project if projectName (string) is unique, and None if it is not. Accepts an optional argument to set the media location path. |
| `DeleteProject` | `--object project_manager --method DeleteProject` | `DeleteProject(projectName)` | `Bool` | Delete project in the current folder if not currently loaded |
| `LoadProject` | `--object project_manager --method LoadProject` | `LoadProject(projectName)` | `Project` | Loads and returns the project with name = projectName (string) if there is a match found, and None if there is no matching Project. |
| `GetCurrentProject` | `--object project_manager --method GetCurrentProject` | `GetCurrentProject()` | `Project` | Returns the currently loaded Resolve project. |
| `SaveProject` | `--object project_manager --method SaveProject` | `SaveProject()` | `Bool` | Saves the currently loaded project with its own name. Returns True if successful. |
| `CloseProject` | `--object project_manager --method CloseProject` | `CloseProject(project)` | `Bool` | Closes the specified project without saving. |
| `CreateFolder` | `--object project_manager --method CreateFolder` | `CreateFolder(folderName)` | `Bool` | Creates a folder if folderName (string) is unique. |
| `DeleteFolder` | `--object project_manager --method DeleteFolder` | `DeleteFolder(folderName)` | `Bool` | Deletes the specified folder if it exists. Returns True in case of success. |
| `GetProjectListInCurrentFolder` | `--object project_manager --method GetProjectListInCurrentFolder` | `GetProjectListInCurrentFolder()` | `[project names...]` | Returns a list of project names in current folder. |
| `GetFolderListInCurrentFolder` | `--object project_manager --method GetFolderListInCurrentFolder` | `GetFolderListInCurrentFolder()` | `[folder names...]` | Returns a list of folder names in current folder. |
| `GotoRootFolder` | `--object project_manager --method GotoRootFolder` | `GotoRootFolder()` | `Bool` | Opens root folder in database. |
| `GotoParentFolder` | `--object project_manager --method GotoParentFolder` | `GotoParentFolder()` | `Bool` | Opens parent folder of current folder in database if current folder has parent. |
| `GetCurrentFolder` | `--object project_manager --method GetCurrentFolder` | `GetCurrentFolder()` | `string` | Returns the current folder name. |
| `OpenFolder` | `--object project_manager --method OpenFolder` | `OpenFolder(folderName)` | `Bool` | Opens folder under given name. |
| `ImportProject` | `--object project_manager --method ImportProject` | `ImportProject(filePath, projectName=None)` | `Bool` | Imports a project from the file path provided with given project name, if any. Returns True if successful. |
| `ExportProject` | `--object project_manager --method ExportProject` | `ExportProject(projectName, filePath, withStillsAndLUTs=True)` | `Bool` | Exports project to provided file path, including stills and LUTs if withStillsAndLUTs is True (enabled by default). Returns True in case of success. |
| `RestoreProject` | `--object project_manager --method RestoreProject` | `RestoreProject(filePath, projectName=None)` | `Bool` | Restores a project from the file path provided with given project name, if any. Returns True if successful. |
| `GetCurrentDatabase` | `--object project_manager --method GetCurrentDatabase` | `GetCurrentDatabase()` | `{dbInfo}` | Returns a dictionary (with keys 'DbType', 'DbName' and optional 'IpAddress') corresponding to the current database connection |
| `GetDatabaseList` | `--object project_manager --method GetDatabaseList` | `GetDatabaseList()` | `[{dbInfo}]` | Returns a list of dictionary items (with keys 'DbType', 'DbName' and optional 'IpAddress') corresponding to all the databases added to Resolve |
| `SetCurrentDatabase` | `--object project_manager --method SetCurrentDatabase` | `SetCurrentDatabase({dbInfo})` | `Bool` | Switches current database connection to the database specified by the keys below, and closes any open project. 'DbType': 'Disk' or 'PostgreSQL' (string) 'DbName': database name (string) 'IpAddress': IP address of the PostgreSQL server (string, optional key - defaults to '127.0.0.1') |
| `CreateCloudProject` | `--object project_manager --method CreateCloudProject` | `CreateCloudProject({cloudSettings})` | `Project` | Creates and returns a cloud project. '{cloudSettings}': Check 'Cloud Projects Settings' subsection below for more information. |
| `LoadCloudProject` | `--object project_manager --method LoadCloudProject` | `LoadCloudProject({cloudSettings})` | `Project` | Loads and returns a cloud project with the following cloud settings if there is a match found, and None if there is no matching cloud project. '{cloudSettings}': Check 'Cloud Projects Settings' subsection below for more information. |
| `ImportCloudProject` | `--object project_manager --method ImportCloudProject` | `ImportCloudProject(filePath, {cloudSettings})` | `Bool` | Returns True if import cloud project is successful; False otherwise 'filePath': String; filePath of file to import '{cloudSettings}': Check 'Cloud Projects Settings' subsection below for more information. |
| `RestoreCloudProject` | `--object project_manager --method RestoreCloudProject` | `RestoreCloudProject(folderPath, {cloudSettings})` | `Bool` | Returns True if restore cloud project is successful; False otherwise 'folderPath': String; path of folder to restore '{cloudSettings}': Check 'Cloud Projects Settings' subsection below for more information. |
