---
title: DXF și DWG
description: Deschizi desene DXF și DWG, alegi unitățile, straturile și fonturile, le adnotezi și le salvezi înapoi ca DXF.
---

Deschizi un `.dxf` sau un `.dwg` la fel ca un PDF. Îl poți salva ca PDF, îi poți adăuga cote sau poți face DXF dintr-un DWG.

## Paginile

- Fiecare **layout** care are ceva pe el devine o pagină, la scara primului lui viewport.
- Un desen care are doar **model space** e așezat pe o foaie ISO, la o scară standard. Dacă a fost desenat cu chenarul lui, chenarul devine pagina.

Mesajul de la deschidere spune ce pagini s-au făcut și la ce scară. Fiecare pagină o păstrează pe a ei.

## Dacă mărimea e greșită

Fișierul spune în ce unități a fost desenat, iar uneori greșește. O piesă de 500 mm care măsoară 12,7 m a fost desenată în milimetri, într-un fișier marcat în inch. La **Straturi → Desen DXF → Unități** alege **mm**.

## Straturi și culori

În același loc sunt straturile desenului. Ochiul ascunde un strat din pagină, din snap și din export. Desenul apare negru, ca pe hârtie; **Culorile desenului** le aduce înapoi pe ale lui.

## Fonturi

Un font care lipsește pe calculator e înlocuit cu unul tehnic, iar mesajul de la deschidere îi spune numele. Ca să arate exact, adaugă fonturile din AutoCAD-ul sau Inventor-ul tău la **Setări → Fonturi DXF / DWG** și deschide desenul din nou. Merge în aplicația de Windows și pe un server în modul `personal`. Pe un server folosit de mai mulți, cine îl administrează le pune în folderul `fonts` din folderul de date.

## Salvează-l înapoi

[Exportă](../export/) ca DXF și lasă **Desenul DXF original**. Fiecare entitate, strat și bloc rămâne cum era, iar ce ai adăugat vine pe straturi separate, cu nume care încep cu `DRAWCAD`. Și un DWG se salvează tot ca DXF; DrawCAD nu scrie DWG.

## Ce nu se deschide

Solidele 3D și obiectele OLE sunt lăsate deoparte, iar mesajul de la deschidere o spune. Un DWG foarte nou sau stricat se poate deschide cu erori. Dacă se poate, cere un DXF sau un DWG de versiune mai veche.

Fișierele DWG sunt citite de [LibreDWG](https://www.gnu.org/software/libredwg/), care vine cu DrawCAD.
