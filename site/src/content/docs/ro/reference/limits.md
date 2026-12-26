---
title: Limite
description: Ce nu face DrawCAD sau face doar în parte.
---

## Nu există

- **Conturi de utilizator** sau doi oameni care editează deodată același desen.
- **Salvare ca DWG.** Un DWG se exportă ca DXF.
- **Ajustaje peste 500 mm.** Tabelele ISO 286 merg până la 500 mm, cu treptele IT1–IT18, fără literele t, v și y.
- **Simboluri de sudură** după ISO 2553.

## Doar în parte

- **Ștergerea din original.** Obiectele dintr-un bloc al PDF-ului, de multe ori indicatorul, se pot doar acoperi. Suprafețele pline și imaginile nu se pot tăia, doar scoate întregi sau acoperi.
- **Textul desenat ca linii.** Așa exportă AutoCAD fonturile SHX. Se poate șterge ca linii și citi cu recunoașterea textului, dar în PDF nu e text.
- **Rotirea.** Textele, cotele și formele se rotesc cu orice unghi. Tabelele, cadrele de toleranță, simbolurile și dreptunghiurile doar cu câte 90°.
- **Recunoașterea textului.** Bună pe indicator, note și cote clare. Mai slabă pe text mic sau atins de linii. Nu cunoaște semnele GD&T.
- **Scanare în DXF.** Experimental. Sub 200 DPI sau cu linii șterse, rezultatul trebuie curățat în CAD.
- **DXF și DWG.** Solidele 3D și obiectele OLE sunt lăsate deoparte. Exportul originalului cu adnotări cere DXF 2000 sau mai nou.

## Verifică ce trimiți

DrawCAD măsoară ce e desenat, iar un desen nu e mereu la scară. Compară valorile importante cu cele date de client și uită-te peste PDF-ul exportat înainte să îl trimiți mai departe.

Ai găsit o greșeală? [Semnaleaz-o](https://github.com/movidiu64/DrawCAD/issues), cu versiunea scrisă jos, în **Setări**. Semnalările sunt publice, deci nu atașa desenul unui client.
