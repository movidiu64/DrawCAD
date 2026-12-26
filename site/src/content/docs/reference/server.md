---
title: Server settings
description: Who sees which drawings, passwords, how long drawings are kept, limits, and where they are set.
---

These are for the Docker container. The Windows app needs none of them. Write them under `environment:` in `compose.yaml`, or in the template on Unraid, and start the container again.

The most used ones are below. [All of them](https://github.com/movidiu64/DrawCAD/blob/main/docs/guide.md#environment-variables) are in the full documentation.

## Who sees which drawings

`DRAWCAD_MODE` is one of:

| Mode | Who sees a drawing | Good for |
|---|---|---|
| `private` (default) | Only the browser that opened it | Colleagues sharing a server |
| `personal` | Anyone who opens the app | One person, several computers |
| `session` | Only that browser, until it is closed | Shared computers |

In `private` mode, to go on from another computer, copy the code from **Settings → Workspace** and paste it there. Whoever has the code sees your drawings.

## Who can open it

| Variable | |
|---|---|
| `DRAWCAD_PASSWORD` | A password for the whole app, with the user `drawcad`. Empty means none |
| `DRAWCAD_ALLOWED_HOSTS` | The names and addresses you open it by, such as `192.168.1.10,unraid.local`. Others are refused |
| `DRAWCAD_ALLOWED_ORIGINS` | The address of your reverse proxy, if it uses another domain |

In `personal` mode without a password, set `DRAWCAD_ALLOWED_HOSTS`. Otherwise a web page from outside could reach your drawings through a browser on your network.

## How long drawings are kept

`DRAWCAD_RETENTION_DAYS` is 30: a drawing that nobody opened for 30 days is deleted. Opening it starts the count again. `0` keeps everything.

The PDFs you exported are on your computer and are not affected.

## Limits and folders

| Variable | Default | |
|---|---|---|
| `DRAWCAD_MAX_UPLOAD_MB` | `200` | The largest file, in MB |
| `DRAWCAD_MAX_PAGES` | `300` | Pages in a document |
| `DRAWCAD_OCR_LANG` | `ron+eng` | Languages for text recognition. The image has Romanian and English |
| `DRAWCAD_CACHE_MB` | `256` | Memory for pages already drawn |
| `PUID`, `PGID` | `99`, `100` | The user that owns the data folder |

## What happens to a file you open

Files are treated as untrusted. Each one is read in a separate process with limited time and memory, and scripts, automatic actions and attachments are removed from PDFs. The drawing does not change, and a message lists what was removed.
