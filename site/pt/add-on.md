# Complemento Material Notes

Crie e gerencie tipos de nota Basic e cartões interativos de múltipla escolha no Anki Desktop. Use o complemento para alterar estilos, definir configurações padrão e editar notas selecionadas no **Browse**.

## Instalar

1. Baixe `material-notes.ankiaddon` nas [versões do GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest).
2. No Anki Desktop, abra **Ferramentas → Complementos → Instalar a partir de arquivo…** e selecione o arquivo.
3. Reinicie o Anki e abra **Ferramentas → Material Notes…**.

![Gerenciador do Material Notes mostrando os tipos de nota e seus baralhos](/screenshots/addon-overview.png)

## Criar e configurar um tipo de nota

Escolha **New… → Basic** para cartões de pergunta e resposta ou **New… → Multiple Choice** para cartões interativos. Configure entre 2 e 10 campos de opções e preencha apenas os necessários para cada pergunta, com um mínimo de dois.

![Janela para criar um tipo de nota de múltipla escolha](/screenshots/addon-create.png)

Em **Settings… → Multiple Choice defaults**, ajuste o embaralhamento, o número de colunas, os rótulos e o feedback. Consulte o [guia de configurações](/pt/multiple-choice-settings) para ver todas as opções.

![Aba de configurações padrão de múltipla escolha](/screenshots/addon-defaults.png)

## Aplicar estilos a notas existentes

Ative **Dynamic styles (advanced)** para usar estilos diferentes em um mesmo tipo de nota. Abra **Apply style…**, escolha o tipo e aplique o estilo a um baralho ou a todas as notas existentes desse tipo. **Current styles** mostra quais estilos serão substituídos. Consulte o [guia de tags de estilo](/pt/style-tags).

![Janela para aplicar estilos com um resumo dos estilos atuais](/screenshots/addon-apply-style.png)

## Editar uma seleção no Browse

Clique com o botão direito nas notas selecionadas e escolha **Apply Material style…** ou **Edit Multiple Choice settings…**. As configurações atuais aparecem ao lado dos valores padrão. Escolha **Use note type default** para voltar ao valor do tipo de nota. Se a seleção usar um único tipo gerenciado pelo complemento, **Edit note type defaults…** abre as configurações desse tipo.

![Configurações de uma nota de múltipla escolha ao lado dos valores padrão do tipo](/screenshots/addon-selected-settings.png)

## Converter notas Basic

No **Browse**, selecione notas de um único tipo com os campos `Front` e `Back` e escolha **Convert to Material Basic…**. Escolha um estilo e prossiga. O complemento cria ou reutiliza o tipo de destino e abre **Change Note Type** do Anki com esse tipo selecionado. Material Basic gera um único cartão. Para notas com cartão invertido, confira qual cartão e qual mapeamento de campos manter antes de confirmar.

![Janela para converter três notas com cartão invertido para o estilo Blue Outlined](/screenshots/addon-convert-basic.png)

## Atualizar um tipo de nota

Quando houver uma atualização, selecione o tipo e clique em **Upgrade**. **Upgrade CSS only** atualiza a folha de estilo quando há uma atualização de CSS. **Upgrade all** também pode substituir HTML e JavaScript personalizados. As duas opções preservam o conteúdo e as tags. Depois de fechar o Material Notes, você pode desfazer a atualização no menu **Editar** do Anki.

![Confirmação com as opções de atualizar apenas o CSS ou atualizar tudo](/screenshots/addon-upgrade.png)

[Experimentar a demonstração de múltipla escolha](/pt/demos/multiple-choice)
