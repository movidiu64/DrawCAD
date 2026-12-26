import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

const github = 'https://github.com/movidiu64/DrawCAD';
const group = (label, ro, items) => ({ label, translations: { ro }, items: items.map((slug) => ({ slug })) });

export default defineConfig({
  site: 'https://movidiu64.github.io',
  base: '/DrawCAD',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'DrawCAD',
      description: 'Dimensions, tolerances, GD&T and revisions on technical drawings, right on the PDF or the scan.',
      logo: { src: './src/assets/logo.svg' },
      favicon: '/favicon.svg',
      social: [{ icon: 'github', label: 'GitHub', href: github }],
      editLink: { baseUrl: `${github}/edit/main/site/` },
      defaultLocale: 'root',
      locales: {
        root: { label: 'English', lang: 'en' },
        ro: { label: 'Română', lang: 'ro' },
      },
      customCss: [
        '@fontsource/barlow/latin-400.css',
        '@fontsource/barlow/latin-ext-400.css',
        '@fontsource/barlow/latin-600.css',
        '@fontsource/barlow/latin-ext-600.css',
        '@fontsource-variable/jetbrains-mono/index.css',
        './src/styles/site.css',
      ],
      components: { Hero: './src/components/Hero.astro', Footer: './src/components/Footer.astro' },
      sidebar: [
        group('Start', 'Început', ['start/install', 'start/first-drawing', 'start/updates']),
        group('Use', 'Folosire', [
          'use/window',
          'use/points',
          'use/dimensions',
          'use/tolerances',
          'use/annotations',
          'use/drawing',
          'use/revisions',
          'use/original',
          'use/scans',
          'use/dxf-dwg',
          'use/export',
        ]),
        group('Reference', 'Referință', ['reference/commands', 'reference/server', 'reference/limits']),
      ],
    }),
  ],
});
