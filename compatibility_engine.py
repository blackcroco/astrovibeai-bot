import hashlib
import random

SIGN_DATA = {
    "♈ Bélier": {"name": {"fr": "Bélier", "en": "Aries", "es": "Aries", "ar": "الحمل", "ru": "Овен"}, "emoji": "♈", "element": "Feu", "quality": "Cardinal"},
    "♉ Taureau": {"name": {"fr": "Taureau", "en": "Taurus", "es": "Tauro", "ar": "الثور", "ru": "Телец"}, "emoji": "♉", "element": "Terre", "quality": "Fixe"},
    "♊ Gémeaux": {"name": {"fr": "Gémeaux", "en": "Gemini", "es": "Géminis", "ar": "الجوزاء", "ru": "Близнецы"}, "emoji": "♊", "element": "Air", "quality": "Mutable"},
    "♋ Cancer": {"name": {"fr": "Cancer", "en": "Cancer", "es": "Cáncer", "ar": "السرطان", "ru": "Рак"}, "emoji": "♋", "element": "Eau", "quality": "Cardinal"},
    "♌ Lion": {"name": {"fr": "Lion", "en": "Leo", "es": "Leo", "ar": "الأسد", "ru": "Лев"}, "emoji": "♌", "element": "Feu", "quality": "Fixe"},
    "♍ Vierge": {"name": {"fr": "Vierge", "en": "Virgo", "es": "Virgo", "ar": "العذراء", "ru": "Дева"}, "emoji": "♍", "element": "Terre", "quality": "Mutable"},
    "♎ Balance": {"name": {"fr": "Balance", "en": "Libra", "es": "Libra", "ar": "الميزان", "ru": "Весы"}, "emoji": "♎", "element": "Air", "quality": "Cardinal"},
    "♏ Scorpion": {"name": {"fr": "Scorpion", "en": "Scorpio", "es": "Escorpio", "ar": "العقرب", "ru": "Скорпион"}, "emoji": "♏", "element": "Eau", "quality": "Fixe"},
    "♐ Sagittaire": {"name": {"fr": "Sagittaire", "en": "Sagittarius", "es": "Sagitario", "ar": "القوس", "ru": "Стрелец"}, "emoji": "♐", "element": "Feu", "quality": "Mutable"},
    "♑ Capricorne": {"name": {"fr": "Capricorne", "en": "Capricorn", "es": "Capricornio", "ar": "الجدي", "ru": "Козерог"}, "emoji": "♑", "element": "Terre", "quality": "Cardinal"},
    "♒ Verseau": {"name": {"fr": "Verseau", "en": "Aquarius", "es": "Acuario", "ar": "الدلو", "ru": "Водолей"}, "emoji": "♒", "element": "Air", "quality": "Fixe"},
    "♓ Poissons": {"name": {"fr": "Poissons", "en": "Pisces", "es": "Piscis", "ar": "الحوت", "ru": "Рыбы"}, "emoji": "♓", "element": "Eau", "quality": "Mutable"}
}

