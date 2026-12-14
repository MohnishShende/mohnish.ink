import { getCollection } from 'astro:content';

function xmlEscape(s: string): string {
  return s
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&apos;');
}

export async function GET() {
  const works = (await getCollection('works')).sort(
    (a, b) => b.data.date.localeCompare(a.data.date) || a.data.title.localeCompare(b.data.title)
  );

  const items = works
    .map((w) => {
      const pubDate = new Date(`${w.data.date}T00:00:00Z`).toUTCString();
      const link = `https://mohnish.ink${w.data.route}`;
      return [
        '    <item>',
        `      <title>${xmlEscape(w.data.title)}</title>`,
        `      <link>${xmlEscape(link)}</link>`,
        `      <guid isPermaLink="true">${xmlEscape(link)}</guid>`,
        `      <pubDate>${pubDate}</pubDate>`,
        `      <description>${xmlEscape(w.data.summary)}</description>`,
        '    </item>',
      ].join('\n');
    })
    .join('\n');

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>mohnish.ink — Research &amp; Writing</title>
    <link>https://mohnish.ink/works/</link>
    <description>Independent multidisciplinary research, monographs, essays, and analytical tradecraft by Mohnish Shende.</description>
    <language>en</language>
    <atom:link href="https://mohnish.ink/publications.xml" rel="self" type="application/rss+xml" />
${items}
  </channel>
</rss>
`;

  return new Response(xml, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
}
