import type { Metadata } from 'next';
import Script from 'next/script';
import { CORPO, CSS, JS } from '@/lib/pagina404';

export const metadata: Metadata = {
  title: 'Página não encontrada · Starmountain Flash',
  description: 'Esta página não existe.',
  robots: { index: false, follow: true },
};

/**
 * 404 com o design do site v6: o corpo vem da página gerada (site-v6/prod.py → src/lib/pagina404.ts).
 * Em endereços /en, o próprio script do site troca os textos para inglês.
 */
export default function PaginaNaoEncontrada() {
  return (
    <>
      <link rel="stylesheet" href={CSS} precedence="v6" />
      <div dangerouslySetInnerHTML={{ __html: CORPO }} />
      <Script src={JS} strategy="afterInteractive" />
    </>
  );
}