TEXTS = {
    "fr": {
        "element_relations": {
            frozenset(["Feu", "Air"]): {"base": 82, "dynamic": "Cette association réunit l’élan et les idées. Le premier mouvement inspire le second, tandis que la communication nourrit l’enthousiasme du duo.", "strength": "La spontanéité, la curiosité et la capacité à créer ensemble constituent les principales forces de cette relation.", "challenge": "Le rythme peut toutefois devenir irrégulier. Le couple doit veiller à transformer les projets et les promesses en actions concrètes."},
            frozenset(["Terre", "Eau"]): {"base": 84, "dynamic": "Cette association combine sécurité et sensibilité. La Terre apporte une structure rassurante, tandis que l’Eau enrichit la relation par son intuition et sa profondeur.", "strength": "La loyauté, l’écoute et le désir de construire progressivement peuvent créer un lien solide et protecteur.", "challenge": "La prudence peut parfois ralentir les échanges. Il est important d’exprimer les émotions avant qu’elles ne deviennent trop lourdes."},
            frozenset(["Feu", "Eau"]): {"base": 64, "dynamic": "Cette relation réunit intensité et sensibilité. L’attirance peut être forte, mais les réactions émotionnelles ne suivent pas toujours le même rythme.", "strength": "Le Feu encourage l’action tandis que l’Eau développe l’intuition. Ensemble, ces signes peuvent apprendre à conjuguer courage et profondeur.", "challenge": "Les paroles trop directes peuvent heurter la sensibilité, tandis que les silences peuvent déstabiliser le partenaire le plus spontané."},
            frozenset(["Terre", "Air"]): {"base": 66, "dynamic": "Cette association confronte le besoin de concret au désir de liberté intellectuelle. Elle peut devenir enrichissante lorsque chacun respecte la manière de penser de l’autre.", "strength": "L’Air apporte des perspectives nouvelles et la Terre aide à donner une forme durable aux idées.", "challenge": "L’un peut trouver l’autre trop prudent, tandis que l’autre peut percevoir un manque de constance. Des attentes clairement exprimées sont essentielles."},
            frozenset(["Feu", "Terre"]): {"base": 71, "dynamic": "L’ambition du Feu rencontre ici le réalisme de la Terre. Cette combinaison peut être très productive lorsqu’elle évite la compétition et les jugements trop rapides.", "strength": "L’un apporte l’impulsion, l’autre la méthode. Ensemble, ils peuvent transformer une inspiration en projet concret.", "challenge": "Le rythme représente le principal défi. Le Feu veut avancer vite, alors que la Terre préfère vérifier la solidité de chaque étape."},
            frozenset(["Air", "Eau"]): {"base": 69, "dynamic": "Cette relation associe réflexion et ressenti. L’Air cherche à comprendre par les mots, tandis que l’Eau interprète d’abord par l’intuition.", "strength": "La compréhension peut devenir très fine lorsque les idées et les émotions sont partagées sans jugement.", "challenge": "Le risque principal est de parler sans vraiment ressentir, ou de ressentir sans parvenir à expliquer. La patience facilite le dialogue."}
        },
        "same_element": {
            "Feu": {"base": 80, "dynamic": "Deux tempéraments passionnés se rencontrent. L’enthousiasme, l’audace et le désir de vivre pleinement peuvent créer une relation intense.", "strength": "La motivation et l’admiration mutuelle nourrissent naturellement le lien.", "challenge": "Les ego et l’impatience peuvent provoquer des affrontements. Il faut apprendre à partager l’espace et les initiatives."},
            "Terre": {"base": 86, "dynamic": "Cette relation repose sur la stabilité, la confiance et le désir de construire quelque chose de durable.", "strength": "La fidélité, le réalisme et la constance offrent une base très rassurante.", "challenge": "La routine peut prendre trop de place. Le duo gagne à introduire régulièrement de la nouveauté et de la spontanéité."},
            "Air": {"base": 81, "dynamic": "Les idées circulent facilement et la relation se nourrit de discussions, de découvertes et d’une grande liberté intellectuelle.", "strength": "La communication, l’humour et la curiosité créent une vraie complicité.", "challenge": "Le lien peut parfois rester trop cérébral. Les émotions doivent aussi trouver une place claire dans la relation."},
            "Eau": {"base": 85, "dynamic": "La connexion émotionnelle peut être profonde, intuitive et protectrice. Chacun perçoit facilement les nuances de l’autre.", "strength": "L’empathie et la tendresse favorisent un sentiment de compréhension rare.", "challenge": "Une grande sensibilité peut amplifier les non-dits. Les limites et les besoins personnels doivent rester clairement exprimés."}
        },
        "quality": {
            "Cardinal": "Les deux partenaires aiment initier et orienter les situations. La relation avance vite, mais les décisions doivent rester partagées.",
            "Fixe": "Les deux partenaires recherchent la loyauté et la continuité. Cette solidité est précieuse, à condition de ne pas transformer la détermination en rigidité.",
            "Mutable": "Les deux partenaires savent s’adapter et évoluer. La relation reste vivante, mais elle gagne à s’appuyer sur quelques repères stables."
        },
        "advice": ["Exprimez vos attentes avant qu’elles ne deviennent des frustrations. La transparence renforce cette relation.", "Préservez les qualités qui vous différencient au lieu de chercher à fonctionner exactement de la même manière.", "Créez des projets communs tout en conservant un espace personnel. Cet équilibre nourrit la complicité.", "Pendant un désaccord, cherchez d’abord à comprendre le besoin caché derrière la réaction de l’autre.", "Les petites attentions régulières auront davantage d’effet que les promesses spectaculaires mais occasionnelles.", "Votre relation se renforce lorsque chacun peut parler sans craindre d’être immédiatement jugé ou corrigé."],
        "verdict": {
            "high": "Une compatibilité naturellement forte, avec un potentiel de complicité et de construction durable.",
            "mid_high": "Une belle compatibilité qui peut s’épanouir grâce à une communication sincère et régulière.",
            "mid": "Une relation complémentaire qui demande quelques ajustements, mais qui peut devenir très enrichissante.",
            "low": "Une relation contrastée qui peut fonctionner lorsque les différences sont comprises plutôt que combattues."
        },
        "mix_quality": "Le tempérament {q1} du {s1} rencontre le rythme {q2} du {s2}. Cette différence peut devenir complémentaire si chacun respecte la façon d’avancer de l’autre.",
        "title": "🌌 ASTROVIBE • COMPATIBILITÉ",
        "overall": "💞 COMPATIBILITÉ GLOBALE :",
        "attraction": "❤️ Attraction :",
        "communication": "💬 Communication :",
        "passion": "🔥 Passion :",
        "stability": "🤝 Stabilité :",
        "emotional": "🌙 Connexion émotionnelle :",
        "dynamic": "✨ VOTRE DYNAMIQUE",
        "strength": "💖 VOS FORCES",
        "challenge": "⚡ VOS DÉFIS",
        "rhythm": "🔭 VOTRE RYTHME RELATIONNEL",
        "advice_title": "🌙 CONSEIL ASTROVIBE",
        "footer": "Contenu de divertissement et de réflexion personnelle."
    },
    "en": {
        "element_relations": {
            frozenset(["Feu", "Air"]): {"base": 82, "dynamic": "This association brings together drive and ideas. The first movement inspires the second, while communication fuels the duo's enthusiasm.", "strength": "Spontaneity, curiosity, and the ability to create together are the main strengths of this relationship.", "challenge": "The pace can sometimes become irregular. The couple must ensure projects and promises are turned into concrete actions."},
            frozenset(["Terre", "Eau"]): {"base": 84, "dynamic": "This association combines security and sensitivity. Earth provides reassuring structure, while Water enriches the relationship with intuition and depth.", "strength": "Loyalty, listening, and the desire to build gradually can create a solid and protective bond.", "challenge": "Caution can sometimes slow down exchanges. It is important to express emotions before they become too heavy."},
            frozenset(["Feu", "Eau"]): {"base": 64, "dynamic": "This relationship brings together intensity and sensitivity. Attraction can be strong, but emotional reactions do not always follow the same rhythm.", "strength": "Fire encourages action while Water develops intuition. Together, these signs can learn to combine courage and depth.", "challenge": "Words that are too direct can hurt sensitivity, while silences can destabilize the more spontaneous partner."},
            frozenset(["Terre", "Air"]): {"base": 66, "dynamic": "This association confronts the need for concrete reality with the desire for intellectual freedom. It can become enriching when each respects the other's way of thinking.", "strength": "Air brings new perspectives and Earth helps give lasting form to ideas.", "challenge": "One may find the other too cautious, while the other may perceive a lack of consistency. Clearly expressed expectations are essential."},
            frozenset(["Feu", "Terre"]): {"base": 71, "dynamic": "The ambition of Fire meets the realism of Earth here. This combination can be very productive when it avoids competition and hasty judgments.", "strength": "One brings the impulse, the other the method. Together, they can transform inspiration into a concrete project.", "challenge": "Pace is the main challenge. Fire wants to move fast, while Earth prefers to check the solidity of each step."},
            frozenset(["Air", "Eau"]): {"base": 69, "dynamic": "This relationship combines thought and feeling. Air seeks to understand through words, while Water interprets first through intuition.", "strength": "Understanding can become very fine when ideas and emotions are shared without judgment.", "challenge": "The main risk is to speak without really feeling, or to feel without being able to explain. Patience facilitates dialogue."}
        },
        "same_element": {
            "Feu": {"base": 80, "dynamic": "Two passionate temperaments meet. Enthusiasm, audacity, and the desire to live fully can create an intense relationship.", "strength": "Motivation and mutual admiration naturally nourish the bond.", "challenge": "Egos and impatience can cause clashes. You must learn to share space and initiatives."},
            "Terre": {"base": 86, "dynamic": "This relationship is based on stability, trust, and the desire to build something lasting.", "strength": "Loyalty, realism, and consistency offer a very reassuring foundation.", "challenge": "Routine can take up too much space. The duo benefits from regularly introducing novelty and spontaneity."},
            "Air": {"base": 81, "dynamic": "Ideas flow easily and the relationship is nourished by discussions, discoveries, and great intellectual freedom.", "strength": "Communication, humor, and curiosity create a real complicity.", "challenge": "The bond can sometimes remain too cerebral. Emotions must also find a clear place in the relationship."},
            "Eau": {"base": 85, "dynamic": "The emotional connection can be deep, intuitive, and protective. Each easily perceives the nuances of the other.", "strength": "Empathy and tenderness foster a rare feeling of understanding.", "challenge": "Great sensitivity can amplify unspoken things. Boundaries and personal needs must remain clearly expressed."}
        },
        "quality": {
            "Cardinal": "Both partners like to initiate and guide situations. The relationship moves fast, but decisions must remain shared.",
            "Fixe": "Both partners seek loyalty and continuity. This solidity is precious, provided determination does not turn into rigidity.",
            "Mutable": "Both partners know how to adapt and evolve. The relationship remains alive, but it benefits from relying on a few stable landmarks."
        },
        "advice": ["Express your expectations before they become frustrations. Transparency strengthens this relationship.", "Preserve the qualities that differentiate you instead of trying to function exactly the same way.", "Create common projects while keeping personal space. This balance nourishes complicity.", "During a disagreement, first seek to understand the hidden need behind the other's reaction.", "Small regular attentions will have more effect than spectacular but occasional promises.", "Your relationship is strengthened when everyone can speak without fear of being immediately judged or corrected."],
        "verdict": {
            "high": "A naturally strong compatibility, with potential for complicity and lasting construction.",
            "mid_high": "A beautiful compatibility that can flourish through sincere and regular communication.",
            "mid": "A complementary relationship that requires some adjustments but can become very enriching.",
            "low": "A contrasted relationship that can work when differences are understood rather than fought."
        },
        "mix_quality": "The {q1} temperament of {s1} meets the {q2} rhythm of {s2}. This difference can become complementary if each respects the other's way of moving forward.",
        "title": "🌌 ASTROVIBE • COMPATIBILITY",
        "overall": "💞 GLOBAL COMPATIBILITY:",
        "attraction": "❤️ Attraction:",
        "communication": "💬 Communication:",
        "passion": "🔥 Passion:",
        "stability": "🤝 Stability:",
        "emotional": "🌙 Emotional connection:",
        "dynamic": "✨ YOUR DYNAMIC",
        "strength": "💖 YOUR STRENGTHS",
        "challenge": "⚡ YOUR CHALLENGES",
        "rhythm": "🔭 YOUR RELATIONAL RHYTHM",
        "advice_title": "🌙 ASTROVIBE ADVICE",
        "footer": "Entertainment content and personal reflection."
    },
    "es": {
        "element_relations": {
            frozenset(["Feu", "Air"]): {"base": 82, "dynamic": "Esta asociación reúne impulso e ideas. El primer movimiento inspira al segundo, mientras que la comunicación alimenta el entusiasmo de la pareja.", "strength": "La espontaneidad, la curiosidad y la capacidad de crear juntos son las principales fuerzas de esta relación.", "challenge": "El ritmo puede volverse irregular. La pareja debe asegurarse de convertir los proyectos y las promesas en acciones concretas."},
            frozenset(["Terre", "Eau"]): {"base": 84, "dynamic": "Esta asociación combina seguridad y sensibilidad. La Tierra aporta una estructura tranquilizadora, mientras que el Agua enriquece la relación con su intuición y profundidad.", "strength": "La lealtad, la escucha y el deseo de construir gradualmente pueden crear un vínculo sólido y protector.", "challenge": "La cautela a veces puede frenar los intercambios. Es importante expresar las emociones antes de que se vuelvan demasiado pesadas."},
            frozenset(["Feu", "Eau"]): {"base": 64, "dynamic": "Esta relación reúne intensidad y sensibilidad. La atracción puede ser fuerte, pero las reacciones emocionales no siempre siguen el mismo ritmo.", "strength": "El Fuego fomenta la acción mientras que el Agua desarrolla la intuición. Juntos, estos signos pueden aprender a combinar coraje y profundidad.", "challenge": "Las palabras demasiado directas pueden herir la sensibilidad, mientras que los silencios pueden desestabilizar a la pareja más espontánea."},
            frozenset(["Terre", "Air"]): {"base": 66, "dynamic": "Esta asociación confronta la necesidad de lo concreto con el deseo de libertad intelectual. Puede volverse enriquecedora cuando cada uno respeta la forma de pensar del otro.", "strength": "El Aire aporta nuevas perspectivas y la Tierra ayuda a dar forma duradera a las ideas.", "challenge": "Uno puede encontrar al otro demasiado cauteloso, mientras que el otro puede percibir una falta de constancia. Las expectativas claramente expresadas son esenciales."},
            frozenset(["Feu", "Terre"]): {"base": 71, "dynamic": "La ambición del Fuego se encuentra aquí con el realismo de la Tierra. Esta combinación puede ser muy productiva cuando evita la competencia y los juicios apresurados.", "strength": "Uno aporta el impulso, el otro el método. Juntos, pueden transformar una inspiración en un proyecto concreto.", "challenge": "El ritmo representa el principal desafío. El Fuego quiere avanzar rápido, mientras que la Tierra prefiere verificar la solidez de cada paso."},
            frozenset(["Air", "Eau"]): {"base": 69, "dynamic": "Esta relación asocia reflexión y sentimiento. El Aire busca comprender a través de las palabras, mientras que el Agua interpreta primero a través de la intuición.", "strength": "La comprensión puede volverse muy fina cuando las ideas y las emociones se comparten sin juicio.", "challenge": "El riesgo principal es hablar sin sentir realmente, o sentir sin poder explicar. La paciencia facilita el diálogo."}
        },
        "same_element": {
            "Feu": {"base": 80, "dynamic": "Dos temperamentos apasionados se encuentran. El entusiasmo, la audacia y el deseo de vivir plenamente pueden crear una relación intensa.", "strength": "La motivación y la admiración mutua alimentan naturalmente el vínculo.", "challenge": "Los egos y la impaciencia pueden provocar enfrentamientos. Hay que aprender a compartir el espacio y las iniciativas."},
            "Terre": {"base": 86, "dynamic": "Esta relación se basa en la estabilidad, la confianza y el deseo de construir algo duradero.", "strength": "La lealtad, el realismo y la constancia ofrecen una base muy tranquilizadora.", "challenge": "La rutina puede ocupar demasiado espacio. La pareja gana al introducir regularmente novedad y espontaneidad."},
            "Air": {"base": 81, "dynamic": "Las ideas circulan fácilmente y la relación se nutre de discusiones, descubrimientos y una gran libertad intelectual.", "strength": "La comunicación, el humor y la curiosidad crean una verdadera complicidad.", "challenge": "El vínculo a veces puede permanecer demasiado cerebral. Las emociones también deben encontrar un lugar claro en la relación."},
            "Eau": {"base": 85, "dynamic": "La conexión emocional puede ser profunda, intuitiva y protectora. Cada uno percibe fácilmente los matices del otro.", "strength": "La empatía y la ternura favorecen un sentimiento de comprensión raro.", "challenge": "Una gran sensibilidad puede amplificar los no dichos. Los límites y las necesidades personales deben permanecer claramente expresados."}
        },
        "quality": {
            "Cardinal": "A ambos les gusta iniciar y orientar las situaciones. La relación avanza rápido, pero las decisiones deben seguir siendo compartidas.",
            "Fixe": "Ambos buscan lealtad y continuidad. Esta solidez es valiosa, siempre que la determinación no se convierta en rigidez.",
            "Mutable": "Ambos saben adaptarse y evolucionar. La relación sigue viva, pero se beneficia de apoyarse en algunos puntos de referencia estables."
        },
        "advice": ["Expresa tus expectativas antes de que se conviertan en frustraciones. La transparencia fortalece esta relación.", "Preserva las cualidades que te diferencian en lugar de intentar funcionar exactamente de la misma manera.", "Crea proyectos comunes manteniendo un espacio personal. Este equilibrio alimenta la complicidad.", "Durante un desacuerdo, busca primero comprender la necesidad oculta detrás de la reacción del otro.", "Las pequeñas atenciones regulares tendrán más efecto que las promesas espectaculares pero ocasionales.", "Tu relación se fortalece cuando cada uno puede hablar sin temor a ser juzgado o corregido de inmediato."],
        "verdict": {
            "high": "Una compatibilidad naturalmente fuerte, con potencial de complicidad y construcción duradera.",
            "mid_high": "Una bella compatibilidad que puede florecer gracias a una comunicación sincera y regular.",
            "mid": "Una relación complementaria que requiere algunos ajustes, pero que puede volverse muy enriquecedora.",
            "low": "Una relación contrastada que puede funcionar cuando las diferencias se comprenden en lugar de combatirse."
        },
        "mix_quality": "El temperamento {q1} de {s1} se encuentra con el ritmo {q2} de {s2}. Esta diferencia puede volverse complementaria si cada uno respeta la forma de avanzar del otro.",
        "title": "🌌 ASTROVIBE • COMPATIBILIDAD",
        "overall": "💞 COMPATIBILIDAD GLOBAL:",
        "attraction": "❤️ Atracción:",
        "communication": "💬 Comunicación:",
        "passion": "🔥 Pasión:",
        "stability": "🤝 Estabilidad:",
        "emotional": "🌙 Conexión emocional:",
        "dynamic": "✨ VUESTRA DINÁMICA",
        "strength": "💖 VUESTRAS FUERZAS",
        "challenge": "⚡ VUESTROS DESAFÍOS",
        "rhythm": "🔭 VUESTRO RITMO RELACIONAL",
        "advice_title": "🌙 CONSEJO ASTROVIBE",
        "footer": "Contenido de entretenimiento y reflexión personal."
    },
    "ar": {
        "element_relations": {
            frozenset(["Feu", "Air"]): {"base": 82, "dynamic": "هذا الارتباط يجمع بين الدافع والأفكار. الحركة الأولى تلهم الثانية، بينما يغذي التواصل حماس الثنائي.", "strength": "العفوية والفضول والقدرة على الإبداع معاً هي نقاط القوة الرئيسية في هذه العلاقة.", "challenge": "قد تصبح الوتيرة غير منتظمة في بعض الأحيان. يجب على الثنائي التأكد من تحويل المشاريع والوعود إلى أفعال ملموسة."},
            frozenset(["Terre", "Eau"]): {"base": 84, "dynamic": "هذا الارتباط يجمع بين الأمان والحساسية. توفر الأرض هيكلاً مطمئناً، بينما يثري الماء العلاقة بحدسه وعمقه.", "strength": "الولاء والاستماع والرغبة في البناء التدريجي يمكن أن تخلق رابطة قوية وواقية.", "challenge": "قد يؤدي الحذر في بعض الأحيان إلى إبطاء التبادلات. من المهم التعبير عن المشاعر قبل أن تصبح ثقيلة جداً."},
            frozenset(["Feu", "Eau"]): {"base": 64, "dynamic": "تجمع هذه العلاقة بين الشدة والحساسية. قد يكون الانجذاب قوياً، لكن ردود الفعل العاطفية لا تتبع دائماً نفس الإيقاع.", "strength": "تشجع النار على العمل بينما يطور الماء الحدس. معاً، يمكن لهذه العلامات أن تتعلم الجمع بين الشجاعة والعمق.", "challenge": "الكلمات المباشرة جداً يمكن أن تؤذي الحساسية، بينما يمكن للصمت أن يزعزع استقرار الشريك الأكثر عفوية."},
            frozenset(["Terre", "Air"]): {"base": 66, "dynamic": "يواجه هذا الارتباط الحاجة إلى الواقع الملموس مع الرغبة في الحرية الفكرية. يمكن أن يصبح غنياً عندما يحترم كل منهما طريقة تفكير الآخر.", "strength": "يجلب الهواء وجهات نظر جديدة وتساعد الأرض في إعطاء شكل دائم للأفكار.", "challenge": "قد يجد أحدهما الآخر شديد الحذر، بينما قد يرى الآخر نقصاً في الثبات. التوقعات المعبر عنها بوضوح ضرورية."},
            frozenset(["Feu", "Terre"]): {"base": 71, "dynamic": "يلتقي طموح النار هنا بواقعية الأرض. يمكن أن يكون هذا المزيج منتجاً للغاية عندما يتجنب المنافسة والأحكام المتسرعة.", "strength": "أحدهما يجلب الدافع والآخر يجلب المنهج. معاً، يمكنهما تحويل الإلهام إلى مشروع ملموس.", "challenge": "تمثل الوتيرة التحدي الرئيسي. تريد النار التقدم بسرعة، بينما تفضل الأرض التحقق من صلابة كل خطوة."},
            frozenset(["Air", "Eau"]): {"base": 69, "dynamic": "تربط هذه العلاقة بين الفكر والشعور. يسعى الهواء إلى الفهم من خلال الكلمات، بينما يفسر الماء أولاً من خلال الحدس.", "strength": "يمكن أن يصبح التفاهم دقيقاً جداً عندما تتم مشاركة الأفكار والمشاعر دون حكم.", "challenge": "الخطر الرئيسي هو التحدث دون شعور حقيقي، أو الشعور دون القدرة على الشرح. الصبر يسهل الحوار."}
        },
        "same_element": {
            "Feu": {"base": 80, "dynamic": "يلتقي مزاجان شغوفان. يمكن للحماس والجرأة والرغبة في العيش بشكل كامل أن تخلق علاقة مكثفة.", "strength": "الدافع والإعجاب المتبادل يغذيان الرابطة بشكل طبيعي.", "challenge": "يمكن أن تسبب الأنا ونفاد الصبر صراعات. يجب تعلم مشاركة المساحة والمبادرات."},
            "Terre": {"base": 86, "dynamic": "تستند هذه العلاقة إلى الاستقرار والثقة والرغبة في بناء شيء دائم.", "strength": "الولاء والواقعية والثبات توفر أساساً مطمئناً للغاية.", "challenge": "يمكن أن تأخذ الروتين مساحة كبيرة. يستفيد الثنائي من إدخال الجدة والعفوية بانتظام."},
            "Air": {"base": 81, "dynamic": "تتدفق الأفكار بسهولة وتتغذى العلاقة على المناقشات والاكتشافات والحرية الفكرية الكبيرة.", "strength": "التواصل والفكاهة والفضول يخلقون تواطؤاً حقيقياً.", "challenge": "قد تظل الرابطة عقلية جداً في بعض الأحيان. يجب أن تجد المشاعر أيضاً مكاناً واضحاً في العلاقة."},
            "Eau": {"base": 85, "dynamic": "يمكن أن يكون الاتصال العاطفي عميقاً وحدسياً وواقياً. يدرك كل منهما بسهولة الفروق الدقيقة لدى الآخر.", "strength": "التعاطف والحنان يعززان شعوراً نادراً بالفهم.", "challenge": "يمكن أن تؤدي الحساسية الكبيرة إلى تضخيم الأشياء غير المعلنة. يجب أن تظل الحدود والاحتياجات الشخصية معبراً عنها بوضوح."}
        },
        "quality": {
            "Cardinal": "يحب كلا الشريكين بدء وتوجيه المواقف. تتقدم العلاقة بسرعة، لكن يجب أن تظل القرارات مشتركة.",
            "Fixe": "يسعى كلا الشريكين إلى الولاء والاستمرارية. هذه الصلابة ثمينة، بشرط ألا يتحول التصميم إلى جمود.",
            "Mutable": "يعرف كلا الشريكين كيف يتكيفان ويتطوران. تظل العلاقة حية، لكنها تستفيد من الاعتماد على بعض المعالم المستقرة."
        },
        "advice": ["عبر عن توقعاتك قبل أن تصبح إحباطات. الشفافية تقوي هذه العلاقة.", "حافظ على الصفات التي تميزك بدلاً من محاولة العمل بنفس الطريقة تماماً.", "أنشئ مشاريع مشتركة مع الحفاظ على مساحة شخصية. هذا التوازن يغذي التواطؤ.", "أثناء الخلاف، ابحث أولاً عن فهم الحاجة الخفية وراء رد فعل الآخر.", "الاهتمامات الصغيرة المنتظمة سيكون لها تأثير أكبر من الوعود المبهرة ولكن العرضية.", "تتقوى علاقتك عندما يستطيع كل شخص التحدث دون خوف من الحكم عليه أو تصحيحه على الفور."],
        "verdict": {
            "high": "توافق قوي بشكل طبيعي، مع إمكانية التواطؤ والبناء الدائم.",
            "mid_high": "توافق جميل يمكن أن يزدهر من خلال التواصل الصادق والمنتظم.",
            "mid": "علاقة تكاملية تتطلب بعض التعديلات، لكنها يمكن أن تصبح غنية جداً.",
            "low": "علاقة متباينة يمكن أن تنجح عندما يتم فهم الاختلافات بدلاً من محاربتها."
        },
        "mix_quality": "يلتقي مزاج {q1} لـ {s1} مع إيقاع {q2} لـ {s2}. يمكن أن يصبح هذا الاختلاف تكاملياً إذا احترم كل منهما طريقة تقدم الآخر.",
        "title": "🌌 ASTROVIBE • التوافق",
        "overall": "💞 التوافق العام:",
        "attraction": "❤️ الانجذاب:",
        "communication": "💬 التواصل:",
        "passion": "🔥 الشغف:",
        "stability": "🤝 الاستقرار:",
        "emotional": "🌙 الاتصال العاطفي:",
        "dynamic": "✨ ديناميكيتكما",
        "strength": "💖 نقاط قوتكما",
        "challenge": "⚡ تحدياتكما",
        "rhythm": "🔭 إيقاع علاقتكما",
        "advice_title": "🌙 نصيحة AstroVibe",
        "footer": "محتوى ترفيهي وتأمل شخصي."
    },
    "ru": {
        "element_relations": {
            frozenset(["Feu", "Air"]): {"base": 82, "dynamic": "Это объединение объединяет импульс и идеи. Первое движение вдохновляет второе, а общение подпитывает энтузиазм дуэта.", "strength": "Спонтанность, любопытство и способность творить вместе — главные сильные стороны этих отношений.", "challenge": "Темп иногда может становиться неровным. Паре необходимо следить за тем, чтобы проекты и обещания превращались в конкретные действия."},
            frozenset(["Terre", "Eau"]): {"base": 84, "dynamic": "Это объединение сочетает в себе безопасность и чувствительность. Земля обеспечивает успокаивающую структуру, а Вода обогащает отношения интуицией и глубиной.", "strength": "Верность, умение слушать и желание постепенно строить могут создать прочную и защищающую связь.", "challenge": "Осторожность иногда может замедлять обмен. Важно выражать эмоции, прежде чем они станут слишком тяжелыми."},
            frozenset(["Feu", "Eau"]): {"base": 64, "dynamic": "Эти отношения сочетают в себе интенсивность и чувствительность. Влечение может быть сильным, но эмоциональные реакции не всегда следуют одному и тому же ритму.", "strength": "Огонь поощряет действие, а Вода развивает интуицию. Вместе эти знаки могут научиться сочетать смелость и глубину.", "challenge": "Слишком прямые слова могут ранить чувствительность, а молчание может дестабилизировать более спонтанного партнера."},
            frozenset(["Terre", "Air"]): {"base": 66, "dynamic": "Это объединение противопоставляет потребность в конкретике желанию интеллектуальной свободы. Оно может стать обогащающим, когда каждый уважает образ мыслей другого.", "strength": "Воздух приносит новые перспективы, а Земля помогает придать идеям прочную форму.", "challenge": "Один может считать другого слишком осторожным, а другой может воспринимать отсутствие последовательности. Четко выраженные ожидания имеют важное значение."},
            frozenset(["Feu", "Terre"]): {"base": 71, "dynamic": "Амбиции Огня здесь встречаются с реализмом Земли. Это сочетание может быть очень продуктивным, если избегать конкуренции и поспешных суждений.", "strength": "Один привносит импульс, другой — метод. Вместе они могут превратить вдохновение в конкретный проект.", "challenge": "Темп — главная проблема. Огонь хочет двигаться быстро, а Земля предпочитает проверять прочность каждого шага."},
            frozenset(["Air", "Eau"]): {"base": 69, "dynamic": "Эти отношения сочетают в себе мысль и чувство. Воздух стремится понять через слова, а Вода интерпретирует в первую очередь через интуицию.", "strength": "Понимание может стать очень тонким, когда идеи и эмоции разделяются без осуждения.", "challenge": "Главный риск — говорить, не чувствуя, или чувствовать, не имея возможности объяснить. Терпение облегчает диалог."}
        },
        "same_element": {
            "Feu": {"base": 80, "dynamic": "Встречаются два страстных темперамента. Энтузиазм, смелость и желание жить полной жизнью могут создать интенсивные отношения.", "strength": "Мотивация и взаимное восхищение естественным образом питают связь.", "challenge": "Эго и нетерпение могут вызвать столкновения. Нужно научиться делить пространство и инициативы."},
            "Terre": {"base": 86, "dynamic": "Эти отношения основаны на стабильности, доверии и желании построить что-то прочное.", "strength": "Верность, реализм и последовательность обеспечивают очень надежную основу.", "challenge": "Рутина может занимать слишком много места. Дуэту полезно регулярно вносить новизну и спонтанность."},
            "Air": {"base": 81, "dynamic": "Идеи текут легко, а отношения питаются дискуссиями, открытиями и большой интеллектуальной свободой.", "strength": "Общение, юмор и любопытство создают настоящее взаимопонимание.", "challenge": "Связь иногда может оставаться слишком интеллектуальной. Эмоции также должны найти четкое место в отношениях."},
            "Eau": {"base": 85, "dynamic": "Эмоциональная связь может быть глубокой, интуитивной и защищающей. Каждый легко воспринимает нюансы другого.", "strength": "Эмпатия и нежность способствуют редкому чувству понимания.", "challenge": "Большая чувствительность может усиливать недоговоренности. Границы и личные потребности должны оставаться четко выраженными."}
        },
        "quality": {
            "Cardinal": "Оба партнера любят инициировать и направлять ситуации. Отношения развиваются быстро, но решения должны оставаться совместными.",
            "Fixe": "Оба партнера стремятся к верности и преемственности. Эта прочность ценна при условии, что решимость не превратится в жесткость.",
            "Mutable": "Оба партнера умеют адаптироваться и развиваться. Отношения остаются живыми, но выигрывают от опоры на несколько стабильных ориентиров."
        },
        "advice": ["Выражайте свои ожидания, прежде чем они станут разочарованиями. Прозрачность укрепляет эти отношения.", "Сохраняйте качества, которые вас отличают, вместо того чтобы пытаться действовать точно так же.", "Создавайте общие проекты, сохраняя личное пространство. Этот баланс питает взаимопонимание.", "Во время разногласий сначала постарайтесь понять скрытую потребность, стоящую за реакцией другого.", "Маленькие регулярные знаки внимания окажут большее влияние, чем эффектные, но редкие обещания.", "Ваши отношения укрепляются, когда каждый может говорить, не боясь быть сразу осужденным или исправленным."],
        "verdict": {
            "high": "Естественно сильная совместимость с потенциалом взаимопонимания и прочного строительства.",
            "mid_high": "Прекрасная совместимость, которая может расцвести благодаря искреннему и регулярному общению.",
            "mid": "Дополняющие друг друга отношения, требующие некоторых корректировок, но способные стать очень обогащающими.",
            "low": "Контрастные отношения, которые могут работать, когда различия понимаются, а не подавляются."
        },
        "mix_quality": "Темперамент {q1} ({s1}) встречается с ритмом {q2} ({s2}). Это различие может стать дополняющим, если каждый уважает способ продвижения другого.",
        "title": "🌌 ASTROVIBE • СОВМЕСТИМОСТЬ",
        "overall": "💞 ОБЩАЯ СОВМЕСТИМОСТЬ:",
        "attraction": "❤️ Привлекательность:",
        "communication": "💬 Общение:",
        "passion": "🔥 Страсть:",
        "stability": "🤝 Стабильность:",
        "emotional": "🌙 Эмоциональная связь:",
        "dynamic": "✨ ВАША ДИНАМИКА",
        "strength": "💖 ВАШИ СИЛЬНЫЕ СТОРОНЫ",
        "challenge": "⚡ ВАШИ ПРОБЛЕМЫ",
        "rhythm": "🔭 ВАШ РИТМ ОТНОШЕНИЙ",
        "advice_title": "🌙 СОВЕТ ASTROVIBE",
        "footer": "Развлекательный контент и пища для размышлений."
    }
}

