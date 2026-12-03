# Serein — lançamento e aquisição

Preparado em 25/11/2026. Não há contas AdSense/AdMob nem ficha Google Play informadas. Nenhuma campanha paga, publicação em rede social ou submissão à loja foi realizada.

## O que já pode receber tráfego

O site tem 115 URLs canônicas no catálogo inicial: cinco páginas de idioma, 80 meditações traduzidas, 25 coleções temáticas e cinco apresentações Android. O sitemap acompanha sessões publicadas. As coleções agrupam conteúdo real; não criam promessas clínicas ou páginas vazias para multiplicar palavras-chave. Todos os conteúdos continuam gratuitos.

Links para compartilhar usam `utm_medium=share`. Os 20 cartões em `play-store/social/` têm legendas e URLs por idioma/tema, com `utm_source=social&utm_medium=organic&utm_campaign=launch_13`. São peças promocionais, não screenshots Android. A página Android não apresenta um botão falso de Google Play: o link só aparece quando configurado após a publicação.

## Medir antes de prometer crescimento

O admin mostra contagens dos últimos 30 dias de páginas vistas, aberturas/conclusões, compartilhamentos e acessos ao Android. Não são visitantes únicos, downloads verificados, tempo de leitura ou receita. Os contadores não armazenam identificadores pessoais nem o roteiro/slug escolhido; têm retenção de 90 dias. Googlebot e agentes identificados como robôs não entram na contagem. O filtro é heurístico e não elimina todo tráfego automático. Eventos públicos podem ser repetidos: use Search Console e os relatórios oficiais da loja/anúncios para decisões financeiras.

Compartilhamentos incluem links copiados e a conclusão da folha de compartilhamento do navegador; não confirmam leitura pelo destinatário. Acessos ao Android incluem a apresentação do app e, quando existir, o link da loja; não são instalações.

Sem uma linha de base não existe previsão confiável de crescimento. Não comprar tráfego artificial, backlinks em massa ou cliques em anúncios. Nunca incentivar cliques para apoiar o projeto. Receita e visitantes dependem de demanda, qualidade, divulgação e aprovação das plataformas.

| Período | Ação preparada para o responsável | Medida útil |
|---|---|---|
| Dias 1–3 | Redéployar main; verificar propriedade no Search Console; enviar `/sitemap.xml`; conferir privacidade e rotas em celular | URLs descobertas/indexadas e erros reais de rastreamento |
| Dias 4–10 | Publicar manualmente duas peças no idioma do público existente e compartilhar links relevantes em canais próprios | Impressões/cliques no Search Console, páginas vistas por origem e idioma |
| Dias 11–20 | Comparar temas e divulgar os dois que receberam melhor resposta; oferecer os roteiros a parceiros editoriais pertinentes mediante autorização | Acessos de referência, compartilhamentos concluídos e uso das práticas |
| Dias 21–30 | Publicar o app após teste real, assinatura e revisão da ficha; trocar o link Android pela URL real da loja | Cliques para a loja e instalações no Play Console, separadamente |

Repita o que tiver dados favoráveis e reveja títulos/introduções com base nas consultas reais. Não há garantia de indexação, ranking, aprovação da loja, monetização ou crescimento exponencial.

## Configuração de contas

1. AdSense: criar conta, cadastrar o domínio e obter aprovação. Criar um bloco responsivo e a mensagem de consentimento no painel. Preencher `SEREIN_ADSENSE_CLIENT`, `SEREIN_ADSENSE_SLOT` e a URL CMP Google copiada do código gerado em `SEREIN_CMP_URL`. Usar apenas o bloco manual: deixar anúncios automáticos, âncoras e vinhetas desativados na conta para preservar o leitor. O servidor valida os campos; sem todos eles, não carrega scripts de anúncios. O cliente aguarda a decisão TCF antes do AdSense e pede anúncios não personalizados. A configuração regional e a aprovação da CMP continuam sendo tarefas da conta.
2. AdMob: registrar `io.serein.app`, criar banner e configurar as mensagens UMP. Definir `SEREIN_ADMOB_APP_ID` e `SEREIN_ADMOB_BANNER_ID` **no ambiente de compilação**. Recompilar o release. `debug` usa exclusivamente IDs de teste oficiais. Sem IDs reais o release não inicializa anúncios. Banners são destruídos durante a meditação, sem intersticiais nem anúncios com áudio.
3. `ads.txt` e `app-ads.txt` usam somente o publicador real informado. Para este último, configurar `SEREIN_ADMOB_PUBLISHER=pub-...` no servidor e cadastrar o site como website do desenvolvedor no Play Console. Publicadores de demonstração nunca são declarados como vendedores.
4. Google Play: conta de desenvolvedor, verificação, assinatura de upload, classificação, público-alvo e formulários são necessários. O AAB sem assinatura serve para revisão técnica e não pode ser enviado como release. Usar chave própria protegida por `SEREIN_UPLOAD_*`. O SDK de anúncios exige uma declaração de dados coerente com o binário final.

## Fontes oficiais

- [SEO multilíngue](https://developers.google.com/search/docs/specialty/international/localized-versions)
- [Sitemap e Search Console](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [AdSense e aprovação do site](https://support.google.com/adsense/answer/12176698)
- [CMP para publicidade](https://support.google.com/adsense/answer/16918505)
- [Consentimento UMP Android](https://developers.google.com/admob/android/privacy)
- [Dados tratados pelo Mobile Ads SDK](https://developers.google.com/admob/android/privacy/play-data-disclosure)
- [Target API Google Play](https://support.google.com/googleplay/android-developer/answer/11926878)
