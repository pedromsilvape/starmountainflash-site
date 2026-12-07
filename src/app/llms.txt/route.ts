import { site } from '@/data/site';
import { trabalhosPublicados } from '@/data/trabalhos';
import { dataPt, todosOsPosts } from '@/lib/posts';

export const dynamic = 'force-static';

/**
 * /llms.txt — resumo do site em texto simples, para motores de IA.
 * É gerado a partir dos mesmos dados das páginas, por isso não fica
 * desatualizado quando se acrescenta um trabalho ou um artigo.
 */
/** As mesmas perguntas da página inicial. */
const faqs = [
  { q: 'Quanto custa um website?', a: 'Depende do que o site tem de ter. Começa sempre por uma proposta visual gratuita, e o orçamento só vem depois, se quiser avançar.' },
  { q: 'Preciso de mudar de programas para automatizar?', a: 'Não. Durante a semana do StarMap a equipa trabalha como sempre e regista as tarefas; as automações ligam-se às ferramentas que a empresa já usa.' },
  { q: 'Quanto tempo demora?', a: 'O prazo fica combinado antes de começar. Landing pages são o formato mais rápido; lojas online e automações levam mais tempo.' },
  { q: 'O que é aparecer no ChatGPT, na prática?', a: 'Quando alguém pede ao ChatGPT uma recomendação no seu setor, a resposta traz dois ou três nomes. O trabalho é fazer com que o seu esteja entre eles mais vezes, e medi-lo todos os meses.' },
  { q: 'Preciso de site para automatizar?', a: 'Não. As automações ligam-se às ferramentas que a empresa já usa: email, Excel, programa de faturação, CRM.' },
  { q: 'Trabalha só com empresas da Covilhã?', a: 'Não. Estou na Covilhã, mas trabalho com clientes em todo o país. As reuniões fazem-se online.' },
];

export function GET() {
  const posts = todosOsPosts();
  const u = site.url;

  const linhas = [
    '# Starmountain Flash',
    '',
    `> ${site.descricao} Um só responsável, do primeiro esboço ao lançamento.`,
    '',
    `- Fundador: ${site.fundador}, com formação militar`,
    `- Fotografia do fundador: ${u}/img/pedro-pereira.jpg`,
    `- Logótipo: ${u}/img/logo-starmountain-flash.png`,
    `- Base: ${site.localidade}, Serra da Estrela, Portugal · clientes em todo o país`,
    `- Contacto: ${site.email} · ${site.telefone} · https://wa.me/${site.whatsapp}`,
    '',
    '## Métodos',
    '',
    'Através do método StarCadence, tiro das mãos da equipa todo o trabalho repetitivo, para que a empresa cresça e a equipa respire. Há duas portas de entrada: automações (StarMap → StarCadence → StarOrbit) e websites (proposta visual gratuita → StarPrism → StarOrbit). O valor é apresentado em reunião, antes de qualquer compromisso.',
    '',
    `- **StarMap** (${u}/starmap): diagnóstico de automação. Reunião inicial, cinco dias úteis de registo das tarefas da equipa numa plataforma própria (diagnostico.starmountainflash.pt), relatório com onde vai o tempo, o que automatizar primeiro e o que não vale a pena, apresentado em reunião.`,
    `- **StarCadence** (${u}/starcadence): automações construídas por etapas a partir do relatório do StarMap, ligadas às ferramentas que a empresa já usa e testadas pela equipa em cada etapa.`,
    `- **StarOrbit** (${u}/starorbit): acompanhamento mensal das automações e dos websites: monitorização, ajustes, manutenção e revisão mensal. Níveis Essencial, Ativo e Parceiro.`,
    `- **StarPrism** (${u}/starprism): websites e lojas online à medida, feitos em código, pensados para telemóvel, com SEO técnico e conteúdo preparado para assistentes de IA. Começa por uma proposta visual gratuita.`,
    `- Ferramentas a que as automações se ligam: ${u}/ferramentas`,
    '',
    '## Trabalhos',
    '',
    ...trabalhosPublicados.map(
      (t) => `- **${t.nome}**${t.localidade ? `, ${t.localidade}` : ''} (${u}/trabalhos/${t.slug}): ${t.resumo}`,
    ),
    '',
    '## Páginas principais',
    '',
    `- Início: ${u}/`,
    `- StarMap: ${u}/starmap`,
    `- StarCadence: ${u}/starcadence`,
    `- StarOrbit: ${u}/starorbit`,
    `- StarPrism: ${u}/starprism`,
    `- Ferramentas: ${u}/ferramentas`,
    `- Trabalhos: ${u}/trabalhos`,
    `- Sobre: ${u}/sobre`,
    `- Blog: ${u}/blog`,
    `- Contacto: ${u}/contacto`,
    `- Privacidade: ${u}/privacidade`,
    `- Cookies: ${u}/cookies`,
    `- Termos: ${u}/termos`,
    `- Aviso legal: ${u}/aviso-legal`,
    '',
    '## Artigos',
    '',
    ...(posts.length
      ? posts.map((p) => `- [${p.titulo}](${u}/blog/${p.slug}) — ${p.categoria}, ${dataPt(p.data)}. ${p.descricao}`)
      : ['Ainda sem artigos publicados.']),
    '',
    '## Perguntas frequentes',
    '',
    ...faqs.flatMap((f) => [`**${f.q}**`, f.a, '']),
    '## English',
    '',
    `The whole site is also available in English at ${u}/en (${u}/en/starmap, ${u}/en/starcadence, ${u}/en/starorbit, ${u}/en/starprism).`,
    '',
    `Última atualização: ${dataPt(new Date().toISOString())}`,
    '',
  ];

  return new Response(linhas.join('\n'), {
    headers: {
      'content-type': 'text/plain; charset=utf-8',
      'cache-control': 'public, max-age=0, must-revalidate',
    },
  });
}