QUALITY_TRANSLATIONS = {
    "fr": {"Cardinal": "Cardinal", "Fixe": "Fixe", "Mutable": "Mutable"},
    "en": {"Cardinal": "Cardinal", "Fixe": "Fixed", "Mutable": "Mutable"},
    "es": {"Cardinal": "Cardinal", "Fixe": "Fijo", "Mutable": "Mutable"},
    "ar": {"Cardinal": "كاردينال", "Fixe": "ثابت", "Mutable": "متغير"},
    "ru": {"Cardinal": "Кардинальный", "Fixe": "Фиксированный", "Mutable": "Мутабельный"}
}

def stable_randomizer(first_sign, second_sign):
    ordered_pair = sorted([first_sign, second_sign])
    raw_value = "astrovibe-compatibility|" + "|".join(ordered_pair)
    digest = hashlib.sha256(raw_value.encode("utf-8")).hexdigest()
    seed = int(digest[:16], 16)
    return random.Random(seed)

def clamp_score(value):
    return max(4, min(10, value))

def generate_compatibility(first_sign, second_sign, language="fr"):
    first = SIGN_DATA.get(first_sign)
    second = SIGN_DATA.get(second_sign)

    if not first or not second:
        return None

    if language not in TEXTS:
        language = "fr"
        
    lang_texts = TEXTS[language]
    
    # On cherche les traductions des éléments (Feu, Terre, etc.) pour le texte final
    ELEMENTS_TRANSLATED = {
        "fr": {"Feu": "Feu", "Terre": "Terre", "Air": "Air", "Eau": "Eau"},
        "en": {"Feu": "Fire", "Terre": "Earth", "Air": "Air", "Eau": "Water"},
        "es": {"Feu": "Fuego", "Terre": "Tierra", "Air": "Aire", "Eau": "Agua"},
        "ar": {"Feu": "النار", "Terre": "الأرض", "Air": "الهواء", "Eau": "الماء"},
        "ru": {"Feu": "Огонь", "Terre": "Земля", "Air": "Воздух", "Eau": "Вода"}
    }
    
    first_el = ELEMENTS_TRANSLATED[language][first["element"]]
    second_el = ELEMENTS_TRANSLATED[language][second["element"]]

    randomizer = stable_randomizer(first_sign, second_sign)

    same_sign = first_sign == second_sign
    same_element = first["element"] == second["element"]

    if same_element:
        relation = lang_texts["same_element"][first["element"]]
    else:
        relation = lang_texts["element_relations"][frozenset([first["element"], second["element"]])]

    base_percentage = relation["base"]

    if same_sign:
        base_percentage += 2

    if first["quality"] == second["quality"]:
        base_percentage += 2

    overall_percentage = max(50, min(95, base_percentage + randomizer.randint(-3, 3)))
    base_score = round(overall_percentage / 10)

    attraction = clamp_score(base_score + randomizer.randint(-1, 1))
    communication = clamp_score(base_score + randomizer.randint(-2, 1))
    passion = clamp_score(base_score + randomizer.randint(-1, 2))
    stability = clamp_score(base_score + randomizer.randint(-2, 1))
    emotional = clamp_score(base_score + randomizer.randint(-1, 1))

    q1 = QUALITY_TRANSLATIONS[language][first["quality"]]
    q2 = QUALITY_TRANSLATIONS[language][second["quality"]]
    s1 = first["name"][language]
    s2 = second["name"][language]

    if first["quality"] == second["quality"]:
        quality_analysis = lang_texts["quality"][first["quality"]]
    else:
        quality_analysis = lang_texts["mix_quality"].format(q1=q1.lower(), q2=q2.lower(), s1=s1, s2=s2)

    advice = randomizer.choice(lang_texts["advice"])

    if overall_percentage >= 85:
        verdict = lang_texts["verdict"]["high"]
    elif overall_percentage >= 75:
        verdict = lang_texts["verdict"]["mid_high"]
    elif overall_percentage >= 65:
        verdict = lang_texts["verdict"]["mid"]
    else:
        verdict = lang_texts["verdict"]["low"]

    result = (
        f"{lang_texts['title']}\n\n"
        f"{first['emoji']} {s1.upper()}\n"
        f"×\n"
        f"{second['emoji']} {s2.upper()}\n\n"

        f"{lang_texts['overall']} {overall_percentage} %\n"
        f"{verdict}\n\n"

        f"{lang_texts['attraction']} {attraction}/10\n"
        f"{lang_texts['communication']} {communication}/10\n"
        f"{lang_texts['passion']} {passion}/10\n"
        f"{lang_texts['stability']} {stability}/10\n"
        f"{lang_texts['emotional']} {emotional}/10\n\n"

        f"{lang_texts['dynamic']}\n"
        f"{relation['dynamic']}\n\n"

        f"{lang_texts['strength']}\n"
        f"{relation['strength']}\n\n"

        f"{lang_texts['challenge']}\n"
        f"{relation['challenge']}\n\n"

        f"{lang_texts['rhythm']}\n"
        f"{quality_analysis}\n\n"

        f"{lang_texts['advice_title']}\n"
        f"{advice}\n\n"

        f"──────────────\n"
        f"{lang_texts['footer']}"
    )

    return result
