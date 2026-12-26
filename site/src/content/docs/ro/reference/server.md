---
title: Setările serverului
description: Cine vede ce desene, parola, cât se păstrează desenele, limitele și unde se scriu.
---

Sunt pentru containerul Docker. Aplicația de Windows nu are nevoie de ele. Le scrii la `environment:` în `compose.yaml` sau în șablonul de pe Unraid și pornești din nou containerul.

Mai jos sunt cele mai folosite. [Toate](https://github.com/movidiu64/DrawCAD/blob/main/docs/guide.md#environment-variables) sunt în documentația completă, în engleză.

## Cine vede ce desene

`DRAWCAD_MODE` este unul dintre:

| Mod | Cine vede un desen | Potrivit pentru |
|---|---|---|
| `private` (implicit) | Doar browserul care l-a deschis | Colegi pe același server |
| `personal` | Oricine deschide aplicația | O persoană, mai multe calculatoare |
| `session` | Doar browserul acela, până se închide | Calculatoare folosite de mai mulți |

În modul `private`, ca să continui de pe alt calculator, copiază codul din **Setări → Spațiu de lucru** și lipește-l acolo. Cine are codul îți vede desenele.

## Cine îl poate deschide

| Variabila | |
|---|---|
| `DRAWCAD_PASSWORD` | O parolă pentru toată aplicația, cu utilizatorul `drawcad`. Gol înseamnă fără parolă |
| `DRAWCAD_ALLOWED_HOSTS` | Numele și adresele la care îl deschizi, de exemplu `192.168.1.10,unraid.local`. Celelalte sunt refuzate |
| `DRAWCAD_ALLOWED_ORIGINS` | Adresa reverse proxy-ului, dacă folosește alt domeniu |

În modul `personal` fără parolă, completează `DRAWCAD_ALLOWED_HOSTS`. Altfel, o pagină web din afară ar putea ajunge la desenele tale printr-un browser din rețea.

## Cât se păstrează desenele

`DRAWCAD_RETENTION_DAYS` este 30: un desen pe care nu l-a deschis nimeni 30 de zile se șterge. Când îl deschizi, numărătoarea începe din nou. `0` le păstrează pe toate.

PDF-urile exportate sunt pe calculatorul tău și nu sunt atinse.

## Limite și foldere

| Variabila | Implicit | |
|---|---|---|
| `DRAWCAD_MAX_UPLOAD_MB` | `200` | Cel mai mare fișier, în MB |
| `DRAWCAD_MAX_PAGES` | `300` | Pagini într-un document |
| `DRAWCAD_OCR_LANG` | `ron+eng` | Limbile pentru recunoașterea textului. Imaginea are româna și engleza |
| `DRAWCAD_CACHE_MB` | `256` | Memorie pentru paginile deja desenate |
| `PUID`, `PGID` | `99`, `100` | Utilizatorul care deține folderul de date |

## Ce se întâmplă cu un fișier deschis

Fișierele nu sunt considerate de încredere. Fiecare e citit într-un proces separat, cu timp și memorie limitate, iar din PDF-uri se scot scripturile, acțiunile automate și atașamentele. Desenul nu se schimbă, iar un mesaj spune ce s-a scos.
