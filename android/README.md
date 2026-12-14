# Serein Android 1.4.0 — HTML incluído no aplicativo

Abra esta pasta no Android Studio. Requisitos: JDK 17, Android SDK 36 e Gradle 8.13 (wrapper com SHA256 incluído), plugin Android 8.13.2. O catálogo de 16 sessões nos cinco idiomas, 365 MP3 Kokoro, vídeos e sons permanece em `app/src/main/assets/web`.

O WebView usa a origem virtual `appassets.androidplatform.net`; os pedidos são interceptados e resolvidos localmente, inclusive `/api/sessions` e `/api/music`. Navegação externa e requisições remotas do WebView continuam bloqueadas. Não é um encapsulamento da URL pública. O motor Kokoro e o banco SQLite não entram no aplicativo.

## Compilar

Na raiz do repositório, com as dependências Flask instaladas:

```bash
python3 scripts/build_apk.py
python3 scripts/build_apk.py --bundle
```

Os scripts exportam o conteúdo do banco selecionado por `SEREIN_DB`, depois compilam o projeto Gradle real. Saídas: `dist/serein-1.4.0-debug.apk` e `dist/serein-1.4.0-release.aab`. A chave debug persistida em `.local-signing/serein-debug.jks` é reutilizada e fica fora do Git. Em uma cópia limpa aberta no Android Studio, o Gradle usa a chave debug padrão se essa chave persistida não existir. Sem chave de upload configurada, o AAB é **sem assinatura e não pode ser enviado à loja**.

Alternativa no Android Studio: exportar os assets com `python3 scripts/export_android_assets.py`, sincronizar Gradle, executar `assembleDebug` ou `bundleRelease`.

## Publicidade nativa e consentimento

A permissão INTERNET agora existe para AdMob/UMP nativos; o conteúdo local continua disponível sem rede. Há também ACCESS_NETWORK_STATE e VIBRATE. As bibliotecas Google podem acrescentar permissões normais de execução, como WAKE_LOCK e FOREGROUND_SERVICE; o relatório do Manifest mesclado deve ser conferido no release. As permissões AD_ID e Privacy Sandbox Ad Services são removidas do Manifest mesclado. O SDK ainda pode tratar outros identificadores e dados de rede quando ativado; revisar a declaração de dados do binário final.

`debug` usa apenas o app e o banner de demonstração oficiais do Google. Não representa monetização e não deve ser publicado. `release` mantém os anúncios desativados enquanto faltarem IDs reais. Para habilitar, definir no ambiente de compilação ou como propriedades Gradle:

- `SEREIN_ADMOB_APP_ID`: ID do aplicativo AdMob, com `~`.
- `SEREIN_ADMOB_BANNER_ID`: ID do bloco banner, com `/`.

Configurar as mensagens de privacidade no AdMob antes do release. O release consulta UMP em cada início e só inicializa anúncios quando `canRequestAds()` permite. O debug usa anúncios de teste, sem depender de uma mensagem de conta inexistente. A entrada de opções de privacidade aparece quando UMP a exige. Não há intersticiais nem anúncios recompensados; o SDK Google é configurado sem som: o banner fica fora do leitor e é destruído ao abrir uma meditação, evitando renovação durante a prática.

## Assinatura de upload

Para gerar um AAB assinado com uma chave própria, fornecer por ambiente protegido: `SEREIN_UPLOAD_KEYSTORE` (caminho absoluto), `SEREIN_UPLOAD_STORE_PASSWORD`, `SEREIN_UPLOAD_KEY_ALIAS`, `SEREIN_UPLOAD_KEY_PASSWORD`. Não reutilizar a chave debug como chave de lançamento e não incluir senhas em comandos de shell, Git, ZIP ou materiais da loja.

## Privacidade e validação

A política nos cinco idiomas fica em `/privacy.html` dentro do app e, após deploy, em `https://serein.audeladedonnees.fr/privacy/`. O Android não envia os contadores de uso web nem textos das meditações para analytics. O compartilhamento abre a folha nativa somente após o usuário tocar no botão.

Ainda testar em aparelho Android: áudio nos cinco idiomas, retomada e pausa, Voltar, splash, rotação, vibração, modo avião, anúncios de teste e opções de privacidade com uma conta UMP configurada. Não há emulador instalado neste ambiente. Capturas web ou peças promocionais não substituem screenshots Android para o Google Play.

## Correção de áudio 1.3.1 (código 5)

O WebView passa a ser o único responsável pelo foco dos áudios HTML (narração Kokoro e sons de fundo). O foco nativo é pedido somente pela voz opcional do aparelho quando não há som HTML em reprodução; ele é liberado antes de iniciar um arquivo de áudio. Retornos antigos de perda de foco são ignorados após essa transferência. A pausa ao sair do aplicativo continua ativa. A correção precisa de uma atualização Android; atualizar o site não altera o HTML incluído em um APK já instalado.

## Paisagens e natureza 1.4.0 (código 6)

Três novos loops artísticos originais: mar, bosque e lago ao anoitecer. O seletor de paisagem funciona em qualquer meditação e o vídeo continua opcional. O catálogo de sons passa a ter 12 opções, com vento suave e cascata distante. Os novos controles estão traduzidos nos cinco idiomas. Vídeos silenciosos, cartazes e sons são incluídos nos assets locais. Não há EMDR nem estimulação bilateral nesta versão.
