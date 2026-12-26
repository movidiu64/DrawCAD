---
title: Actualizări
description: Cum actualizezi aplicația de Windows și containerul și unde stau desenele.
---

Versiunea pe care o ai e scrisă jos, în **Setări**. Ce aduce fiecare versiune găsești pe [pagina cu versiuni](https://github.com/movidiu64/DrawCAD/releases).

## Windows

Descarcă noul program de instalare și pornește-l peste versiunea veche. Desenele și setările rămân.

## Docker

```sh
docker compose pull
docker compose up -d
```

Imaginea `latest` urmează ramura principală. Ca să rămâi pe o versiune până hotărăști tu, scrie numărul ei: `ghcr.io/movidiu64/drawcad:1.5` primește corecturile lui 1.5, iar `:1.5.0` nu se schimbă niciodată.

Pe Unraid, apasă **apply update** în fila Docker când apare.

## Ce se păstrează și unde

| | Unde |
|---|---|
| Desenele și adnotările lor, pe server | în folderul de date, 30 de zile de la ultima folosire ([se poate schimba](../../reference/server/#cât-se-păstrează-desenele)) |
| Desenele și adnotările lor, pe Windows | în `%LOCALAPPDATA%\DrawCAD`, până le ștergi |
| Indicatoarele, simbolurile și ștampilele proprii, tastele | în browserul în care le-ai făcut |

Indicatoarele și simbolurile au **Export** și **Import** în bibliotecile lor, ca să le duci în alt browser sau pe alt calculator.

:::tip
PDF-ul exportat e și copia ta de siguranță. Cu stratul editabil, care e pornit implicit, conține originalul și toate adnotările, iar DrawCAD îl deschide gata de editat.
:::
