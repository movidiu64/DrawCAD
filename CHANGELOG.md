# Changelog

What changed in each release. When a plain version (without `-dev`) reaches `main` and the tests pass, its
section here becomes the text of the GitHub release (`.github/workflows/release.yml`). Older versions are on
the [Releases](https://github.com/movidiu64/DrawCAD/releases) page.

## 1.5.1

Fixes found in a general review of 1.5.0. No new settings; updating is enough.

### Fixed: work that could be lost or mixed up
- **Tabs and page changes:** switching to another tab while a page was being rotated, moved or resized could give that tab the other document's annotations and pages. The editor now waits for the server's answer.
- **Failed page change:** an edit made just before it is still saved.
- **Undo of a page change** keeps the settings you changed since; only the scale follows the sheet.
- **Ordinate dimensions** left open while going to another page broke that page and the export. The unfinished command is now dropped, and documents already affected open again without the broken annotation.
- **Snap and OCR** answers that arrive late no longer land on another page or document.
- **Tabs** no longer disappear when the server cannot be reached.
- **Automatic cleanup** no longer deletes documents whose metadata file is damaged.

### Fixed: opening and exporting
- **DWG / DXF:** stacked tolerances written without a space (`+0.1^-0.2`) showed as `+0.1k0.2`.
- **DXF export** of R2000 / R2004 drawings keeps accented letters and symbols.
- **Deleting from the original** turned pages with ICC or CMYK colors black. If a page may still look different after a deletion (gradients, letter spacing), the export says which pages to check.
- **PDF pages with shifted or inherited page boxes** opened deformed. Upload such a file again to correct it.
- **Hole table** keeps the second decimal of a diameter (Ø10.25).
- **Revision** `01` is followed by `02`.

### Fixed: interface
- **AutoCAD mode:** `Space` now does what `Enter` does when selecting objects for erase, move or copy, in OFFSET / TRIM and when placing an ordinate row.
- **Keyboard:** a button or status bar checkbox clicked with the mouse no longer catches the next keys.
- **First page** is fitted to the window correctly.
- **Links from other sites** no longer open DrawCAD with an empty workspace.
- **Clearer error messages**, and English texts that were missing or wrong.
- **Export dialog** says that the editable layer still contains what you deleted from the original. For a final deletion, export without it.

## 1.5.0

See [DrawCAD 1.5.0](https://github.com/movidiu64/DrawCAD/releases/tag/v1.5.0).
