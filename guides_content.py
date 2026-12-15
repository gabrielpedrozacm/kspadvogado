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
        "description": "Acheter un appartement ou une maison au Portugal depuis la France ou la Suisse : NIF, compromis (CPCV), vérifications, acte de vente, IMT et frais. Guide d'un avocat franco-portugais.",
        "lead": "Que ce soit la maison de famille au village, un appartement à Lisbonne ou un investissement, l'achat d'un bien au Portugal suit quelques étapes précises. Voici l'essentiel à connaître avant de signer, surtout si vous vivez en France, en Suisse ou en Belgique.",
        "sections": [
            ("1. Obtenir un NIF portugais", [
                "Le NIF (Número de Identificação Fiscal) est le numéro fiscal portugais. Il est indispensable pour acheter, ouvrir un compte bancaire, payer les impôts liés au bien et signer chez le notaire.",
                "Selon votre pays de résidence, il faudra désigner un représentant fiscal au Portugal ou adhérer aux notifications électroniques des Finances. Un avocat peut demander le NIF pour vous, à distance.",
            ]),
            ("2. Vérifier le bien avant de s'engager", [
                "Avant toute signature, il faut vérifier la situation juridique du bien. Les principaux documents sont :",
                "- la certidão permanente du registre foncier (Registo Predial) : propriétaire, hypothèques, saisies ou autres charges ;",
                "- la caderneta predial, auprès des Finances : description fiscale et valeur patrimoniale du bien ;",
                "- le permis d'utilisation (licença de utilização) ou le document qui en dispense, pour les constructions anciennes ;",
                "- le certificat énergétique, obligatoire pour la vente ;",
                "- pour un appartement, la situation des charges de copropriété (condomínio).",
                "C'est souvent ici que l'on découvre des écarts entre le bien réel et ce qui est enregistré (agrandissements non déclarés, terrains mal délimités, héritiers non inscrits). Mieux vaut les régler avant de payer.",
            ]),
            ("3. Le compromis de vente (CPCV)", [
                "Le contrat-promesse d'achat et vente (contrato-promessa de compra e venda, ou CPCV) fixe le prix, la date de l'acte définitif et les conditions de l'achat. L'acheteur verse généralement un acompte (sinal).",
                "Attention aux règles de l'acompte : si l'acheteur renonce, il perd en principe le sinal ; si c'est le vendeur, il doit en principe le restituer en double. Les signatures du CPCV doivent être reconnues, et il est prudent d'y prévoir les conditions suspensives (obtention d'un prêt, régularisation de documents).",
            ]),
            ("4. L'acte définitif", [
                "La vente est conclue par acte authentique chez le notaire, au service Casa Pronta, ou par document particulier authentifié (documento particular autenticado), qu'un avocat portugais peut rédiger et authentifier lui-même.",
                "Si vous ne pouvez pas venir au Portugal, une procuration permet de vous faire représenter. Préparée à l'étranger, elle doit respecter certaines formalités (apostille, traduction le cas échéant). Une fois l'acte signé, l'achat est inscrit au registre foncier à votre nom.",
            ]),
            ("5. Les impôts et frais à prévoir", [
                "- l'IMT (Imposto Municipal sobre as Transmissões), dont le taux dépend du prix, du type de bien et de son usage (résidence principale ou non) ;",
                "- l'impôt du timbre (Imposto do Selo) de 0,8 % sur le prix ;",
                "- les frais d'acte et de registre foncier ;",
                "- les honoraires d'avocat, le cas échéant ;",
                "- ensuite, chaque année, l'IMI (taxe foncière municipale).",
                "L'IMT et l'impôt du timbre doivent être payés avant la signature de l'acte. Leur montant exact dépend de chaque situation : il est utile de le calculer dès le départ pour connaître le coût total de l'achat.",
            ]),
            ("Comment je peux vous accompagner", [
                "Je suis avocat au Portugal, de langue maternelle française et portugaise. Je peux m'occuper de l'achat de bout en bout, en français et à distance si nécessaire : obtention du NIF, vérification du bien, négociation et rédaction du CPCV, procuration, acte définitif et inscription au registre.",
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
                "Depuis le règlement européen sur les successions (n.º 650/2012), la succession est en principe régie par la loi du pays où le défunt avait sa résidence habituelle au moment du décès. Une personne peut aussi avoir choisi, par testament, la loi de sa nationalité.",
                "Ainsi, pour un parent qui vivait en France, la loi française s'applique en principe à l'ensemble de la succession, y compris aux biens situés au Portugal. Mais les formalités pour transférer ces biens (registre foncier, Finances, banques) se font au Portugal, selon les règles portugaises.",
            ]),
            ("1. Identifier les héritiers : l'habilitação de herdeiros", [
                "Au Portugal, les héritiers sont identifiés par une habilitação de herdeiros, faite chez un notaire ou au Balcão das Heranças d'un service de registre. Si un acte équivalent existe déjà en France (acte de notoriété), il peut être utilisé au Portugal, notamment avec le certificat successoral européen.",
            ]),
            ("2. Déclarer la succession aux Finances", [
                "Un héritier (le cabeça de casal, qui administre la succession) doit déclarer le décès et la liste des biens aux Finances portugaises (participação e relação de bens). Le délai court jusqu'à la fin du troisième mois qui suit celui du décès. Un retard peut entraîner une amende.",
                "Il faut un NIF portugais pour l'héritier qui fait la déclaration ; la succession elle-même reçoit aussi un numéro fiscal.",
            ]),
            ("3. L'impôt sur la succession", [
                "Le Portugal n'a pas de droits de succession au sens français. Il existe un impôt du timbre (Imposto do Selo) de 10 % sur les biens reçus, mais le conjoint, les enfants, les petits-enfants et les parents en sont exonérés. En pratique, la plupart des successions en ligne directe ne paient donc pas cet impôt au Portugal.",
                "La succession peut aussi devoir être déclarée en France. Il faut alors coordonner les deux pays pour éviter les erreurs.",
            ]),
            ("4. Le partage et l'inscription des biens", [
                "Tant que le partage n'est pas fait, les biens appartiennent à l'ensemble des héritiers. Le partage peut être amiable (par acte, chez le notaire ou par document authentifié par un avocat) ou, en cas de désaccord, se faire par un inventaire judiciaire ou notarial.",
                "Ensuite, chaque bien est inscrit au registre foncier au nom de son nouveau propriétaire. C'est indispensable pour pouvoir le vendre plus tard.",
            ]),
            ("Les situations fréquentes", [
                "- une maison encore inscrite au nom des grands-parents, jamais régularisée ;",
                "- des héritiers dispersés entre la France, la Suisse et le Portugal ;",
                "- un héritier qui ne veut ni vendre ni racheter les parts des autres ;",
                "- des terrains dont les limites ne correspondent pas au cadastre.",
                "Ces situations se règlent, mais elles demandent souvent plusieurs démarches successives. Mieux vaut commencer tôt.",
            ]),
            ("Comment je peux vous accompagner", [
                "Je traite les successions franco-portugaises en français, à distance si nécessaire : identification des héritiers, déclaration aux Finances, partage amiable ou judiciaire, régularisation des biens et vente.",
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
                "Si l'un de vos parents était portugais au moment de votre naissance, vous pouvez en principe obtenir la nationalité portugaise d'origine. Il suffit d'une déclaration de volonté et de l'inscription de votre naissance au registre civil portugais.",
                "Si vous êtes majeur et que la filiation a été établie tardivement, des règles particulières peuvent s'appliquer.",
            ]),
            ("Petit-enfant d'un grand-parent portugais", [
                "Les petits-enfants d'un Portugais nés à l'étranger peuvent aussi obtenir la nationalité portugaise d'origine, à condition de démontrer un lien effectif avec la communauté portugaise. Ce lien est généralement prouvé par une connaissance suffisante de la langue portugaise.",
                "Il est souvent plus simple, quand c'est possible, que le parent (enfant du grand-parent portugais) obtienne d'abord la nationalité, puis la transmette à ses propres enfants.",
            ]),
            ("Les documents habituels", [
                "- votre acte de naissance intégral, avec apostille si nécessaire ;",
                "- l'acte de naissance portugais du parent ou du grand-parent ;",
                "- les actes qui prouvent la filiation à chaque génération ;",
                "- une pièce d'identité ;",
                "- pour les petits-enfants, la preuve de la connaissance du portugais (certificat de langue, par exemple).",
                "Les documents étrangers doivent en général être apostillés et, selon les cas, traduits.",
            ]),
            ("Où déposer la demande et combien de temps ?", [
                "La demande se fait auprès de la Conservatória dos Registos Centrais à Lisbonne, d'un service de registre au Portugal ou d'un consulat portugais. Un avocat peut la déposer pour vous, en ligne.",
                "Les délais varient beaucoup selon le type de demande et la charge des services : de quelques mois à plus d'un an. Un dossier complet dès le départ évite les demandes de compléments, qui sont la première cause de retard.",
            ]),
            ("Et ensuite ?", [
                "Une fois la nationalité attribuée, vous pouvez demander la carte d'identité portugaise (Cartão de Cidadão) et le passeport. Pour un mineur, la procédure est engagée par les parents.",
                "Les règles de la nationalité portugaise ont changé plusieurs fois ces dernières années. Avant de lancer la démarche, il vaut la peine de vérifier quelle voie s'applique à votre situation.",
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
