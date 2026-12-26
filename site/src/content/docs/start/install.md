---
title: Install
description: The Windows app, Docker Compose, Unraid and a stack built from source.
---

There are two ways to use DrawCAD. They have the same tools:

- **the Windows app**, for one computer. It works offline;
- **the server**, a Docker container that you open from any browser on your network.

## Windows

1. Download `DrawCAD-<version>-setup.exe` from the [releases page](https://github.com/movidiu64/DrawCAD/releases/latest) and start it. It needs no administrator rights.
2. If you want, let it add a desktop icon and **Open with → DrawCAD** for PDFs and images.

Text recognition is included. To install nothing at all, take the portable `.zip` from the same page, unzip it and start `DrawCAD.exe`.

:::note
The installer is not signed with a paid certificate, so Windows may say that it protected your PC. Choose **More info → Run anyway**, if you downloaded it from the page above.
:::

Your drawings stay in `%LOCALAPPDATA%\DrawCAD` until you delete them from **Recent**.

## Docker Compose

Save this as `compose.yaml`:

```yaml
services:
  drawcad:
    image: ghcr.io/movidiu64/drawcad:latest
    container_name: drawcad
    restart: unless-stopped
    ports:
      - "8478:8080"
    volumes:
      - ./data:/data
    environment:
      PUID: 1000
      PGID: 1000
```

Then start it and open `http://<server-ip>:8478`:

```sh
docker compose up -d
```

The [`compose.yaml` of the project](https://github.com/movidiu64/DrawCAD/blob/main/compose.yaml) also has a read-only file system, fewer privileges and a health check. It works in Portainer and Dockhand too: create a stack and paste it. There, set `DRAWCAD_DATA_DIR` to a full path on the server.

:::caution
DrawCAD has no user accounts. Keep it on your local network, or put it behind a reverse proxy with HTTPS and a login. At the very least, [set a password](../../reference/server/#who-can-open-it).
:::

## Unraid

1. On the **Docker** tab, under **Template repositories**, add `https://github.com/movidiu64/DrawCAD` and press **Save**.
2. Choose **Add Container → Template → DrawCAD**.
3. Check the port and the data folder, then **Apply**.

The template keeps the drawings in `/mnt/user/appdata/drawcad` and adds a WebUI button.

## From source

`compose.build.yaml` builds the image on your server instead of downloading it:

```sh
git clone https://github.com/movidiu64/DrawCAD.git
cd DrawCAD
docker compose -f compose.build.yaml up -d --build
```

Next: [your first drawing](../first-drawing/).
