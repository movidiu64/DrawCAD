---
title: DXF and DWG
description: Open DXF and DWG drawings, choose units, layers and fonts, annotate them and save them back as DXF.
---

Open a `.dxf` or a `.dwg` just like a PDF. You can print it to PDF, add dimensions, or turn a DWG into DXF.

## The pages

- Each **layout** with something on it becomes a page, at the scale of its first viewport.
- A drawing that has only **model space** is fitted on an ISO sheet, at a standard scale. If it was drawn with its own frame, that frame becomes the page.

The message at opening says what pages were made and at what scale. Each page keeps its own.

## If the size is wrong

The file says in which units it was drawn, and sometimes it is mistaken. A 500 mm part that measures 12.7 m was drawn in millimetres in a file marked as inches. In **Layers → DXF drawing → Units** choose **mm**.

## Layers and colors

The same place lists the layers of the drawing. The eye hides a layer from the page, the snaps and the export. The drawing is shown in black, as on paper; **The drawing's colors** brings its own back.

## Fonts

A font that is missing on the computer is replaced by a technical one, and the message at opening names it. For the exact look, add the font files from your own AutoCAD or Inventor in **Settings → DXF / DWG fonts** and open the drawing again. This works in the Windows app and on a server in `personal` mode. On a shared server, whoever runs it puts them in the `fonts` folder of the data folder.

## Save it back

[Export](../export/) as DXF and keep **The original DXF drawing**. Every entity, layer and block stays as it was, and what you added comes on separate layers whose names start with `DRAWCAD`. A DWG is also saved as DXF; DrawCAD does not write DWG.

## What does not open

3D solids and OLE objects are left out, and the message at opening says so. A DWG that is very new or damaged may open with errors. If you can, ask for a DXF or an older DWG version.

DWG files are read by [LibreDWG](https://www.gnu.org/software/libredwg/), which comes with DrawCAD.
