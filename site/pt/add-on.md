# Complemento Material Notes

Crie e gerencie tipos de nota Basic e cartões interativos de múltipla escolha no Anki Desktop. Use o complemento para alterar estilos, definir configurações padrão e editar notas selecionadas no **Browse**.

## Instalar

1. No Anki Desktop, abra **Ferramentas → Complementos → Obter complementos…** e digite o código `960490398` do [AnkiWeb](https://ankiweb.net/shared/info/960490398).
2. Reinicie o Anki e abra **Ferramentas → Material Notes…**.

Você também pode baixar o arquivo nas [versões do GitHub](https://github.com/cdmoro/anki-material-notes/releases/latest) e escolher **Instalar a partir de arquivo…**.

![Gerenciador do Material Notes mostrando os tipos de nota e seus baralhos](/screenshots/addon-overview.png)

## Criar e configurar um tipo de nota

Escolha **+ → Basic** para cartões de pergunta e resposta ou **+ → Multiple Choice** para cartões interativos. Configure entre 2 e 10 campos de opções e preencha apenas os necessários para cada pergunta, com um mínimo de dois.

Em **Optional fields**, escolha **Header** para Basic ou **Header**, **Explanation** e **Source** para Multiple Choice. Esses campos começam desativados nos tipos novos. Em Basic, **Header** aparece acima da pergunta nos dois sentidos. Para alterar os campos depois, selecione o tipo e abra **Settings…**. Após a confirmação, remover um campo apaga seu conteúdo de todas as notas do tipo. As atualizações dos modelos preservam os campos ativados.

Ao criar um tipo Basic, marque **Generate reverse card** para revisar cada nota nos dois sentidos. Preencha **Front** e **Back** uma vez para gerar dois cartões com o mesmo estilo Material.

Para um tipo Material Basic existente com um único modelo de cartão, selecione-o e clique em **Add reverse card…**. A confirmação mostra quantos cartões serão gerados a partir das notas com conteúdo em **Back**. Os cartões existentes mantêm o progresso de estudo. Você pode desfazer a alteração no menu **Editar** do Anki.

[Criar um tipo Basic reversível](/screenshots/addon-basic-reverse-create.png) · [Adicionar um cartão reverso a um tipo existente](/screenshots/addon-basic-reverse-add.png)

![Janela para criar um tipo de nota de múltipla escolha](/screenshots/addon-create.png)

Em **Settings… → Multiple Choice defaults**, configure o modo de revisão, o layout de uma ou duas colunas ou binário, o contador e o limite, o embaralhamento, os rótulos e o feedback. Consulte o [guia de configurações](/pt/multiple-choice-settings) para ver os valores disponíveis.

![Configurações do tipo de nota com o menu Upgrades e a aba de configurações padrão de múltipla escolha](/screenshots/addon-defaults.png)

## Aplicar estilos a notas existentes

Ative **Dynamic styles (advanced)** para usar estilos diferentes em um mesmo tipo de nota. Abra **Apply style…**, escolha o tipo e aplique o estilo a um baralho ou a todas as notas existentes desse tipo. **Current styles** mostra quais estilos serão substituídos. Consulte o [guia de tags de estilo](/pt/style-tags).

![Janela para aplicar estilos com um resumo dos estilos atuais](/screenshots/addon-apply-style.png)

## Editar uma seleção no Browse

Clique com o botão direito nas notas selecionadas e escolha **Apply Material style…** ou **Edit Multiple Choice settings…**. As configurações atuais aparecem ao lado dos valores padrão. Escolha **Use note type default** para voltar ao valor do tipo de nota. Se a seleção usar um único tipo gerenciado pelo complemento, **Edit note type defaults…** abre as configurações desse tipo.

O menu **Recall mode → Enable, Disable** ou **Reset to default** aplica a configuração de Recall às notas compatíveis. Enable e Disable definem uma tag na nota; Reset remove a tag para usar o padrão do tipo de nota. O Anki confirma a quantidade de notas afetadas, conta cada nota apenas uma vez mesmo que tenha vários cartões e oferece **Desfazer**.

![Configurações de uma nota de múltipla escolha ao lado dos valores padrão do tipo](/screenshots/addon-selected-settings.png)

## Sugerir layouts para notas existentes

Selecione notas ou cartões de Multiple Choice no **Navegador**, clique com o botão direito e escolha **Suggest layouts…**. Revise os grupos sugeridos, use os botões para selecionar um grupo inteiro ou marque notas na coluna **Apply**, e escolha **Apply suggestions**.

As candidatas ao layout binário têm duas opções curtas e uma resposta correta. Antes de aplicar, confirme que ✓ para a opção A e ✕ para a opção B fazem sentido para a pergunta. Para duas colunas, cada opção pode ter até quatro palavras e 15 caracteres, incluindo os espaços, com até 11 caracteres por palavra. Opções que combinam um número separado e texto, como datas, têm limite de nove caracteres. A análise inclui notas em Recall e ignora as que já têm tags de layout.

![Sugestões com botões por grupo e o layout padrão de cada tipo de nota](/screenshots/addon-suggest-layouts.png)

O menu de contexto também oferece **Suggest layouts…** para analisar as notas selecionadas e sugerir layouts binário, de uma ou duas colunas e tamanho das opções. **Convert to Material…** converte notas padrão ou Cloze selecionadas e permite conferir como os cartões serão associados aos modelos Material.

Na lista de baralhos, o menu de opções oferece **Recall mode → Enable, Disable** ou **Reset to default**. A operação inclui as notas compatíveis dos subbaralhos, ignora outros tipos de nota e pede confirmação da quantidade afetada.

## Converter notas existentes

No **Browse**, selecione notas de um único tipo padrão ou Cloze e escolha **Convert to Material…**. Escolha um estilo e use **Preview cards…** para conferir a frente e o verso de cada cartão. Confira o mapeamento de campos e cartões em **Change Note Type** antes de confirmar. Os cartões mapeados para seus equivalentes mantêm o histórico de revisão.

Os tipos Basic padrão usam os modelos Material Basic, incluindo o cartão invertido quando houver. Os demais tipos padrão aparecem como **Custom** em **Tools → Material Notes…**. O Material reconstrói cada cartão com o layout Basic e mantém a ordem dos campos de cada lado do modelo original. O verso mostra a frente acima dos campos de resposta. Recrie layouts, estilos ou scripts personalizados no editor **Cards…** do Anki. Consulte o [guia de estilos e classes do Material](/pt/card-styling).

**Cloze** mantém os campos e os grupos de lacunas originais. Em **Preview cards…**, escolha um grupo como `c1` ou `c2` para conferir a lacuna e a resposta revelada com o estilo Material.

Ative **Dynamic styles (advanced)** para aplicar a aparência escolhida por meio de etiquetas. Ao confirmar, elas substituem as etiquetas de aparência Material já presentes nas notas selecionadas.

## Atualizar tipos de nota

Em **Tools → Material Notes…**, selecione um tipo de nota e clique em **Upgrade**. Quando houver vários tipos com atualizações pendentes, use **Upgrade all…** abaixo da lista para atualizá-los juntos.

**Upgrade CSS only** atualiza as folhas de estilo que têm atualizações disponíveis. Escolha **Upgrade templates and CSS** para instalar os novos recursos de Multiple Choice. Essa opção pode substituir HTML, JavaScript e CSS personalizados. As duas opções preservam o conteúdo e as tags. Depois de fechar o Material Notes, você pode desfazer toda a atualização no menu **Editar** do Anki.

Em **Settings… → Upgrades**, escolha uma preferência para cada tipo de nota. **Templates and CSS** é a opção padrão para Basic e Multiple Choice. **CSS only** preserva os modelos dos cartões e substitui a folha de estilo quando houver uma atualização de CSS. **Skip upgrades** exclui o tipo de **Upgrade all…**. Você ainda pode confirmar uma atualização individual com **Upgrade**.

Nos tipos Custom, as atualizações renovam o bloco de CSS do Material e preservam os modelos dos cartões e o restante da folha de estilo.

![Confirmação com as opções de atualizar apenas o CSS ou atualizar tudo](/screenshots/addon-upgrade.png)

[Experimentar a demonstração de múltipla escolha](/pt/demos/multiple-choice)
