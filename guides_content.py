"""Guias em francês para quem vive fora de Portugal (sobretudo luso-descendentes em França, Suíça e Bélgica).

Cada guia gera uma página em fr/<slug>/index.html. Formato das secções igual ao de privacy_content.py:
cada bloco é um parágrafo; um bloco que começa por "- " é um item de lista.
O conteúdo jurídico deve ser revisto pelo Kilian antes de publicar.
"""

GUIDES = [
    {
        "slug": "acheter-bien-immobilier-portugal",
        "area": 2,  # índice da área de prática "Droit immobilier…" em CONTENT["fr"]["areas"]
        "kicker": "Guide · Immobilier",
        "title": "Acheter un bien immobilier au Portugal : les étapes, les documents et les frais",
        "seo_title": "Acheter une maison au Portugal : étapes, documents et frais · Avocat francophone",
        "description": "Acheter un appartement ou une maison au Portugal depuis la France ou la Suisse : NIF, compromis de vente (CPCV), vérifications, acte de vente, IMT et frais. Guide d'un avocat franco-portugais.",
        "lead": "Que ce soit la maison de famille au village, un appartement à Lisbonne ou un investissement, l'achat d'un bien au Portugal suit quelques étapes précises. Voici l'essentiel à connaître avant de signer, surtout si vous vivez en France, en Suisse ou en Belgique.",
        "sections": [
            ("1. Obtenir un NIF portugais", [
                "Le numéro d'identification fiscale “NIF” est le numéro fiscal portugais. Il est indispensable pour acheter, ouvrir un compte bancaire, payer les impôts liés au bien et signer chez le notaire.",
                "Selon votre pays de résidence, il faudra désigner un représentant fiscal “representante fiscal” au Portugal ou adhérer aux notifications électroniques de l'administration fiscale “Autoridade Tributária e Aduaneira”. Un avocat peut demander le NIF pour vous, à distance.",
            ]),
            ("2. Vérifier le bien avant de s'engager", [
                "Avant toute signature, il faut vérifier la situation juridique du bien. Les principaux documents sont :",
                "- le certificat foncier “certidão permanente” du registre foncier “registo predial” : propriétaire, hypothèques, saisies et autres charges ;",
                "- le certificat fiscal “caderneta predial”, délivré par l'administration fiscale : description fiscale et valeur patrimoniale “valor patrimonial tributário” du bien ;",
                "- le permis d'utilisation “licença de utilização” ou le document qui en dispense, pour les constructions anciennes ;",
                "- le certificat énergétique “certificado energético”, obligatoire pour la vente ;",
                "- pour un appartement, la déclaration de la copropriété “declaração do condomínio” sur les charges en dette.",
                "C'est souvent ici que l'on découvre des écarts entre le bien réel et ce qui est enregistré (agrandissements non déclarés, terrains mal délimités), ou des charges et servitudes “ónus e encargos” qui pèsent sur le bien (hypothèque “hipoteca”, saisie “penhora”, usufruit “usufruto”).",
            ]),
            ("3. Le compromis de vente “CPCV”", [
                "Le contrat-promesse d'achat et vente “contrato-promessa de compra e venda”, ou CPCV, fixe le prix, la date de l'acte définitif et les conditions de l'achat. L'acheteur verse généralement un acompte “sinal”.",
                "Attention aux règles de l'acompte : si l'acheteur renonce, il perd en principe l'acompte ; si c'est le vendeur, il doit en principe le restituer en double. Les signatures du CPCV doivent être légalisées “reconhecimento presencial das assinaturas”, et il est prudent d'y prévoir les conditions suspensives (obtention d'un prêt, régularisation de documents).",
            ]),
            ("4. L'acte définitif", [
                "La vente est conclue par acte authentique “escritura pública” chez le notaire, au guichet unique de l'immobilier “Casa Pronta”, ou par document particulier authentifié “documento particular autenticado”, qu'un avocat portugais peut rédiger et authentifier lui-même.",
                "Si vous ne pouvez pas venir au Portugal, une procuration “procuração” permet de vous faire représenter. Préparée à l'étranger, elle doit respecter certaines formalités (apostille, traduction le cas échéant). Une fois l'acte signé, l'achat est inscrit au registre foncier “registo predial” à votre nom.",
            ]),
            ("5. Les impôts et frais à prévoir", [
                "- l'impôt municipal sur les transmissions immobilières “IMT”, dont le taux dépend du prix, du type de bien et de son usage (résidence principale ou non) ;",
                "- le droit de timbre “Imposto do Selo” de 0,8 % sur le prix ;",
                "- les frais d'acte et d'inscription au registre foncier “registo predial” ;",
                "- les honoraires d'avocat, le cas échéant ;",
                "- ensuite, chaque année, la taxe foncière municipale “IMI”.",
                "L'IMT et le droit de timbre sont payés après la signature de l'acte définitif, et leur paiement ne peut être fait qu'à partir d'un compte bancaire domicilié au Portugal. Il faut donc ouvrir ce compte à l'avance. Leur montant exact dépend de chaque situation : il est utile de le calculer dès le départ pour connaître le coût total de l'achat.",
            ]),
            ("Comment je peux vous accompagner", [
                "Je suis avocat au Portugal, de langue maternelle française et portugaise. Je peux m'occuper de l'achat de bout en bout, en français et à distance si nécessaire : obtention du NIF, vérification du bien, négociation et rédaction du CPCV, procuration, acte définitif et inscription au registre foncier.",
            ]),
        ],
    },
    {
        "slug": "succession-au-portugal",
        "area": 1,
        "kicker": "Guide · Successions",
        "title": "Succession au Portugal : hériter d'un bien quand on vit en France",
        "seo_title": "Succession au Portugal depuis la France : héritage et partage · Avocat francophone",
        "description": "Un parent est décédé et laisse une maison ou un terrain au Portugal ? Loi applicable, habilitation d'héritiers, déclaration aux Finances, impôt et partage. Guide d'un avocat franco-portugais.",
        "lead": "Beaucoup de familles franco-portugaises héritent d'une maison, d'un terrain ou d'un compte au Portugal. Les démarches se font en grande partie au Portugal, avec des délais à respecter. Voici les étapes principales.",
        "sections": [
            ("Quelle loi s'applique ?", [
                "Pour les décès survenus à partir du 17 août 2015, le règlement européen sur les successions (règlement (UE) n.º 650/2012) s'applique. En règle générale, l'ensemble de la succession est régi par la loi du pays où le défunt avait sa résidence habituelle au moment du décès (article 21). À titre exceptionnel, si le défunt avait des liens manifestement plus étroits avec un autre pays, c'est la loi de ce pays qui s'applique.",
                "Le défunt peut aussi avoir choisi, dans un testament ou une autre disposition à cause de mort, la loi du pays dont il avait la nationalité (article 22). Une personne qui avait la double nationalité franco-portugaise pouvait choisir l'une ou l'autre.",
                "Ainsi, pour un parent qui vivait en France et n'a fait aucun choix, la loi française s'applique en principe à l'ensemble de la succession, y compris aux biens situés au Portugal. Les formalités pour transférer ces biens (registre foncier, Finances, banques) se font toutefois au Portugal, selon les règles portugaises.",
                "Pour les décès antérieurs au 17 août 2015 (par exemple une maison restée au nom des grands-parents), le règlement ne s'applique pas : ce sont les règles de droit international privé de chaque pays qui déterminent la loi applicable. Au Portugal, c'était en principe la loi de la nationalité du défunt.",
            ]),
            ("1. Identifier les héritiers : l'acte de dévolution “habilitação de herdeiros”", [
                "Au Portugal, les héritiers sont identifiés par un acte de dévolution successorale “habilitação de herdeiros”, fait chez un notaire ou au guichet des successions “Balcão das Heranças” d'un service de registre. Si un acte équivalent existe déjà en France (acte de notoriété), il peut être utilisé au Portugal, notamment avec le certificat successoral européen “certificado sucessório europeu”.",
            ]),
            ("2. Déclarer la succession à l'administration fiscale", [
                "L'administrateur de la succession “cabeça de casal” doit déclarer le décès et la liste des biens à l'administration fiscale portugaise “participação do óbito e relação de bens”. Le délai court jusqu'à la fin du troisième mois qui suit celui du décès. Un retard peut entraîner une amende.",
                "Il faut un NIF portugais pour l'héritier qui fait la déclaration ; la succession elle-même reçoit aussi un numéro fiscal “NIF da herança”.",
            ]),
            ("3. L'impôt sur la succession", [
                "Le Portugal n'a pas de droits de succession au sens français. Les transmissions par décès sont soumises à un droit de timbre “Imposto do Selo” de 10 % sur les biens situés au Portugal, mais le conjoint (ou le partenaire lié par une union de fait “união de facto” reconnue), les descendants (enfants, petits-enfants) et les ascendants (parents, grands-parents) en sont exonérés. En pratique, la plupart des successions en ligne directe ne donnent donc lieu à aucun paiement d'impôt au Portugal, bien qu'une déclaration reste obligatoire auprès de l'administration fiscale portugaise.",
                "La succession peut toutefois devoir être déclarée, et éventuellement imposée, en France selon la résidence fiscale du défunt ou des héritiers et la localisation des biens. En l'absence de convention fiscale franco-portugaise spécifique en matière de successions, une coordination entre les deux pays est indispensable pour éviter les erreurs et limiter les risques de double imposition.",
            ]),
            ("4. Le partage et l'inscription des biens", [
                "Tant que le partage n'est pas fait, les biens forment au Portugal une succession indivise “herança indivisa” : un patrimoine commun et unique, dans lequel aucun héritier n'est propriétaire exclusif d'un bien déterminé. Chaque héritier est titulaire d'un droit sur l'ensemble de la succession, et non sur telle maison ou tel terrain.",
                "Le partage met fin à cette indivision et attribue à chacun des biens précis. Il peut être amiable (par acte de partage “escritura de partilha” chez le notaire ou par document authentifié par un avocat) ou, en cas de désaccord, se faire par une procédure d'inventaire “processo de inventário” judiciaire ou notariale.",
                "Ensuite, chaque bien est inscrit au registre foncier “registo predial” au nom de son nouveau propriétaire. C'est indispensable pour pouvoir le vendre plus tard.",
            ]),
            ("Les situations fréquentes", [
                "- une maison encore inscrite au nom des grands-parents, jamais régularisée ;",
                "- des héritiers dispersés entre la France, la Suisse et le Portugal ;",
                "- un héritier qui ne veut ni vendre ni racheter les parts des autres ;",
                "- des terrains dont les limites ne correspondent pas au cadastre “cadastro”.",
                "Ces situations se règlent, mais elles demandent souvent plusieurs démarches successives. Mieux vaut commencer tôt.",
            ]),
            ("Comment je peux vous accompagner", [
                "Je traite les successions franco-portugaises en français, à distance si nécessaire : identification des héritiers, déclaration à l'administration fiscale, partage amiable ou judiciaire, régularisation des biens et vente.",
            ]),
        ],
    },
    {
        "slug": "nationalite-portugaise",
        "area": 5,
        "kicker": "Guide · Nationalité",
        "title": "Nationalité portugaise pour enfants et petits-enfants de Portugais",
        "seo_title": "Nationalité portugaise : enfants et petits-enfants de Portugais nés en France",
        "description": "Vous êtes né en France d'un parent ou d'un grand-parent portugais ? Comment obtenir la nationalité portugaise, quels documents fournir et combien de temps cela prend. Guide d'un avocat franco-portugais.",
        "lead": "De nombreux enfants et petits-enfants d'émigrés portugais nés en France, en Suisse ou en Belgique peuvent devenir portugais, souvent sans perdre leur nationalité actuelle. La démarche dépend surtout du lien avec la famille portugaise.",
        "sections": [
            ("Enfant d'un parent portugais", [
                "Les enfants d'un père ou d'une mère portugais nés à l'étranger sont portugais d'origine s'ils font inscrire leur naissance au registre civil portugais “registo civil” ou s'ils déclarent vouloir être portugais (article 1.º, n.º 1, alínea c), de la loi sur la nationalité “Lei da Nacionalidade”). Il n'y a pas de condition de résidence ni de test de langue.",
                "Attention à la filiation : en principe, seule la filiation établie pendant la minorité produit des effets en matière de nationalité. Une filiation établie à l'âge adulte ne compte que si elle résulte d'une décision judiciaire, et la demande doit alors être faite dans les trois ans qui suivent cette décision (article 14.º).",
            ]),
            ("Petit-enfant d'un grand-parent portugais", [
                "Les petits-enfants d'un grand-parent portugais d'origine, qui n'a pas perdu cette nationalité, peuvent aussi devenir portugais d'origine, par déclaration (article 1.º, n.º 1, alínea d)). Depuis la réforme de 2026 (loi organique n.º 1/2026), les conditions sont plus exigeantes. Il faut notamment :",
                "- prouver, par un test ou un certificat, une connaissance suffisante de la langue et de la culture portugaises, de l'histoire et des symboles nationaux ;",
                "- connaître les droits et devoirs fondamentaux liés à la nationalité portugaise et l'organisation politique de l'État portugais ;",
                "- déclarer solennellement son adhésion aux principes de l'État de droit démocratique ;",
                "- ne pas avoir été condamné à une peine de prison effective de plus de trois ans pour certains crimes graves, ni représenter une menace pour la sécurité nationale.",
                "Il est souvent plus simple, quand c'est possible, que le parent (enfant du grand-parent portugais) devienne d'abord portugais : ses propres enfants relèvent alors du cas plus simple des enfants de Portugais.",
            ]),
            ("Arrière-petits-enfants", [
                "Les arrière-petits-enfants de Portugais d'origine ne peuvent pas obtenir la nationalité par simple déclaration. Ils peuvent demander la naturalisation “naturalização” s'ils résident légalement au Portugal depuis au moins cinq ans, en plus des autres conditions de la naturalisation (article 6.º, n.º 8).",
            ]),
            ("Les documents habituels", [
                "- votre acte de naissance intégral “certidão de nascimento integral”, avec apostille si nécessaire ;",
                "- l'acte de naissance portugais du parent ou du grand-parent ;",
                "- les actes qui prouvent la filiation à chaque génération ;",
                "- une pièce d'identité ;",
                "- pour les petits-enfants, le certificat ou le test de langue et de culture portugaises et l'extrait de casier judiciaire “certificado de registo criminal”.",
                "Les documents étrangers doivent en général être apostillés et, selon les cas, traduits.",
            ]),
            ("Où déposer la demande et combien de temps ?", [
                "La demande se fait auprès du registre central de Lisbonne “Conservatória dos Registos Centrais”, d'un service de registre au Portugal “conservatória do registo civil” ou d'un consulat portugais. Les déclarations faites au consulat doivent l'être en personne par le demandeur (article 17.º). Des données biométriques (photo, empreintes digitales) sont recueillies pendant la procédure.",
                "Les délais varient beaucoup selon le type de demande et la charge des services : de quelques mois à plus d'un an. Un dossier complet dès le départ évite les demandes de compléments, qui sont la première cause de retard.",
            ]),
            ("Et ensuite ?", [
                "Une fois la nationalité attribuée, vous pouvez demander la carte d'identité portugaise “Cartão de Cidadão” et le passeport. Pour un mineur, la procédure est engagée par les parents.",
                "La loi sur la nationalité a été modifiée à de nombreuses reprises, la dernière fois en mai 2026. Avant de lancer la démarche, il vaut la peine de vérifier quelle voie s'applique à votre situation et quels documents sont exigés aujourd'hui.",
            ]),
            ("Comment je peux vous accompagner", [
                "J'accompagne les demandes de nationalité portugaise en français : analyse de votre situation, liste précise des documents, vérification du dossier, dépôt et suivi auprès des services portugais.",
            ]),
        ],
    },
]

LABELS = {
    "guides_title": "Guides pratiques",
    "read_guide": "Lire le guide",
    "cta_title": "Une question sur votre situation ?",
    "cta_text": "Le premier contact est gratuit : un bref échange par téléphone ou par e-mail pour comprendre votre situation et vous dire si je peux vous aider.",
    "cta_btn": "Prendre rendez-vous",
    "disclaimer": "Ce guide donne une information générale sur le droit portugais et ne remplace pas un conseil adapté à votre situation.",
    "other_guides": "Autres guides",
    "back_home": "Retour à l'accueil",
}
