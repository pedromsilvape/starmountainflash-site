import type { Metadata, Viewport } from 'next';
import { site } from '@/data/site';

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: {
    default: 'Starmountain Flash · Websites e automações com IA para empresas',
    template: '%s',
  },
  description: site.descricao,
  authors: [{ name: site.fundador, url: site.url + '/sobre' }],
  creator: site.fundador,
  publisher: site.nome,
  formatDetection: { telephone: false },
  // Caminhos fixos em public/, sem hash de build: o Google e os browsers
  // procuram-nos em endereços previsíveis, e o /favicon.ico é pedido na raiz
  // mesmo quando não está declarado.
  icons: {
    icon: [
      { url: '/favicon.ico', sizes: '48x48', type: 'image/x-icon' },
      { url: '/favicon-v2.png', sizes: '192x192', type: 'image/png' },
      { url: '/icon.svg', type: 'image/svg+xml' },
    ],
    apple: [{ url: '/apple-touch-icon.png', sizes: '180x180', type: 'image/png' }],
    shortcut: ['/favicon.ico'],
  },
};

export const viewport: Viewport = {
  themeColor: '#FFFFFF',
  width: 'device-width',
  initialScale: 1,
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  // As páginas do site são estáticas (public/, design v6). O React só serve a 404,
  // que traz o seu próprio corpo, estilos e script (ver not-found.tsx).
  return (
    <html lang="pt-PT" suppressHydrationWarning>
      <body>{children}</body>
    </html>
  );
}
