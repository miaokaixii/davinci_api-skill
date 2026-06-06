# Gallery API

CLI object key: `gallery`

Load this file only when working with this Resolve object.

| Method | CLI call | Signature | Returns | Meaning |
| --- | --- | --- | --- | --- |
| `GetAlbumName` | `--object gallery --method GetAlbumName` | `GetAlbumName(galleryStillAlbum)` | `string` | Returns the name of the GalleryStillAlbum object 'galleryStillAlbum'. |
| `SetAlbumName` | `--object gallery --method SetAlbumName` | `SetAlbumName(galleryStillAlbum, albumName)` | `Bool` | Sets the name of the GalleryStillAlbum object 'galleryStillAlbum' to 'albumName'. |
| `GetCurrentStillAlbum` | `--object gallery --method GetCurrentStillAlbum` | `GetCurrentStillAlbum()` | `galleryStillAlbum` | Returns current album as a GalleryStillAlbum object. |
| `SetCurrentStillAlbum` | `--object gallery --method SetCurrentStillAlbum` | `SetCurrentStillAlbum(galleryStillAlbum)` | `Bool` | Sets current album to GalleryStillAlbum object 'galleryStillAlbum'. |
| `GetGalleryStillAlbums` | `--object gallery --method GetGalleryStillAlbums` | `GetGalleryStillAlbums()` | `[galleryStillAlbum]` | Returns the gallery Still albums as a list of GalleryStillAlbum objects. |
| `GetGalleryPowerGradeAlbums` | `--object gallery --method GetGalleryPowerGradeAlbums` | `GetGalleryPowerGradeAlbums()` | `[galleryStillAlbum]` | Returns the gallery PowerGrade albums as a list of GalleryStillAlbum objects. |
| `CreateGalleryStillAlbum` | `--object gallery --method CreateGalleryStillAlbum` | `CreateGalleryStillAlbum()` | `galleryStillAlbum` | Returns a newly created Still album (GalleryStillAlbum object), or None if not successful. |
| `CreateGalleryPowerGradeAlbum` | `--object gallery --method CreateGalleryPowerGradeAlbum` | `CreateGalleryPowerGradeAlbum()` | `galleryStillAlbum` | Returns a newly created PowerGrade album (GalleryStillAlbum object), or None if not successful. |
