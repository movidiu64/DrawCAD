// Writes the list of commands from the app's own code, so that the guide always shows the ones it has.
import { mkdirSync, writeFileSync } from 'node:fs';
import { commandList } from '../frontend/js/commands.js';
import { FAMILIES, OFF_RAIL } from '../frontend/js/tools.js';
import { EN } from '../frontend/js/i18n_en.js';

const both = (ro) => {
  if (!EN[ro]) throw new Error(`no English text for "${ro}"`);
  return { ro, en: EN[ro] };
};
const commands = Object.fromEntries(commandList().map((c) => [c.id, c]));
const row = ({ label, key, aliases }) => ({ name: both(label), key, aliases });
const inFamily = new Set(FAMILIES.flatMap((f) => f.tools));

const groups = FAMILIES.map((f) => ({ name: both(f.label), rows: f.tools.map((id) => row(commands[id])) }));
const rest = Object.values(commands).filter((c) => !inFamily.has(c.id));
groups.push({ name: { ro: 'Alte comenzi', en: 'Other commands' }, rows: rest.map(row) });
for (const id of OFF_RAIL) if (!rest.some((c) => c.id === id)) throw new Error(`${id} is missing from the list`);

mkdirSync(new URL('src/data/', import.meta.url), { recursive: true });
writeFileSync(new URL('src/data/commands.json', import.meta.url), JSON.stringify(groups, null, 1) + '\n');
console.log(`commands: ${groups.reduce((n, g) => n + g.rows.length, 0)}`);
