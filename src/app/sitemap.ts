import type { MetadataRoute } from 'next';
import { site } from '@/data/site';
import { trabalhosPublicados } from '@/data/trabalhos';
import { temTraducao, todosOsPosts } from '@/lib/posts';

export const dynamic = 'force-static';

type Freq = MetadataRoute.Sitemap[number]['changeFrequency'];

export default function sitemap(): MetadataRoute.Sitemap {
  const agora = new Date();
  const alt = (c: string) => ({ languages: { 'pt-PT': site.url + (c || '/'), en: site.url + '/en' + c } });

  /** Página em PT e em EN (/en + caminho), cada uma a indicar a outra. */
  const par = (c: string, priority: number, changeFrequency: Freq, lastModified = agora): MetadataRoute.Sitemap => [
    { url: site.url + (c || '/'), lastModified, changeFrequency, priority, alternates: alt(c) },
    { url: site.url + '/en' + c, lastModified, changeFrequency, priority: Math.max(0.1, priority - 0.1), alternates: alt(c) },
  ];

  const paginas: [string, number, Freq][] = [
    ['', 1, 'monthly'],
    ['/starmap', 0.9, 'monthly'],
    ['/sobre', 0.8, 'yearly'],
    ['/contacto', 0.8, 'yearly'],
    ['/trabalhos', 0.7, 'monthly'],
    ['/blog', 0.6, 'weekly'],
    ['/privacidade', 0.2, 'yearly'],
    ['/cookies', 0.2, 'yearly'],
    ['/termos', 0.2, 'yearly'],
    ['/aviso-legal', 0.2, 'yearly'],
  ];

  /** Páginas só em português (site v6, sem versão inglesa por agora). */
  const soPt: [string, number, Freq][] = [
    ['/starcadence', 0.9, 'monthly'],
    ['/starorbit', 0.8, 'monthly'],
    ['/starprism', 0.9, 'monthly'],
    ['/ferramentas', 0.6, 'monthly'],
  ];

  return [
    ...paginas.flatMap(([c, p, f]) => par(c, p, f)),
    ...soPt.map(([c, priority, changeFrequency]) => ({ url: site.url + c, lastModified: agora, changeFrequency, priority })),
    ...trabalhosPublicados.flatMap((t) => par('/trabalhos/' + t.slug, 0.6, 'yearly')),
    ...todosOsPosts().flatMap((p) =>
      temTraducao(p.slug, 'en')
        ? par('/blog/' + p.slug, 0.5, 'yearly', new Date(p.atualizado || p.data))
        : [{ url: `${site.url}/blog/${p.slug}`, lastModified: new Date(p.atualizado || p.data), changeFrequency: 'yearly' as const, priority: 0.5 }],
    ),
  ];
}
