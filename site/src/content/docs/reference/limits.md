---
title: Limits
description: What DrawCAD does not do, or does only in part.
---

## Not there

- **User accounts**, or two people editing the same drawing at once.
- **Saving as DWG.** A DWG is exported as DXF.
- **Fits above 500 mm.** The ISO 286 tables go up to 500 mm, with grades IT1 to IT18, without the letters t, v and y.
- **Welding symbols** after ISO 2553.

## Only in part

- **Deleting from the original.** Objects inside a block of the PDF, often the title block, can only be covered. Filled areas and images cannot be cut, only removed whole or covered.
- **Text drawn as lines.** AutoCAD exports SHX fonts that way. Such text can be deleted as lines and read by text recognition, but it is not text in the PDF.
- **Rotation.** Texts, dimensions and shapes turn by any angle. Tables, tolerance frames, symbols and rectangles only by 90°.
- **Text recognition.** Good on title blocks, notes and clear dimensions. Weaker on small text or text that touches lines. It does not know the GD&T signs.
- **Scan to DXF.** Experimental. Below 200 DPI, or with faded lines, the result needs cleaning in CAD.
- **DXF and DWG.** 3D solids and OLE objects are left out. Exporting the original with annotations needs DXF 2000 or newer.

## Check what you send

DrawCAD measures what is drawn, and a drawing is not always to scale. Compare the values that matter with the ones the customer gave, and look at the exported PDF before you pass it on.

Found something wrong? [Report it](https://github.com/movidiu64/DrawCAD/issues), with the version from the bottom of **Settings**. Issues are public, so do not attach a customer's drawing.
