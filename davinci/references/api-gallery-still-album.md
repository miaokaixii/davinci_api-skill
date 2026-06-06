# GalleryStillAlbum API

CLI object key: `gallery_still_album`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetStills` | `--object gallery_still_album --method GetStills` | `GetStills()` | `[galleryStill]` | Returns the list of GalleryStill objects in the album. |
| `GetLabel` | `--object gallery_still_album --method GetLabel` | `GetLabel(galleryStill)` | `string` | Returns the label of the galleryStill. |
| `SetLabel` | `--object gallery_still_album --method SetLabel` | `SetLabel(galleryStill, label)` | `Bool` | Sets the new 'label' to GalleryStill object 'galleryStill'. |
| `ImportStills` | `--object gallery_still_album --method ImportStills` | `ImportStills([filePaths])` | `Bool` | Imports GalleryStill from each filePath in [filePaths] list. True if at least one still is imported successfully. False otherwise. |
| `ExportStills` | `--object gallery_still_album --method ExportStills` | `ExportStills([galleryStill], folderPath, filePrefix, format)` | `Bool` | Exports list of GalleryStill objects '[galleryStill]' to directory 'folderPath', with filename prefix 'filePrefix', using file format 'format' (supported formats: dpx, cin, tif, jpg, png, ppm, bmp, xpm, drx). |
| `DeleteStills` | `--object gallery_still_album --method DeleteStills` | `DeleteStills([galleryStill])` | `Bool` | Deletes specified list of GalleryStill objects '[galleryStill]'. |
