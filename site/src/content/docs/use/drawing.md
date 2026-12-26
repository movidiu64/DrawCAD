---
title: Draw and edit
description: Lines, circles, hatches, line types, offset, trim and extend, and moving or copying what you added.
---

## Shapes

| Tool | Key | Command |
|---|---|---|
| Line | <kbd>I</kbd> | `L` |
| Polyline | <kbd>P</kbd> | `PL` |
| Rectangle | <kbd>J</kbd> | `REC` |
| Circle | <kbd>Y</kbd> | `C` |
| Arc | <kbd>Z</kbd> | `A` |
| Center mark | | `CM` |
| Hatch | | `H` |
| Break line | | `BRL` |

The line types and widths are those of ISO 128: continuous, dashed, chain, double-dashed chain and dotted. Choose them above the drawing or in the panel.

Sizes are real millimetres, at the scale of the drawing. They can be [typed](../points/#typed-lengths-and-angles) as you draw, or corrected later in the panel.

## Offset, trim, extend

- `O` **Offset**: type the distance, click a shape, then the side.
- `TR` **Trim**: click the piece to remove. The edges are the lines of the PDF itself and the shapes you drew.
- `EX` **Extend**: click near the end that has to reach the next edge.

With <kbd>Shift</kbd>, a click trims while you extend, and the other way round. Only the shapes you drew are changed. For the lines of the original, see [Change the original](../original/).

## Move, copy, erase

| | |
|---|---|
| `M` | Move from a base point to a second one, or by `@dx,dy` |
| `CO` | Copy the same way, as many times as you click |
| `E` or <kbd>Delete</kbd> | Erase |
| <kbd>Ctrl</kbd> + <kbd>C</kbd>, <kbd>Ctrl</kbd> + <kbd>V</kbd> | Copy, and paste at the cursor |
| <kbd>Ctrl</kbd> + <kbd>D</kbd> | Duplicate beside |
| Arrows | Move by 0.5 mm, with <kbd>Shift</kbd> by 5 mm |

## Handles

Drag a square handle to stretch. If you click it instead, it stays active, and <kbd>Space</kbd> goes from stretch to move, rotate, scale and mirror, as in AutoCAD. Type the angle or the factor, or show it with the mouse.

The square with a diagonal at the corner of an annotation changes its size: text, arrows and distances together.
