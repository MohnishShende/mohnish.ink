import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';

export const GET: APIRoute = async () => {
  const works = (await getCollection('works')).sort((a, b) =>
    a.data.route.localeCompare(b.data.route)
  );

  const staticPaths = [
    '/',
    '/works/',
    '/publications/',
    '/essays/',
    '/investigative-research/',
    '/intelligence-osint/',
    '/manifesto/',
    '/search/',
    '/about/',
    '/licensing/',
  ];

  const urls = [
    ...staticPaths.map((p) => `  <url><loc>https://mohnish.ink${p}</loc></url>`),
    ...works.map(
      (w) => `  <url><loc>https://mohnish.ink${w.data.route}</loc><lastmod>${w.data.date}</lastmod></url>`
    ),
  ];

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.join('\n')}
</urlset>
`;

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
