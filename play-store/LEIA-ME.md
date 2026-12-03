# Serein — kit Google Play e divulgação 1.3.0

Atualizado em 25/11/2026. Pacote `io.serein.app`, versionCode 4, target API 36. Nenhuma conta, ficha, campanha ou publicação na Play Console foi criada. O responsável informou que ainda não possui AdSense/AdMob ou ficha Google Play.

## Materiais

- `graphics/icon-512.png`: ícone 512 × 512.
- `graphics/feature-<idioma>-1024x500.png`: cinco imagens de destaque, com identidade original e Lumi.
- `listings/`: títulos, descrições curtas/completas e notas de versão atualizados em pt-BR, en-US, fr-FR, it-IT e es-ES. Limites 30/80/4.000/500 caracteres validados.
- `social/`: 20 cartões 1080 × 1350 com legendas e links por tema/idioma. **Arte promocional; não são screenshots de aparelho.**
- `policy/privacy-policy.html`: política atualizada nos cinco idiomas, também empacotada no app. URL após deploy: `https://serein.audeladedonnees.fr/privacy/`.
- `policy/play-console-respostas.md`: apoio para formulários, coerente com publicidade opcional.
- `index.html`: galeria para revisão dos materiais.

As capturas em `previews/` são registros web antigos para revisão e não screenshots Android. Antes de enviar à loja, capturar pelo menos duas imagens reais no aplicativo de lançamento, com texto legível e sem overlays de depuração. Não afirmar que mockups ou cartões vieram de um aparelho.

## Android e anúncios

A compilação usa o projeto Gradle real com os SDKs Google Mobile Ads/UMP. O HTML, JSON, 365 MP3 e sons ficam no APK/AAB: não carregam a URL pública. O APK debug usa IDs Google de teste. Sem IDs reais o release desativa publicidade. Com IDs reais e mensagens configuradas, o release usa UMP antes de solicitar anúncios. Banners ficam fora das meditações.

O AAB sem assinatura serve para revisão técnica. Para publicar, gerar release com chave de upload própria, completar os formulários e testes exigidos pela conta e obter revisão do Google. Consultar `../android/README.md` para as variáveis `SEREIN_UPLOAD_*` e `SEREIN_ADMOB_*`. Não enviar APK debug à loja.

## Reproduzir materiais

`python3 scripts/refresh_store_release.py` atualiza os textos e a galeria. `python3 scripts/build_privacy.py` atualiza a política. `node scripts/render_growth_assets.cjs` gera os cartões usando `@napi-rs/canvas` instalado no ambiente de desenvolvimento. Os arquivos de `source/` são referências históricas; os scripts atuais ficam em `scripts/` na raiz.

O plano de aquisição e configuração está em `../docs/growth-launch.md`. Não existe garantia de tráfego, monetização, aprovação ou crescimento exponencial.

Fontes oficiais: [assets](https://support.google.com/googleplay/android-developer/answer/9866151), [target API](https://support.google.com/googleplay/android-developer/answer/11926878), [assinatura](https://developer.android.com/studio/publish/app-signing), [dados do SDK](https://developers.google.com/admob/android/privacy/play-data-disclosure).
