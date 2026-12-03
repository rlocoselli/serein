# Apoio para a Play Console — versão 1.3.0

Preparado em 25/11/2026. Confirmar as respostas contra o **AAB assinado final**, as configurações da conta e o uso real. Este arquivo não preenche nem submete formulários.

- Responsável informado no material existente: Audela, admin@audeladedonnees.fr. Conferir os dados legais da conta de desenvolvedor.
- Categoria sugerida: Saúde e fitness, com meditação e relaxamento para bem-estar. Não há Health Connect, diagnóstico, tratamento médico, pesquisa clínica ou dados de saúde solicitados.
- Público: o conteúdo não foi concebido especificamente para crianças. Definir no Console o público editorial real e preencher IARC; não presumir classificação automática. Caso se pretenda público infantil, revisar o produto e a integração de anúncios antes do envio.
- Acesso: sem login; nenhuma credencial de administração no APK. Não há cadastro nem compras no aplicativo.
- Anúncios: **debug contém integração de anúncios Google de teste e não é publicável**. No release atual, sem IDs reais, anúncios ficam desativados. Ao habilitar AdMob, declarar que contém anúncios e revisar os demais formulários. Não usar a antiga resposta permanente de que o produto nunca tem publicidade.
- Dados: preferências e contador locais continuam no aparelho. Os contadores web não são enviados pelo aplicativo. Quando AdMob é inicializado, seu SDK pode coletar/compartilhar IP (localização aproximada), interações, diagnósticos e identificadores como app set ID para publicidade e prevenção de fraude. A permissão AD_ID está removida, mas isso **não torna o SDK livre de coleta**. Informar as categorias e finalidades com base na documentação oficial e na configuração final; não marcar genericamente “nenhum dado coletado” em um release monetizado.
- Consentimento: UMP no release antes dos anúncios; formulário de opções quando exigido. Mensagens regionais precisam ser configuradas na conta. Testar consentimento, rejeição e retomada em aparelho.
- Permissões: INTERNET e ACCESS_NETWORK_STATE para publicidade/UMP; VIBRATE para pulsos opcionais. O WebView continua restrito a arquivos locais. Sem câmera, microfone, localização precisa, contatos ou permissões de saúde.
- Política: `https://serein.audeladedonnees.fr/privacy/` após o redéploy; versão local acessível no app. Rever a política quando mudar provedores, retenção, dados ou público.
- Saúde: preencher a declaração correspondente a meditação/bem-estar. O app não foi clinicamente validado, não é dispositivo médico e não promete cura, tratamento ou estimulação médica do nervo vago. Interromper em caso de desconforto.
- Conteúdo: textos e histórias originais fixos; Kokoro é voz sintética pré-gerada, não chatbot. Créditos das vozes, música e fontes estão incluídos. Sons sintetizados originais e arranjo de Beethoven têm licenças documentadas.
- Conta/exclusão: não há conta de usuário. Preferências locais podem ser removidas nas configurações do aparelho; contatos de privacidade estão na política.

Fontes: [dados do SDK Google](https://developers.google.com/admob/android/privacy/play-data-disclosure), [UMP](https://developers.google.com/admob/android/privacy), [Segurança dos dados](https://support.google.com/googleplay/android-developer/answer/10787469), [política de saúde](https://support.google.com/googleplay/android-developer/answer/16679511).
