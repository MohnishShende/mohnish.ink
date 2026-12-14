import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://mohnish.ink',
  trailingSlash: 'always',
  build: {
    format: 'directory',
  },
  markdown: {
    gfm: true,
    smartypants: false,
    syntaxHighlight: false,
  },
});
