# Complemento Material Notes

Crie e gerencie tipos de nota Basic e cartões interativos de múltipla escolha no Anki Desktop. Use o complemento para alterar estilos, definir configurações padrão e editar notas selecionadas no **Browse**.

## Instalar

1. No Anki Desktop, abra **Ferramentas → Complementos → Obter complementos…** e digite o código `960490398` do [AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Reinicie o Anki e abra **Ferramentas → Material Notes…**.

Você também pode baixar o arquivo nas [versões do GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest) e escolher **Instalar a partir de arquivo…**.

![Gerenciador do Material Notes mostrando os tipos de nota e seus baralhos](/screenshots/addon-overview.png)

## Criar e configurar um tipo de nota

Escolha **New… → Basic** para cartões de pergunta e resposta ou **New… → Multiple Choice** para cartões interativos. Configure entre 2 e 10 campos de opções e preencha apenas os necessários para cada pergunta, com um mínimo de dois.

Ao criar um tipo Basic, marque **Generate reverse card** para revisar cada nota nos dois sentidos. Preencha **Front** e **Back** uma vez para gerar dois cartões com o mesmo estilo Material.

Para um tipo Material Basic existente com um único modelo de cartão, selecione-o e clique em **Add reverse card…**. A confirmação mostra quantos cartões serão gerados a partir das notas com conteúdo em **Back**. Os cartões existentes mantêm o progresso de estudo. Você pode desfazer a alteração no menu **Editar** do Anki.

[Criar um tipo Basic reversível](/screenshots/addon-basic-reverse-create.png) · [Adicionar um cartão reverso a um tipo existente](/screenshots/addon-basic-reverse-add.png)

![Janela para criar um tipo de nota de múltipla escolha](/screenshots/addon-create.png)

Em **Settings… → Multiple Choice defaults**, configure o modo de revisão, o layout de uma ou duas colunas ou binário, o contador e o limite, o embaralhamento, os rótulos e o feedback. Consulte o [guia de configurações](/pt/multiple-choice-settings) para ver os valores disponíveis.

![Aba de configurações padrão de múltipla escolha](/screenshots/addon-defaults.png)

## Aplicar estilos a notas existentes

Ative **Dynamic styles (advanced)** para usar estilos diferentes em um mesmo tipo de nota. Abra **Apply style…**, escolha o tipo e aplique o estilo a um baralho ou a todas as notas existentes desse tipo. **Current styles** mostra quais estilos serão substituídos. Consulte o [guia de tags de estilo](/pt/style-tags).

![Janela para aplicar estilos com um resumo dos estilos atuais](/screenshots/addon-apply-style.png)

## Editar uma seleção no Browse

Clique com o botão direito nas notas selecionadas e escolha **Apply Material style…** ou **Edit Multiple Choice settings…**. As configurações atuais aparecem ao lado dos valores padrão. Escolha **Use note type default** para voltar ao valor do tipo de nota. Se a seleção usar um único tipo gerenciado pelo complemento, **Edit note type defaults…** abre as configurações desse tipo.

![Configurações de uma nota de múltipla escolha ao lado dos valores padrão do tipo](/screenshots/addon-selected-settings.png)

## Sugerir layouts para notas existentes

Selecione notas ou cartões de Multiple Choice no **Navegador**, clique com o botão direito e escolha **Suggest layouts…**. Revise os grupos sugeridos, use os botões para selecionar um grupo inteiro ou marque notas na coluna **Apply**, e escolha **Apply layouts**.

As candidatas ao layout binário têm duas opções curtas e uma resposta correta. Antes de aplicar, confirme que ✓ para a opção A e ✕ para a opção B fazem sentido para a pergunta. Para duas colunas, cada opção pode ter até quatro palavras e 15 caracteres, incluindo os espaços, com até 11 caracteres por palavra. Opções que combinam um número separado e texto, como datas, têm limite de nove caracteres. A análise inclui notas em Recall e ignora as que já têm tags de layout.

![Sugestões com botões por grupo e o layout padrão de cada tipo de nota](/screenshots/addon-suggest-layouts.png)

## Converter notas Basic

No **Browse**, selecione notas de um único tipo com os campos `Front` e `Back` e escolha **Convert to Material Basic…**. Escolha um estilo e prossiga. O complemento cria ou reutiliza o tipo de destino e abre **Change Note Type** do Anki com esse tipo selecionado. Material Basic gera um único cartão. Para notas com cartão invertido, confira qual cartão e qual mapeamento de campos manter antes de confirmar.

![Janela para converter três notas com cartão invertido para o estilo Blue Outlined](/screenshots/addon-convert-basic.png)

## Atualizar tipos de nota

Em **Tools → Material Notes…**, selecione um tipo de nota e clique em **Upgrade**. Quando houver vários tipos com atualizações pendentes, use **Upgrade all…** abaixo da lista para atualizá-los juntos.

**Upgrade CSS only** atualiza as folhas de estilo que têm atualizações disponíveis. Escolha **Upgrade templates and CSS** para instalar os novos recursos de Multiple Choice. Essa opção pode substituir HTML, JavaScript e CSS personalizados. As duas opções preservam o conteúdo e as tags. Depois de fechar o Material Notes, você pode desfazer toda a atualização no menu **Editar** do Anki.

![Confirmação com as opções de atualizar apenas o CSS ou atualizar tudo](/screenshots/addon-upgrade.png)

[Experimentar a demonstração de múltipla escolha](/pt/demos/multiple-choice)
