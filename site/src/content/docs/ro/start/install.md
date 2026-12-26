---
title: Instalare
description: Aplicația de Windows, Docker Compose, Unraid și construirea din sursă.
---

DrawCAD se poate folosi în două feluri, cu aceleași unelte:

- **aplicația de Windows**, pentru un singur calculator. Merge fără internet;
- **serverul**, un container Docker pe care îl deschizi din orice browser din rețeaua ta.

## Windows

1. Descarcă `DrawCAD-<versiune>-setup.exe` de pe [pagina cu versiuni](https://github.com/movidiu64/DrawCAD/releases/latest) și pornește-l. Nu cere drepturi de administrator.
2. Dacă vrei, lasă-l să pună o pictogramă pe desktop și **Deschidere cu → DrawCAD** pentru PDF-uri și imagini.

Recunoașterea textului este inclusă. Ca să nu instalezi nimic, ia arhiva `.zip` portabilă de pe aceeași pagină, dezarhiveaz-o și pornește `DrawCAD.exe`.

:::note
Programul de instalare nu este semnat cu un certificat plătit, așa că Windows poate spune că ți-a protejat PC-ul. Alege **Mai multe informații → Executare oricum**, dacă l-ai descărcat de pe pagina de mai sus.
:::

Desenele rămân în `%LOCALAPPDATA%\DrawCAD` până le ștergi din **Recente**.

## Docker Compose

Salvează textul acesta ca `compose.yaml`:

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

Apoi pornește-l și deschide `http://<ip-server>:8478`:

```sh
docker compose up -d
```

[`compose.yaml` din proiect](https://github.com/movidiu64/DrawCAD/blob/main/compose.yaml) are în plus un sistem de fișiere doar pentru citire, mai puține drepturi și o verificare a stării. Merge și în Portainer sau Dockhand: faci un stack și îl lipești acolo. În cazul acesta, scrie în `DRAWCAD_DATA_DIR` o cale completă de pe server.

:::caution
DrawCAD nu are conturi de utilizator. Ține-l în rețeaua locală sau pune-l în spatele unui reverse proxy cu HTTPS și autentificare. Cel puțin [setează o parolă](../../reference/server/#cine-îl-poate-deschide).
:::

## Unraid

1. În fila **Docker**, la **Template repositories**, adaugă `https://github.com/movidiu64/DrawCAD` și apasă **Save**.
2. Alege **Add Container → Template → DrawCAD**.
3. Verifică portul și folderul de date, apoi **Apply**.

Șablonul ține desenele în `/mnt/user/appdata/drawcad` și adaugă un buton WebUI.

## Din sursă

`compose.build.yaml` construiește imaginea pe serverul tău, în loc să o descarce:

```sh
git clone https://github.com/movidiu64/DrawCAD.git
cd DrawCAD
docker compose -f compose.build.yaml up -d --build
```

Mai departe: [primul desen](../first-drawing/).
