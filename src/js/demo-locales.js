(function initializeDemoLocales() {
const dictionaries = {
    es: {
        Appearance: "Apariencia", "Card appearance": "Tema de la tarjeta", "Demo controls": "Controles de la demo", "Preview controls": "Controles de vista previa", Preview: "Vista previa", Example: "Ejemplo", "All demos": "Todas las demos", "All interactive demos": "Todas las demos", Light: "Claro", Dark: "Oscuro", "Show answer": "Mostrar respuesta",
        "Center answers": "Centrar respuestas", "Card palette": "Paleta de tarjetas", "Card finish": "Acabado de tarjeta", Default: "Predeterminada",
        Colors: "Colores", "Country palettes": "Paletas de países", Base: "Básico", Filled: "Relleno",
        Outlined: "Contorno", "All interactive demos": "Todas las demos", "Card setup": "Configuración de la tarjeta",
        Front: "Anverso", Back: "Reverso", Style: "Estilo", Fields: "Campos", "Use {{Tags}} instead of classes in templates": "Usar {{Tags}} en vez de clases en las plantillas",
        "Copy front": "Copiar anverso", "Copy back": "Copiar reverso", "Copy style": "Copiar estilo", "Copy HTML": "Copiar HTML",
        "Copy text": "Copiar texto", "Copy CSS": "Copiar CSS", "Download CSS": "Descargar CSS", "Copied!": "¡Copiado!",
        "Show Pronunciation": "Mostrar pronunciación", "Show Variants": "Mostrar variantes", "Show Translation": "Mostrar traducción",
        "Basic question and answer": "Pregunta y respuesta", "Vocabulary with hints": "Vocabulario con pistas",
        "Emoji and pills": "Emojis y etiquetas", "Symbols and characters": "Símbolos y caracteres",
        "Audio below the prompt": "Audio debajo de la pregunta", "Audio beside the prompt": "Audio junto a la pregunta",
        "Image-only prompt": "Pregunta con imagen", "Image and text prompt": "Imagen y texto", "Grammar and usage": "Gramática y uso",
        "Multiple Choice — Single": "Opción múltiple — Una respuesta", "Multiple Choice — Multiple": "Opción múltiple — Varias respuestas",
        "A centered question on the front and a short answer on the back. Use it to recall facts or definitions.": "Una pregunta centrada en el anverso y una respuesta breve en el reverso. Úsala para recordar datos o definiciones.",
        "A Greek word with a pronunciation hint on the front, plus a cover image, audio control and plural hint on the back. Use it to learn vocabulary with its different forms.": "Una palabra griega con guía de pronunciación, imagen, audio y pista del plural. Aprende vocabulario y sus distintas formas.",
        "The emoji class adds a visual cue, and pill groups related words. Use it to build vocabulary around a topic.": "La clase emoji añade una pista visual y pill agrupa palabras relacionadas. Aprende vocabulario por temas.",
        "The symbol class enlarges the characters, and subheader shows the reading underneath. Use it to learn kanji, letters or other symbols.": "La clase symbol amplía los caracteres y subheader muestra su lectura. Aprende kanji, letras y otros símbolos.",
        "Choose one answer with a radio button, then use Show Answer to see which options were right or wrong.": "Elige una respuesta con el botón circular y pulsa Mostrar respuesta para ver los aciertos y errores.",
        "Choose your answers, then use Show Answer to see correct, incorrect, and missed choices.": "Elige tus respuestas y pulsa Mostrar respuesta para ver aciertos, errores y respuestas omitidas.",
        "Preset default settings": "Ajustes predeterminados", "Number of options": "Número de opciones",
        "Shuffle by default": "Mezclar por defecto", "Keep listed order": "Mantener el orden", "Shuffle answers": "Mezclar respuestas",
        "Option labels": "Rótulos de opciones", "Answer feedback": "Comentarios de respuesta", "Feedback palette": "Paleta de comentarios",
        "Option layout": "Disposición de opciones", "Feedback symbols": "Símbolos de respuesta", "1 column": "1 columna", "2 columns": "2 columnas",
        "Correct answers and wrong selections": "Respuestas correctas y selecciones incorrectas", "All correct and incorrect options": "Todas las opciones correctas e incorrectas",
        Decks: "Mazos", Add: "Añadir", Browse: "Explorar", Stats: "Estadísticas", Sync: "Sincronizar", "Show Answer": "Mostrar respuesta",
        Again: "Otra vez", Hard: "Difícil", Good: "Bien", Easy: "Fácil",
        "Missed correct answers and wrong selections": "Aciertos omitidos y selecciones incorrectas", "Green / red": "Verde / rojo", "Blue / orange": "Azul / naranja", Monochrome: "Monocromática",
        None: "Ninguno", "Letters (A, B, C)": "Letras (A, B, C)", "Numbers (1, 2, 3)": "Números (1, 2, 3)",
        "Arabic-Indic numerals (١، ٢، ٣)": "Números arábigo-índicos (١، ٢، ٣)", "Roman numerals (i, ii, iii)": "Números romanos (i, ii, iii)",
        "Greek letters (α, β, γ)": "Letras griegas (α, β, γ)", "Georgian numerals": "Números georgianos", "Armenian numerals": "Números armenios",
        "Chinese, traditional informal (一、二、三)": "Números chinos tradicionales (一、二、三)", Hebrew: "Hebreo", Japanese: "Japonés",
        Inverted: "Invertida", Blue: "Azul", Purple: "Morado", Pink: "Rosa", Teal: "Verde azulado", Green: "Verde", Orange: "Naranja", Indigo: "Índigo", Lime: "Lima", Red: "Rojo", Brazil: "Brasil", France: "Francia", Germany: "Alemania", Greece: "Grecia", Italy: "Italia", Japan: "Japón", Mexico: "México", "United Kingdom": "Reino Unido", USA: "Estados Unidos", Water: "Agua", "✓ and ✕": "✓ y ✕", "Emoji 🥳 and 🤔": "Emojis 🥳 y 🤔", "Γεύμα (lunch)": "Γεύμα (almuerzo)", "Το δείπνο (dinner)": "Το δείπνο (cena)",
        "What is the rarest M&M color?": "¿Cuál es el color menos común de M&M?", Brown: "Marrón", "The breakfast": "El desayuno", "Related words": "Palabras relacionadas",
        "Horsetail plant": "Planta de cola de caballo", "Town": "Pueblo", "FIRST conditional": "Condicional tipo 1", Uses: "Usos",
        "If you study, you'll pass the exam": "Si estudias, aprobarás el examen", "A possible situation in the future. Predicting a likely result in the future (if the condition happens).": "Una situación posible en el futuro. Predice un resultado probable si se cumple la condición.",
        "Evolution and systematics": "Evolución y sistemática", "Explanation": "Explicación", "Source:": "Fuente:", "Solar system quiz · Question 1": "Cuestionario del sistema solar · Pregunta 1", "Solar system quiz · Question 4": "Cuestionario del sistema solar · Pregunta 4",
        "Which planet is known as the Red Planet?": "¿Qué planeta se conoce como el planeta rojo?", "Which planets in our solar system are classified as ice giants?": "¿Qué planetas del sistema solar se clasifican como gigantes helados?", "Uranus and Neptune are ice giants. Jupiter and Saturn are gas giants.": "Urano y Neptuno son gigantes helados. Júpiter y Saturno son gigantes gaseosos.", "Iron minerals on Mars' surface give it a reddish appearance.": "Los minerales de hierro de la superficie de Marte le dan un aspecto rojizo.",
        "Kanji (漢字, pronounced [kaɲdʑi]) are the logographic Chinese characters taken from the Chinese script, and used in the writing of Japanese.": "Los kanji (漢字, pronunciados [kaɲdʑi]) son caracteres logográficos chinos tomados de la escritura china y usados en la escritura japonesa.",
        "Si estudias, aprobarás el examen.": "Si estudias, aprobarás el examen.", "Plural:": "Plural:",
        Correct: "Correcta", Incorrect: "Incorrecta",
        "See the full guide to per-note setting tags": "Ver la guía completa de etiquetas por nota", "Build your own card": "Crea tu propia tarjeta",
        "Text blocks and headings": "Bloques de texto y encabezados", "Cover image": "Imagen de portada", Pills: "Etiquetas",
        "Horizontal and vertical layouts": "Diseños horizontales y verticales", "Large symbols and emoji": "Símbolos grandes y emojis",
        "Copy and paste the HTML for this field into Anki.": "Copia y pega en Anki el HTML de este campo.",
    },
    pt: {
        Appearance: "Aparência", "Card appearance": "Tema do cartão", "Demo controls": "Controles da demonstração", "Preview controls": "Controles de pré-visualização", Preview: "Pré-visualização", Example: "Exemplo", "All demos": "Todas as demonstrações", "All interactive demos": "Todas as demonstrações", Light: "Claro", Dark: "Escuro", "Show answer": "Mostrar resposta",
        "Center answers": "Centralizar respostas", "Card palette": "Paleta dos cartões", "Card finish": "Acabamento do cartão", Default: "Padrão",
        Colors: "Cores", "Country palettes": "Paletas de países", Base: "Base", Filled: "Preenchido",
        Outlined: "Contornado", "All interactive demos": "Todas as demonstrações", "Card setup": "Configuração do cartão",
        Front: "Frente", Back: "Verso", Style: "Estilo", Fields: "Campos", "Use {{Tags}} instead of classes in templates": "Usar {{Tags}} no lugar de classes nos modelos",
        "Copy front": "Copiar frente", "Copy back": "Copiar verso", "Copy style": "Copiar estilo", "Copy HTML": "Copiar HTML",
        "Copy text": "Copiar texto", "Copy CSS": "Copiar CSS", "Download CSS": "Baixar CSS", "Copied!": "Copiado!",
        "Show Pronunciation": "Mostrar pronúncia", "Show Variants": "Mostrar variantes", "Show Translation": "Mostrar tradução",
        "Basic question and answer": "Pergunta e resposta", "Vocabulary with hints": "Vocabulário com dicas",
        "Emoji and pills": "Emojis e etiquetas", "Symbols and characters": "Símbolos e caracteres",
        "Audio below the prompt": "Áudio abaixo da pergunta", "Audio beside the prompt": "Áudio ao lado da pergunta",
        "Image-only prompt": "Pergunta com imagem", "Image and text prompt": "Imagem e texto", "Grammar and usage": "Gramática e uso",
        "Multiple Choice — Single": "Múltipla escolha — Uma resposta", "Multiple Choice — Multiple": "Múltipla escolha — Várias respostas",
        "A centered question on the front and a short answer on the back. Use it to recall facts or definitions.": "Uma pergunta centralizada na frente e uma resposta curta no verso. Use para memorizar fatos ou definições.",
        "A Greek word with a pronunciation hint on the front, plus a cover image, audio control and plural hint on the back. Use it to learn vocabulary with its different forms.": "Uma palavra grega com dica de pronúncia, imagem, áudio e indicação do plural. Aprenda vocabulário e suas formas.",
        "The emoji class adds a visual cue, and pill groups related words. Use it to build vocabulary around a topic.": "A classe emoji adiciona uma pista visual e pill agrupa palavras relacionadas. Aprenda vocabulário por tema.",
        "The symbol class enlarges the characters, and subheader shows the reading underneath. Use it to learn kanji, letters or other symbols.": "A classe symbol amplia os caracteres e subheader exibe a leitura. Aprenda kanji, letras e outros símbolos.",
        "Choose one answer with a radio button, then use Show Answer to see which options were right or wrong.": "Escolha uma resposta e clique em Mostrar resposta para ver os acertos e erros.",
        "Choose your answers, then use Show Answer to see correct, incorrect, and missed choices.": "Escolha suas respostas e clique em Mostrar resposta para conferir acertos, erros e respostas não selecionadas.",
        "Preset default settings": "Configurações padrão", "Number of options": "Número de opções",
        "Shuffle by default": "Embaralhar por padrão", "Keep listed order": "Manter a ordem", "Shuffle answers": "Embaralhar respostas",
        "Option labels": "Rótulos das opções", "Answer feedback": "Feedback das respostas", "Feedback palette": "Paleta de feedback",
        "Option layout": "Layout das opções", "Feedback symbols": "Símbolos de feedback", "1 column": "1 coluna", "2 columns": "2 colunas",
        "Correct answers and wrong selections": "Respostas corretas e escolhas incorretas", "All correct and incorrect options": "Todas as opções corretas e incorretas",
        Decks: "Baralhos", Add: "Adicionar", Browse: "Navegar", Stats: "Estatísticas", Sync: "Sincronizar", "Show Answer": "Mostrar resposta",
        Again: "Novamente", Hard: "Difícil", Good: "Bom", Easy: "Fácil",
        "Missed correct answers and wrong selections": "Respostas corretas não escolhidas e escolhas incorretas", "Green / red": "Verde / vermelho", "Blue / orange": "Azul / laranja", Monochrome: "Monocromática",
        None: "Nenhum", "Letters (A, B, C)": "Letras (A, B, C)", "Numbers (1, 2, 3)": "Números (1, 2, 3)",
        "Arabic-Indic numerals (١، ٢، ٣)": "Numerais arábico-índicos (١، ٢، ٣)", "Roman numerals (i, ii, iii)": "Numerais romanos (i, ii, iii)",
        "Greek letters (α, β, γ)": "Letras gregas (α, β, γ)", "Georgian numerals": "Numerais georgianos", "Armenian numerals": "Numerais armênios",
        "Chinese, traditional informal (一、二、三)": "Numerais chineses tradicionais (一、二、三)", Hebrew: "Hebraico", Japanese: "Japonês",
        Inverted: "Invertida", Blue: "Azul", Purple: "Roxo", Pink: "Rosa", Teal: "Verde-azulado", Green: "Verde", Orange: "Laranja", Indigo: "Índigo", Lime: "Verde-limão", Red: "Vermelho", Brazil: "Brasil", France: "França", Germany: "Alemanha", Greece: "Grécia", Italy: "Itália", Japan: "Japão", Mexico: "México", "United Kingdom": "Reino Unido", USA: "EUA", Water: "Água", "✓ and ✕": "✓ e ✕", "Emoji 🥳 and 🤔": "Emojis 🥳 e 🤔", "Γεύμα (lunch)": "Γεύμα (almoço)", "Το δείπνο (dinner)": "Το δείπνο (jantar)",
        "What is the rarest M&M color?": "Qual é a cor mais rara de M&M?", Brown: "Marrom", "The breakfast": "O café da manhã", "Related words": "Palavras relacionadas",
        "Horsetail plant": "Planta cavalinha", "Town": "Cidade", "FIRST conditional": "Condicional tipo 1", Uses: "Usos",
        "If you study, you'll pass the exam": "Se você estudar, vai passar na prova", "A possible situation in the future. Predicting a likely result in the future (if the condition happens).": "Uma situação possível no futuro. Prevê um resultado provável se a condição acontecer.",
        "Evolution and systematics": "Evolução e sistemática", "Explanation": "Explicação", "Source:": "Fonte:", "Solar system quiz · Question 1": "Questionário do sistema solar · Pergunta 1", "Solar system quiz · Question 4": "Questionário do sistema solar · Pergunta 4",
        "Which planet is known as the Red Planet?": "Qual planeta é conhecido como o Planeta Vermelho?", "Which planets in our solar system are classified as ice giants?": "Quais planetas do Sistema Solar são classificados como gigantes de gelo?", "Uranus and Neptune are ice giants. Jupiter and Saturn are gas giants.": "Urano e Netuno são gigantes de gelo. Júpiter e Saturno são gigantes gasosos.", "Iron minerals on Mars' surface give it a reddish appearance.": "Os minerais de ferro na superfície de Marte dão a ele uma aparência avermelhada.",
        "Kanji (漢字, pronounced [kaɲdʑi]) are the logographic Chinese characters taken from the Chinese script, and used in the writing of Japanese.": "Kanji (漢字, pronunciado [kaɲdʑi]) são caracteres logográficos chineses incorporados à escrita japonesa.",
        "Si estudias, aprobarás el examen.": "Se você estudar, vai passar na prova.", "Plural:": "Plural:",
        Correct: "Correta", Incorrect: "Incorreta",
        "See the full guide to per-note setting tags": "Ver o guia completo de tags por nota", "Build your own card": "Crie seu próprio cartão",
        "Text blocks and headings": "Blocos de texto e títulos", "Cover image": "Imagem de capa", Pills: "Etiquetas",
        "Horizontal and vertical layouts": "Layouts horizontais e verticais", "Large symbols and emoji": "Símbolos grandes e emojis",
    },
    fr: {
        Appearance: "Apparence", "Card appearance": "Thème de la carte", "Demo controls": "Commandes de la démo", "Preview controls": "Commandes de prévisualisation", Preview: "Aperçu", Example: "Exemple", "All demos": "Toutes les démos", "All interactive demos": "Toutes les démos", Light: "Clair", Dark: "Sombre", "Show answer": "Afficher la réponse",
        "Center answers": "Centrer les réponses", "Card palette": "Palette de cartes", "Card finish": "Finition de la carte", Default: "Par défaut",
        Colors: "Couleurs", "Country palettes": "Palettes de pays", Base: "Base", Filled: "Plein",
        Outlined: "Contour", "All interactive demos": "Toutes les démos", "Card setup": "Configuration de la carte",
        Front: "Recto", Back: "Verso", Style: "Style", Fields: "Champs", "Use {{Tags}} instead of classes in templates": "Utiliser {{Tags}} au lieu des classes dans les modèles",
        "Copy front": "Copier le recto", "Copy back": "Copier le verso", "Copy style": "Copier le style", "Copy HTML": "Copier le HTML",
        "Copy text": "Copier le texte", "Copy CSS": "Copier le CSS", "Download CSS": "Télécharger le CSS", "Copied!": "Copié !",
        "Show Pronunciation": "Afficher la prononciation", "Show Variants": "Afficher les variantes", "Show Translation": "Afficher la traduction",
        "Basic question and answer": "Question et réponse", "Vocabulary with hints": "Vocabulaire avec indices",
        "Emoji and pills": "Émojis et pastilles", "Symbols and characters": "Symboles et caractères",
        "Audio below the prompt": "Audio sous la question", "Audio beside the prompt": "Audio à côté de la question",
        "Image-only prompt": "Question avec image", "Image and text prompt": "Image et texte", "Grammar and usage": "Grammaire et usage",
        "Multiple Choice — Single": "Choix multiple — Une réponse", "Multiple Choice — Multiple": "Choix multiple — Plusieurs réponses",
        "A centered question on the front and a short answer on the back. Use it to recall facts or definitions.": "Une question centrée au recto et une réponse courte au verso. Pour mémoriser des faits ou des définitions.",
        "A Greek word with a pronunciation hint on the front, plus a cover image, audio control and plural hint on the back. Use it to learn vocabulary with its different forms.": "Un mot grec avec aide à la prononciation, image, audio et indication du pluriel. Apprenez le vocabulaire et ses formes.",
        "The emoji class adds a visual cue, and pill groups related words. Use it to build vocabulary around a topic.": "La classe emoji ajoute un repère visuel et pill regroupe les mots associés. Apprenez le vocabulaire par thème.",
        "The symbol class enlarges the characters, and subheader shows the reading underneath. Use it to learn kanji, letters or other symbols.": "La classe symbol agrandit les caractères et subheader affiche leur lecture. Apprenez les kanji, les lettres et autres symboles.",
        "Choose one answer with a radio button, then use Show Answer to see which options were right or wrong.": "Choisissez une réponse, puis cliquez sur Afficher la réponse pour voir les bonnes et mauvaises réponses.",
        "Choose your answers, then use Show Answer to see correct, incorrect, and missed choices.": "Choisissez vos réponses, puis affichez la correction pour voir les bonnes réponses, erreurs et oublis.",
        "Preset default settings": "Réglages par défaut", "Number of options": "Nombre d’options",
        "Shuffle by default": "Mélanger par défaut", "Keep listed order": "Conserver l’ordre", "Shuffle answers": "Mélanger les réponses",
        "Option labels": "Libellés des options", "Answer feedback": "Retour sur les réponses", "Feedback palette": "Palette de retour",
        "Option layout": "Disposition des options", "Feedback symbols": "Symboles de retour", "1 column": "1 colonne", "2 columns": "2 colonnes",
        "Correct answers and wrong selections": "Bonnes réponses et choix incorrects", "All correct and incorrect options": "Toutes les options correctes et incorrectes",
        Decks: "Paquets", Add: "Ajouter", Browse: "Parcourir", Stats: "Statistiques", Sync: "Synchroniser", "Show Answer": "Afficher la réponse",
        Again: "Encore", Hard: "Difficile", Good: "Bien", Easy: "Facile",
        "Missed correct answers and wrong selections": "Bonnes réponses oubliées et choix incorrects", "Green / red": "Vert / rouge", "Blue / orange": "Bleu / orange", Monochrome: "Monochrome",
        None: "Aucun", "Letters (A, B, C)": "Lettres (A, B, C)", "Numbers (1, 2, 3)": "Nombres (1, 2, 3)",
        "Arabic-Indic numerals (١، ٢، ٣)": "Chiffres arabo-indiens (١، ٢، ٣)", "Roman numerals (i, ii, iii)": "Chiffres romains (i, ii, iii)",
        "Greek letters (α, β, γ)": "Lettres grecques (α, β, γ)", "Georgian numerals": "Chiffres géorgiens", "Armenian numerals": "Chiffres arméniens",
        "Chinese, traditional informal (一、二、三)": "Chiffres chinois traditionnels (一、二、三)", Hebrew: "Hébreu", Japanese: "Japonais",
        Inverted: "Inversée", Blue: "Bleu", Purple: "Violet", Pink: "Rose", Teal: "Sarcelle", Green: "Vert", Orange: "Orange", Indigo: "Indigo", Lime: "Citron vert", Red: "Rouge", Brazil: "Brésil", Germany: "Allemagne", Greece: "Grèce", Italy: "Italie", Japan: "Japon", Mexico: "Mexique", "United Kingdom": "Royaume-Uni", USA: "États-Unis", Water: "Eau", "✓ and ✕": "✓ et ✕", "Emoji 🥳 and 🤔": "Émojis 🥳 et 🤔", "Γεύμα (lunch)": "Γεύμα (déjeuner)", "Το δείπνο (dinner)": "Το δείπνο (dîner)",
        "What is the rarest M&M color?": "Quelle est la couleur de M&M la plus rare ?", Brown: "Marron", "The breakfast": "Le petit-déjeuner", "Related words": "Mots associés",
        "Horsetail plant": "Prêle des champs", "Town": "Ville", "FIRST conditional": "Conditionnel de type 1", Uses: "Usages",
        "If you study, you'll pass the exam": "Si tu étudies, tu réussiras l’examen", "A possible situation in the future. Predicting a likely result in the future (if the condition happens).": "Une situation possible dans le futur. Prévoir un résultat probable si la condition se réalise.",
        "Evolution and systematics": "Évolution et systématique", "Explanation": "Explication", "Source:": "Source :", "Solar system quiz · Question 1": "Quiz du système solaire · Question 1", "Solar system quiz · Question 4": "Quiz du système solaire · Question 4",
        "Which planet is known as the Red Planet?": "Quelle planète est surnommée la planète rouge ?", "Which planets in our solar system are classified as ice giants?": "Quelles planètes du système solaire sont des géantes de glace ?", "Uranus and Neptune are ice giants. Jupiter and Saturn are gas giants.": "Uranus et Neptune sont des géantes de glace. Jupiter et Saturne sont des géantes gazeuses.", "Iron minerals on Mars' surface give it a reddish appearance.": "Les minéraux de fer à la surface de Mars lui donnent une couleur rougeâtre.",
        "Kanji (漢字, pronounced [kaɲdʑi]) are the logographic Chinese characters taken from the Chinese script, and used in the writing of Japanese.": "Les kanji (漢字, prononcés [kaɲdʑi]) sont des caractères logographiques chinois utilisés dans l’écriture japonaise.",
        "Si estudias, aprobarás el examen.": "Si tu étudies, tu réussiras l’examen.", "Plural:": "Pluriel :",
        Correct: "Correcte", Incorrect: "Incorrecte",
        "See the full guide to per-note setting tags": "Voir le guide complet des tags par note", "Build your own card": "Créez votre carte",
        "Text blocks and headings": "Blocs de texte et titres", "Cover image": "Image de couverture", Pills: "Pastilles",
        "Horizontal and vertical layouts": "Dispositions horizontales et verticales", "Large symbols and emoji": "Grands symboles et émojis",
    },
}

const page = document.querySelector(".demo-page");
const locale = page?.dataset.locale;
const dictionary = dictionaries[locale];
if (dictionary) {
    const reverse = new Map(Object.entries(dictionary).map(([english, translated]) => [translated, translated]));
    const translateText = node => {
        if (node.parentElement?.closest("pre, code, script, style")) return;
        const leading = node.nodeValue.match(/^\s*/)?.[0] || "";
        const trailing = node.nodeValue.match(/\s*$/)?.[0] || "";
        const source = node.nodeValue.trim().replace(/\s+/g, " ");
        const translated = dictionary[source];
        if (translated && !reverse.has(source)) node.nodeValue = leading + translated + trailing;
    };
    const translateAttributes = root => {
        root.querySelectorAll("[aria-label], [title], [label], option").forEach(element => {
            for (const attribute of ["aria-label", "title", "label"]) {
                const value = element.getAttribute(attribute);
                if (dictionary[value] && !reverse.has(value)) element.setAttribute(attribute, dictionary[value]);
            }
            if (element.tagName === "OPTION" && dictionary[element.textContent.trim()]) {
                element.textContent = dictionary[element.textContent.trim()];
            }
        });
    };
    const translateTree = root => {
        const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
        while (walker.nextNode()) translateText(walker.currentNode);
        translateAttributes(root);
    };
    translateTree(page);
    page.translateDemoTree = translateTree;
    new MutationObserver(records => {
        for (const record of records) {
            if (record.type === "characterData") translateText(record.target);
            record.addedNodes.forEach(node => {
                if (node.nodeType === Node.TEXT_NODE) translateText(node);
                else if (node.nodeType === Node.ELEMENT_NODE) translateTree(node);
            });
        }
    }).observe(page, { subtree: true, childList: true, characterData: true });
}
})();
