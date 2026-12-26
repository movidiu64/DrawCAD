---
title: Updates
description: How to update the Windows app and the container, and where your drawings are kept.
---

The version you run is at the bottom of **Settings**. What each version brings is on the [releases page](https://github.com/movidiu64/DrawCAD/releases).

## Windows

Download the new installer and run it over the old version. Your drawings and settings stay.

## Docker

```sh
docker compose pull
docker compose up -d
```

The `latest` image follows the main branch. To stay on a release until you choose otherwise, write its number instead: `ghcr.io/movidiu64/drawcad:1.5` gets the fixes of 1.5, and `:1.5.0` never changes.

On Unraid, press **apply update** on the Docker tab when it shows one.

## What is kept, and where

| | Where |
|---|---|
| Drawings and their annotations, on a server | in the data folder, 30 days after the last use ([you can change that](../../reference/server/#how-long-drawings-are-kept)) |
| Drawings and their annotations, on Windows | in `%LOCALAPPDATA%\DrawCAD`, until you delete them |
| Title blocks, own symbols, own stamps, keys | in the browser you made them in |

Title blocks and symbols have **Export** and **Import** in their libraries, to take them to another browser or computer.

:::tip
The exported PDF is also your backup. With the editable layer, which is on by default, it holds the original and all your annotations, and DrawCAD opens it ready to edit.
:::
