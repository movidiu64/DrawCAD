# The guide site

The guide at <https://movidiu64.github.io/DrawCAD/>, made with [Starlight](https://starlight.astro.build). It is the short,
illustrated guide for users; the complete reference stays in [`docs/guide.md`](../docs/guide.md).

```sh
cd site
npm ci
npm run dev      # http://localhost:4321/DrawCAD/
npm run build    # into site/dist
npm run check    # links, pictures and headings of the built site
```

- English pages are in `src/content/docs`, Romanian ones with the same names in `src/content/docs/ro`. A page without a
  Romanian version shows the English one with a note.
- The tables in *Keys and commands* come from `../frontend/js` at every build, by `sync.mjs`.
- Links between pages are relative (`../points/`), so that they work under any address.
- `.github/workflows/site.yml` publishes the site when `main` changes.

## Pictures

They are taken from the app itself, on a drawing made for the guide (`pictures/sample.py`). Never use a customer's
drawing. After a change in the interface, start a server in `personal` mode with an empty data folder and run:

```sh
pip install -r backend/requirements.txt playwright
python site/pictures/take.py http://127.0.0.1:8765
```

It writes the pictures in both languages, the steps of the first page (`public/demo`) and the sample PDFs
(`public/samples`). `en`, `ro`, `demo`, `editor`, `compare` and `scan` after the address take only those.
