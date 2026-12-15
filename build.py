#!/usr/bin/env python3
"""Gera as três versões do site (PT, FR, EN) a partir de um único modelo.

Uso:  python3 build.py
Saída: index.html (PT), fr/index.html, en/index.html
Para mudar um texto, edite o dicionário da língua em CONTENT e rode de novo.
"""
import json
from datetime import date
from html import escape
from pathlib import Path

from privacy_content import FILES as PRIV_FILES, PRIVACY, UPDATED
from guides_content import GUIDES, LABELS as GUIDE_LABELS

ROOT = Path(__file__).parent

PHONE = "+351 912 022 928"
PHONE_HREF = "tel:+351912022928"
EMAIL = "ksp@kspadvogado.pt"
ADDRESS_LX = "Avenida Engenheiro Duarte Pacheco, Torre 2, Piso 7, Escritório 9, Amoreiras, 1070-103 Lisboa"
MAPS_LX = "https://www.google.com/maps/search/?api=1&query=Torres+das+Amoreiras+Torre+2+Lisboa"

SITE = "https://kspadvogado.pt/"
OG_LOCALE = {"pt": "pt_PT", "fr": "fr_FR", "en": "en_GB"}

LANGS = [("pt", "PT", "Português", ""), ("fr", "FR", "Français", "fr/"), ("en", "EN", "English", "en/")]

CONTENT = {
    "pt": {
        "html_lang": "pt-PT",
        "title": "Advogado em Lisboa e Viseu, fala francês · Kilian de Sousa Pinget",
        "description": "Advogado português e francófono em Lisboa (Amoreiras) e Viseu: família e heranças, imobiliário, nacionalidade, trabalho e empresas. Primeiro contacto gratuito.",
        "role": "Advogado",
        "nav": ["Sobre mim", "Áreas de Prática e Serviços", "Perguntas Frequentes", "Contactos"],
        "cta": "Marcar consulta",
        "menu": "Menu",
        "hero_eyebrow": "Advogado português e francófono em Lisboa e Viseu",
        "hero_title": ["Os seus direitos.", "As suas decisões.", "O apoio jurídico para os compreender."],
        "hero_points": [
            "Represento particulares, famílias e empresas em Portugal",
            "Presença em Lisboa e Viseu",
            "Acompanhamento em português, francês e inglês",
        ],
        "hero_cta2": "Ver áreas de prática",
        "facts": [
            ("Advogado", "Ordem dos Advogados Portuguesa · Cédula 67695L"),
            ("Primeiro contacto", "Breve contacto inicial, telefónico ou por email, para perceber a sua situação e confirmar se posso ajudar. Sem papelada, sem compromisso, apenas uma resposta direta.", "Gratuito"),
            ("Atendimento", "Presencial ou por videochamada, com agendamento prévio.", "Segunda a sexta-feira · 10:00–18:00"),
        ],
        "about_kicker": "Sobre mim",
        "about_title": "Advogado português e francófono",
        "degrees": [
            "Licenciado em Direito",
            "Mestre em Direito e Prática Jurídica, especialidade de Direito Civil",
            "Pós-graduado em Direito da Insolvência e da Recuperação de Empresas",
        ],
        "about": [
            "Ao longo do meu percurso profissional, adquiri experiência em diferentes contextos jurídicos e empresariais, nomeadamente numa instituição bancária em Genebra, na Suíça, numa empresa de gestão de ativos (<em>asset management company</em>) em Lisboa, e em distintas sociedades de advogados em Lisboa, quer em prática generalista, quer em departamentos dedicados ao direito da insolvência e recuperação de empresas, direito das sociedades, direito do trabalho e direito imobiliário.",
            "Exerço atualmente advocacia em prática individual, assegurando o acompanhamento jurídico de particulares, famílias e empresas, tanto no aconselhamento das decisões da vida corrente como na representação e no contencioso.",
            "O português e o francês são as minhas línguas maternas, o que me permite trabalhar e comunicar diretamente em ambas, acompanhando questões jurídicas em diferentes contextos linguísticos e culturais. Desenvolvo igualmente atividade em inglês.",
            "Acredito numa advocacia próxima e independente, assente no rigor jurídico, na comunicação clara e na compreensão das necessidades concretas de cada pessoa e de cada negócio.",
        ],
        "photo_alt": "Kilian de Sousa Pinget, advogado em Lisboa e Viseu",
        "areas_kicker": "Áreas de Prática e Serviços",
        "areas_title": "Como posso ajudar",
        "areas_lead": "Cada cliente merece um aconselhamento rigoroso e dedicado na área que o afeta diretamente. Eis como posso ajudar.",
        "areas_label": "Áreas de Prática",
        "areas": [
            ("Direito do Trabalho", "Contratos de trabalho, despedimentos, indemnizações e conflitos laborais, tanto para trabalhadores como para empregadores."),
            ("Direito da Família e Sucessões", "Divórcio, regulação das responsabilidades parentais, pensões de alimentos, partilhas, heranças e testamentos."),
            ("Direito Imobiliário e Investimento Estrangeiro em Portugal", "Compra e venda de imóveis, arrendamento, due diligence e apoio jurídico a investidores estrangeiros em Portugal."),
            ("Direito Comercial e Societário", "Constituição de sociedades, pactos sociais, acordos entre sócios, operações societárias e contratos comerciais."),
            ("Insolvência, Recuperação de Empresas e Recuperação de Créditos", "Processos de insolvência, PER e PEAP, reclamação de créditos e cobrança judicial e extrajudicial de dívidas."),
            ("Nacionalidade, Imigração e Residência", "Pedidos de nacionalidade portuguesa, autorizações de residência, vistos e reagrupamento familiar."),
            ("Direito Civil e Contratos", "Elaboração, revisão e negociação de contratos, responsabilidade civil e aconselhamento em questões do dia a dia."),
            ("Contencioso Civil", "Representação em tribunal e em meios alternativos de resolução de litígios, da fase pré-judicial à sentença."),
        ],
        "services_label": "Outros serviços jurídicos",
        "services": [
            "Preparação e formalização de documentos",
            "Reconhecimento de assinaturas",
            "Certificação e autenticação de documentos",
            "Traduções e certificação de traduções",
            "Declarações RCBE",
            "Obtenção de NIF / NIPC em Portugal",
            "Atos e procedimentos de registo civil, predial e comercial",
        ],
        "faq_kicker": "Perguntas Frequentes",
        "faq_title": "O que a maioria quer saber antes de marcar uma consulta",
        "faq_lead": "Respostas claras às perguntas mais comuns. Se a sua não estiver aqui, basta enviar uma mensagem.",
        "faq": [
            ("Como posso entrar em contacto?", ["O primeiro contacto pode ser feito por telefone ou email. Poderá apresentar brevemente a questão que pretende esclarecer, para que seja possível compreender a natureza do assunto e avaliar a melhor forma de lhe dar seguimento. Sempre que necessário, poderá ser agendada uma consulta para uma análise mais detalhada da situação."]),
            ("É necessário marcar uma consulta?", ["Sim. As consultas são realizadas mediante agendamento prévio, permitindo reservar o tempo necessário para analisar adequadamente cada situação. Consoante a natureza do assunto e a sua disponibilidade, a consulta poderá decorrer presencialmente ou por videoconferência.", "Analisamos juntos a sua situação. Explico a sua posição jurídica em linguagem simples e definimos os próximos passos realistas."]),
            ("Posso ter uma consulta por videochamada?", ["Sim. As consultas podem ser presenciais, por telefone ou por videochamada, como preferir."]),
            ("Que documentos devo apresentar na primeira consulta?", ["Depende da natureza da questão jurídica. Sempre que possível, será útil disponibilizar antecipadamente os documentos relacionados com a situação, tais como contratos, correspondência, notificações, decisões ou outros elementos relevantes.", "Esta informação permite preparar a consulta e compreender melhor o enquadramento jurídico da questão apresentada."]),
            ("Preciso de um advogado especialista?", ["Nem sempre. A maioria das questões jurídicas comuns pode ser tratada com eficácia por um advogado de prática generalista. Se o seu caso exigir um especialista, digo-lhe com honestidade."]),
            ("Quais os custos que terei de suportar?", ["Depende do caso. Os honorários variam consoante a complexidade da situação jurídica, as horas de trabalho previsíveis para o acompanhamento e resolução do caso, o grau de responsabilidade envolvido, a urgência e os prazos processuais eventualmente aplicáveis. Podem existir outros custos relacionados com documentação, taxas de justiça, despesas judiciais e outros, consoante o caso concreto. Esclareço tudo na consulta inicial."]),
            ("Em que línguas são prestados os serviços jurídicos?", ["Os serviços jurídicos são prestados em português e francês, ambas as minhas línguas maternas, e também em inglês.", "A comunicação pode decorrer integralmente na língua da sua preferência, desde o primeiro contacto até ao acompanhamento do assunto."]),
            ("Posso ser acompanhado mesmo não residindo em Portugal?", ["Sim. É possível acompanhar questões jurídicas relacionadas com Portugal mesmo quando o cliente reside no estrangeiro.", "Através de consultas por videoconferência e comunicação por email, é possível tratar de diversos assuntos à distância, incluindo matérias imobiliárias, contratuais, societárias, sucessórias e de nacionalidade. Sempre que a natureza do processo o permita, o acompanhamento poderá ser realizado sem necessidade de deslocação a Portugal."]),
            ("A informação e os documentos que partilho são confidenciais?", ["Sim. A atividade profissional do advogado está sujeita ao dever de segredo profissional, nos termos do Estatuto da Ordem dos Advogados.", "As informações e os documentos partilhados no âmbito da relação profissional são tratados com a confidencialidade e reserva exigidas pelo exercício da advocacia."]),
        ],
        "contact_kicker": "Contactos",
        "contact_title": "A maioria dos problemas jurídicos agrava-se quanto mais tempo se espera",
        "contact_lead": "Ligue, envie um email ou agende o seu atendimento presencial.",
        "office_lx": "Lisboa, Portugal",
        "office_vs": "Viseu, Portugal",
        "by_appt": "Atendimento mediante marcação",
        "hours": "Segunda a sexta-feira · 10:00–18:00",
        "map": "Ver no mapa",
        "phone_note": "Disponível de segunda a sexta-feira, 10:00–18:00",
        "email_note": "Respondo a todos os contactos iniciais no prazo de um dia útil.",
        "footer_nav": "Navegação",
        "footer_contact": "Contactos",
        "rights": "Todos os direitos reservados.",
        "lang_label": "Idioma",
    },
    "fr": {
        "html_lang": "fr",
        "title": "Avocat francophone au Portugal, Lisbonne et Viseu · Kilian de Sousa Pinget",
        "description": "Avocat franco-portugais à Lisbonne et Viseu, de langue maternelle française : immobilier, succession, nationalité portugaise, famille, travail. Premier contact gratuit.",
        "role": "Avocat",
        "nav": ["À propos", "Domaines et services", "Questions fréquentes", "Contact"],
        "cta": "Prendre rendez-vous",
        "menu": "Menu",
        "hero_eyebrow": "Avocat franco-portugais à Lisbonne et Viseu",
        "hero_title": ["Vos droits.", "Vos décisions.", "Le conseil juridique pour les comprendre."],
        "hero_points": [
            "Je représente particuliers, familles et entreprises au Portugal",
            "Présent à Lisbonne et à Viseu",
            "Accompagnement en français, portugais et anglais",
        ],
        "hero_cta2": "Voir les domaines",
        "facts": [
            ("Avocat", "Ordre des Avocats portugais · Numéro professionnel 67695L"),
            ("Premier contact", "Un bref échange initial, par téléphone ou par e-mail, pour comprendre votre situation et confirmer si je peux vous aider. Sans formalités ni engagement, simplement une réponse franche.", "Gratuit"),
            ("Consultations", "Au cabinet ou par visioconférence, sur rendez-vous.", "Du lundi au vendredi · 10h00–18h00"),
        ],
        "about_kicker": "À propos",
        "about_title": "Avocat portugais francophone",
        "degrees": [
            "Licence en droit",
            "Master en droit et pratique juridique, spécialité droit civil",
            "Diplôme de troisième cycle en droit de l'insolvabilité et du redressement des entreprises",
        ],
        "about": [
            "Au cours de mon parcours, j'ai acquis une expérience dans différents contextes juridiques et économiques : dans une institution bancaire à Genève, en Suisse, dans une société de gestion d'actifs (<em>asset management</em>) à Lisbonne, et dans plusieurs cabinets d'avocats à Lisbonne, en pratique généraliste comme dans des départements consacrés à l'insolvabilité et au redressement des entreprises, au droit des sociétés, au droit du travail et au droit immobilier.",
            "J'exerce aujourd'hui à titre individuel et j'accompagne particuliers, familles et entreprises, aussi bien pour le conseil dans les décisions du quotidien que pour la représentation et le contentieux.",
            "Le portugais et le français sont mes langues maternelles, ce qui me permet de travailler et de communiquer directement dans les deux langues et de suivre des questions juridiques dans des contextes linguistiques et culturels différents. J'exerce également en anglais.",
            "Je crois en une pratique du droit proche et indépendante, fondée sur la rigueur juridique, une communication claire et la compréhension des besoins concrets de chaque personne et de chaque entreprise.",
        ],
        "photo_alt": "Kilian de Sousa Pinget, avocat francophone à Lisbonne et Viseu",
        "areas_kicker": "Domaines d'intervention et services",
        "areas_title": "Comment je peux vous aider",
        "areas_lead": "Chaque client mérite un conseil rigoureux et attentif dans le domaine qui le concerne directement. Voici comment je peux vous aider.",
        "areas_label": "Domaines d'intervention",
        "areas": [
            ("Droit du travail", "Contrats de travail, licenciements, indemnisations et conflits du travail, pour salariés comme pour employeurs."),
            ("Droit de la famille et des successions", "Divorce, autorité parentale, pensions alimentaires, partages, successions et testaments."),
            ("Droit immobilier et investissement étranger au Portugal", "Achat et vente de biens, baux, due diligence et accompagnement juridique des investisseurs étrangers au Portugal."),
            ("Droit commercial et des sociétés", "Constitution de sociétés, statuts, pactes d'associés, opérations sur le capital et contrats commerciaux."),
            ("Insolvabilité, redressement d'entreprises et recouvrement de créances", "Procédures d'insolvabilité, PER et PEAP, déclaration de créances et recouvrement judiciaire et amiable."),
            ("Nationalité, immigration et résidence", "Demandes de nationalité portugaise, titres de séjour, visas et regroupement familial."),
            ("Droit civil et contrats", "Rédaction, relecture et négociation de contrats, responsabilité civile et conseil au quotidien."),
            ("Contentieux civil", "Représentation devant les tribunaux et par les modes alternatifs de règlement des litiges, de la phase précontentieuse au jugement."),
        ],
        "services_label": "Autres services juridiques",
        "services": [
            "Préparation et formalisation de documents",
            "Légalisation de signatures",
            "Certification et authentification de documents",
            "Traductions et certification de traductions",
            "Déclarations RCBE",
            "Obtention de NIF / NIPC au Portugal",
            "Actes et procédures d'état civil, de registre foncier et de registre du commerce",
        ],
        "faq_kicker": "Questions fréquentes",
        "faq_title": "Ce que l'on souhaite savoir avant de prendre rendez-vous",
        "faq_lead": "Des réponses claires aux questions les plus fréquentes. Si la vôtre n'y figure pas, il suffit de m'envoyer un message.",
        "faq": [
            ("Comment puis-je vous contacter ?", ["Le premier contact peut se faire par téléphone ou par e-mail. Vous pouvez présenter brièvement la question que vous souhaitez éclaircir, afin que je puisse comprendre la nature du sujet et évaluer la meilleure suite à lui donner. Si nécessaire, une consultation peut être fixée pour une analyse plus approfondie."]),
            ("Faut-il prendre rendez-vous ?", ["Oui. Les consultations ont lieu sur rendez-vous, afin de réserver le temps nécessaire à l'analyse de chaque situation. Selon la nature du sujet et vos disponibilités, la consultation peut se dérouler au cabinet ou par visioconférence.", "Nous examinons ensemble votre situation. J'explique votre position juridique simplement et nous définissons les prochaines étapes réalistes."]),
            ("Puis-je avoir une consultation en visio ?", ["Oui. Les consultations peuvent avoir lieu au cabinet, par téléphone ou en visioconférence, selon votre préférence."]),
            ("Quels documents apporter à la première consultation ?", ["Cela dépend de la nature de la question. Dans la mesure du possible, il est utile de transmettre à l'avance les documents liés à la situation : contrats, correspondance, notifications, décisions ou tout autre élément pertinent.", "Ces informations permettent de préparer la consultation et de mieux comprendre le cadre juridique de votre question."]),
            ("Ai-je besoin d'un avocat spécialisé ?", ["Pas toujours. La plupart des questions juridiques courantes peuvent être traitées efficacement par un avocat généraliste. Si votre dossier exige un spécialiste, je vous le dirai honnêtement."]),
            ("Quels frais dois-je prévoir ?", ["Cela dépend du dossier. Les honoraires varient selon la complexité de la situation juridique, le temps de travail prévisible, le degré de responsabilité engagé, l'urgence et les délais de procédure éventuellement applicables. D'autres frais peuvent s'ajouter (documents, frais de justice, dépens, etc.) selon le cas. Je clarifie tout lors de la consultation initiale."]),
            ("Dans quelles langues les services sont-ils proposés ?", ["Les services juridiques sont proposés en portugais et en français, mes deux langues maternelles, ainsi qu'en anglais.", "La communication peut se faire entièrement dans la langue de votre choix, du premier contact jusqu'au suivi du dossier."]),
            ("Puis-je être accompagné sans résider au Portugal ?", ["Oui. Il est possible de suivre des questions juridiques liées au Portugal même lorsque le client réside à l'étranger.", "Grâce aux consultations par visioconférence et aux échanges par e-mail, de nombreux sujets peuvent être traités à distance, notamment en matière immobilière, contractuelle, successorale, de droit des sociétés et de nationalité. Lorsque la procédure le permet, l'accompagnement peut se faire sans déplacement au Portugal."]),
            ("Les informations et documents que je partage sont-ils confidentiels ?", ["Oui. L'activité d'avocat est soumise au secret professionnel, conformément au Statut de l'Ordre des Avocats portugais.", "Les informations et documents partagés dans le cadre de la relation professionnelle sont traités avec la confidentialité et la discrétion qu'exige l'exercice de la profession."]),
        ],
        "contact_kicker": "Contact",
        "contact_title": "La plupart des problèmes juridiques s'aggravent quand on tarde à agir",
        "contact_lead": "Appelez, envoyez un e-mail ou prenez rendez-vous au cabinet.",
        "office_lx": "Lisbonne, Portugal",
        "office_vs": "Viseu, Portugal",
        "by_appt": "Sur rendez-vous",
        "hours": "Du lundi au vendredi · 10h00–18h00",
        "map": "Voir sur la carte",
        "phone_note": "Disponible du lundi au vendredi, 10h00–18h00",
        "email_note": "Je réponds à chaque premier contact sous un jour ouvré.",
        "footer_nav": "Navigation",
        "footer_contact": "Contact",
        "rights": "Tous droits réservés.",
        "lang_label": "Langue",
    },
    "en": {
        "html_lang": "en",
        "title": "English-Speaking Lawyer in Lisbon and Viseu, Portugal · Kilian de Sousa Pinget",
        "description": "English and French-speaking lawyer in Lisbon and Viseu, Portugal: real estate, residency and Portuguese nationality, inheritance, family, employment and business law.",
        "role": "Lawyer",
        "nav": ["About", "Practice areas and services", "FAQ", "Contact"],
        "cta": "Book a consultation",
        "menu": "Menu",
        "hero_eyebrow": "English and French-speaking lawyer in Lisbon and Viseu, Portugal",
        "hero_title": ["Your rights.", "Your decisions.", "The legal advice to understand them."],
        "hero_points": [
            "I represent individuals, families and businesses in Portugal",
            "Based in Lisbon and Viseu",
            "Advice in English, Portuguese and French",
        ],
        "hero_cta2": "See practice areas",
        "facts": [
            ("Lawyer", "Portuguese Bar Association · Licence no. 67695L"),
            ("First contact", "A short initial call or email to understand your situation and confirm whether I can help. No paperwork, no commitment, just a straight answer.", "Free"),
            ("Consultations", "In person or by video call, by appointment.", "Monday to Friday · 10:00–18:00"),
        ],
        "about_kicker": "About",
        "about_title": "Portuguese lawyer, French and English-speaking",
        "degrees": [
            "Law degree (Licenciatura em Direito)",
            "Master's in Law and Legal Practice, specialising in Civil Law",
            "Postgraduate degree in Insolvency and Corporate Recovery Law",
        ],
        "about": [
            "Throughout my career I have worked in a range of legal and business settings: at a bank in Geneva, Switzerland, at an asset management company in Lisbon, and at several law firms in Lisbon, both in general practice and in departments dedicated to insolvency and corporate recovery, company law, employment law and real estate law.",
            "Today I run my own practice, advising individuals, families and businesses on everyday decisions as well as representing them in disputes and litigation.",
            "Portuguese and French are my native languages, so I can work and communicate directly in both and handle legal matters across different linguistic and cultural contexts. I also work in English.",
            "I believe in a close and independent practice, built on legal rigour, clear communication and an understanding of the real needs of each person and each business.",
        ],
        "photo_alt": "Kilian de Sousa Pinget, lawyer in Lisbon and Viseu, Portugal",
        "areas_kicker": "Practice areas and services",
        "areas_title": "How I can help",
        "areas_lead": "Every client deserves rigorous, dedicated advice in the area that affects them directly. Here is how I can help.",
        "areas_label": "Practice areas",
        "areas": [
            ("Employment Law", "Employment contracts, dismissals, compensation and workplace disputes, for employees and employers alike."),
            ("Family Law and Inheritance", "Divorce, parental responsibilities, child and spousal support, division of assets, inheritance and wills."),
            ("Real Estate and Foreign Investment in Portugal", "Buying and selling property, leases, due diligence and legal support for foreign investors in Portugal."),
            ("Commercial and Company Law", "Company formation, articles of association, shareholder agreements, corporate transactions and commercial contracts."),
            ("Insolvency, Corporate Recovery and Debt Recovery", "Insolvency proceedings, PER and PEAP, creditor claims and judicial and out-of-court debt collection."),
            ("Nationality, Immigration and Residency", "Portuguese nationality applications, residence permits, visas and family reunification."),
            ("Civil Law and Contracts", "Drafting, reviewing and negotiating contracts, civil liability and advice on everyday legal matters."),
            ("Civil Litigation", "Representation in court and in alternative dispute resolution, from pre-litigation to judgment."),
        ],
        "services_label": "Other legal services",
        "services": [
            "Preparation and execution of documents",
            "Signature certification",
            "Certification and authentication of documents",
            "Translations and certified translations",
            "RCBE (beneficial ownership) declarations",
            "Obtaining a Portuguese NIF / NIPC",
            "Civil, land and commercial registry procedures",
        ],
        "faq_kicker": "FAQ",
        "faq_title": "What most people want to know before booking a consultation",
        "faq_lead": "Clear answers to the most common questions. If yours isn't here, just send me a message.",
        "faq": [
            ("How can I get in touch?", ["The first contact can be made by phone or email. You can briefly describe the question you'd like to clarify, so I can understand the nature of the matter and the best way to proceed. Where needed, a consultation can be scheduled for a more detailed review."]),
            ("Do I need to book a consultation?", ["Yes. Consultations are by appointment, so the time needed to review each situation properly can be set aside. Depending on the matter and your availability, it can take place in person or by video call.", "We go through your situation together. I explain your legal position in plain language and we agree on realistic next steps."]),
            ("Can I have a consultation by video call?", ["Yes. Consultations can take place in person, by phone or by video call, whichever you prefer."]),
            ("What documents should I bring to the first consultation?", ["It depends on the matter. Where possible, it helps to send the relevant documents in advance, such as contracts, correspondence, notices, decisions or anything else related to your situation.", "This lets me prepare the consultation and better understand the legal framework of your question."]),
            ("Do I need a specialist lawyer?", ["Not always. Most common legal issues can be handled effectively by a general practice lawyer. If your case calls for a specialist, I will tell you honestly."]),
            ("What will it cost?", ["It depends on the case. Fees vary with the complexity of the matter, the expected hours of work, the level of responsibility involved, its urgency and any applicable procedural deadlines. There may be other costs, such as documents, court fees and legal expenses, depending on the case. I explain everything in the initial consultation."]),
            ("In which languages are services provided?", ["Legal services are provided in Portuguese and French, both my native languages, and also in English.", "Communication can take place entirely in the language you prefer, from the first contact through to the end of the matter."]),
            ("Can you help me if I don't live in Portugal?", ["Yes. Legal matters related to Portugal can be handled even when the client lives abroad.", "Through video consultations and email, many matters can be dealt with remotely, including real estate, contracts, company, inheritance and nationality matters. Where the process allows it, there is no need to travel to Portugal."]),
            ("Is the information and documentation I share confidential?", ["Yes. Lawyers are bound by professional secrecy under the Statute of the Portuguese Bar Association.", "Information and documents shared within the professional relationship are treated with the confidentiality and discretion that legal practice requires."]),
        ],
        "contact_kicker": "Contact",
        "contact_title": "Most legal problems get worse the longer you wait",
        "contact_lead": "Call, send an email or book an in-person appointment.",
        "office_lx": "Lisbon, Portugal",
        "office_vs": "Viseu, Portugal",
        "by_appt": "By appointment",
        "hours": "Monday to Friday · 10:00–18:00",
        "map": "View on map",
        "phone_note": "Available Monday to Friday, 10:00–18:00",
        "email_note": "I reply to every first contact within one business day.",
        "footer_nav": "Navigation",
        "footer_contact": "Contact",
        "rights": "All rights reserved.",
        "lang_label": "Language",
    },
}

IDS = ["sobre", "areas", "faq", "contactos"]

ICON = {
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 3.8l2.6-.3 1.6 4-2 1.5a11 11 0 005.2 5.2l1.5-2 4 1.6-.3 2.6a2 2 0 01-2 1.7A15.6 15.6 0 014.9 5.8a2 2 0 011.7-2z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5.5" width="17" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0113 0c0 5.4-6.5 11-6.5 11z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


def lang_switch(cur, prefix, privacy=False):
    items = []
    for code, short, name, path in LANGS:
        href = prefix + (path or "./") if path else (prefix or "./")
        if privacy:
            href = prefix + path + PRIV_FILES[code]
        cur_attr = ' aria-current="true"' if code == cur else ""
        items.append(f'<a href="{href}" hreflang="{code}" lang="{code}" title="{name}"{cur_attr}>{short}</a>')
    return "".join(items)


def hero_html(c, a, variant="v0"):
    points = "".join(f"<li>{ICON['check']}<span>{escape(p)}</span></li>" for p in c["hero_points"])
    facts = []
    for f in c["facts"]:
        tag = f'<span class="tag">{escape(f[2])}</span>' if len(f) > 2 else ""
        facts.append(f'<div class="fact"><h3>{escape(f[0])}</h3><p>{escape(f[1])}</p>{tag}</div>')
    title = f'<span class="hero-eyebrow">{escape(c["hero_eyebrow"])}</span>' + "".join(f"<span>{escape(l)}</span>" for l in c["hero_title"])
    return f"""    <section class="hero hero--{variant}">
      <img class="hero-mark" src="{a}monogram-white.webp" alt="" aria-hidden="true">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <h1>{title}</h1>
          <ul class="hero-points">{points}</ul>
          <div class="hero-actions">
            <a class="btn btn-light" href="#contactos">{escape(c['cta'])} {ICON['arrow']}</a>
            <a class="btn btn-ghost" href="#areas">{escape(c['hero_cta2'])}</a>
          </div>
        </div>
        <div class="hero-logo"><img src="{a}monogram-white.webp" alt="" aria-hidden="true"></div>
      </div>
      <div class="wrap hero-facts"><div class="facts">{''.join(facts)}</div></div>
    </section>"""


VARIANTS = [
    ("v0", "Atual", "Logótipo visível à direita e as três informações numa faixa logo abaixo dos botões."),
    ("v1", "Opção 1 · Monograma grande", "Monograma grande e suave ao fundo, como no onepage; informações numa barra translúcida com divisórias na base."),
    ("v2", "Opção 2 · Dividido", "Texto no verde escuro e logótipo num painel claro à direita; informações numa faixa branca por baixo."),
    ("v3", "Opção 3 · Centrado", "Tudo centrado, monograma ao fundo; informações em linha, compactas, logo abaixo dos botões."),
]


def options_page():
    c = CONTENT["pt"]
    a = "assets/"
    blocks = "".join(
        f'<div class="opt-label"><div class="wrap"><strong>{escape(n)}</strong><span>{escape(d)}</span></div></div>{hero_html(c, a, v)}'
        for v, n, d in VARIANTS
    )
    return f"""<!doctype html>
<html lang="pt-PT">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Opções do topo · Kilian de Sousa Pinget</title>
  <meta name="robots" content="noindex">
  <link rel="icon" href="{a}favicon.png">
  <link href="https://fonts.googleapis.com/css2?family=Rethink+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{a}styles.css">
</head>
<body class="compare">
  <div class="opt-intro"><div class="wrap"><h1>Opções para o topo do site</h1><p>Quatro formas de mostrar o título, os botões e as três informações (cédula, primeiro contacto, atendimento). Escolha uma e eu aplico nas três línguas. <a href="./">Voltar ao site</a></p></div></div>
  {blocks}
</body>
</html>
"""


def structured_data(code, url):
    """Dados estruturados schema.org (LegalService + Person) para o Google."""
    c = CONTENT[code]
    person = {
        "@type": "Person",
        "@id": SITE + "#kilian",
        "name": "Kilian de Sousa Pinget",
        "jobTitle": c["role"],
        "image": SITE + "assets/kilian-pinget.webp",
        "url": SITE,
        "telephone": PHONE.replace(" ", ""),
        "email": EMAIL,
        "knowsLanguage": ["pt", "fr", "en"],
        "hasCredential": {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "Cédula profissional 67695L",
            "recognizedBy": {"@type": "Organization", "name": "Ordem dos Advogados", "url": "https://portal.oa.pt/"},
        },
    }
    office = {
        "@type": "LegalService",
        "@id": SITE + "#escritorio",
        "name": "Kilian de Sousa Pinget · " + c["role"],
        "description": c["description"],
        "url": url,
        "logo": SITE + "assets/favicon.png",
        "image": SITE + "assets/og-image.jpg",
        "telephone": PHONE.replace(" ", ""),
        "email": EMAIL,
        "founder": {"@id": SITE + "#kilian"},
        "employee": {"@id": SITE + "#kilian"},
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Avenida Engenheiro Duarte Pacheco, Torre 2, Piso 7, Escritório 9, Amoreiras",
            "postalCode": "1070-103",
            "addressLocality": "Lisboa",
            "addressCountry": "PT",
        },
        "areaServed": [
            {"@type": "City", "name": "Lisboa"},
            {"@type": "City", "name": "Viseu"},
            {"@type": "Country", "name": "Portugal"},
        ],
        "availableLanguage": ["Portuguese", "French", "English"],
        "knowsAbout": [t for t, _ in c["areas"]],
        "openingHoursSpecification": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
            "opens": "10:00",
            "closes": "18:00",
        },
        "inLanguage": c["html_lang"],
    }
    data = {"@context": "https://schema.org", "@graph": [office, person]}
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def sitemap():
    """sitemap.xml com as três línguas ligadas entre si (as páginas de privacidade ficam de fora: são noindex)."""
    links = "".join(
        f'\n    <xhtml:link rel="alternate" hreflang="{lc}" href="{SITE}{p}"/>' for lc, _, _, p in LANGS
    ) + f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}"/>'
    today = date.today().isoformat()
    urls = "".join(
        f"\n  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{today}</lastmod>{links}\n  </url>" for _, _, _, p in LANGS
    )
    urls += "".join(
        f"\n  <url>\n    <loc>{SITE}fr/{g['slug']}/</loc>\n    <lastmod>{today}</lastmod>\n  </url>" for g in GUIDES
    )
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">'
            f"{urls}\n</urlset>\n")


def page(code):
    c = CONTENT[code]
    depth = "" if code == "pt" else "../"
    a = depth + "assets/"
    nav = "".join(f'<a href="#{i}">{escape(t)}</a>' for i, t in zip(IDS, c["nav"]))
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{lc}" href="{SITE}{p}">' for lc, _, _, p in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}">'
    url = SITE + dict((l, p) for l, _, _, p in LANGS)[code]
    og_alt = "".join(
        f'\n  <meta property="og:locale:alternate" content="{OG_LOCALE[lc]}">' for lc, *_ in LANGS if lc != code)
    points = "".join(f"<li>{ICON['check']}<span>{escape(p)}</span></li>" for p in c["hero_points"])

    facts = []
    for f in c["facts"]:
        tag = f'<span class="tag">{escape(f[2])}</span>' if len(f) > 2 else ""
        facts.append(f'<div class="fact"><h3>{escape(f[0])}</h3><p>{escape(f[1])}</p>{tag}</div>')

    degrees = "".join(f"<li>{escape(d)}</li>" for d in c["degrees"])
    about = "".join(f"<p>{p}</p>" for p in c["about"])
    guide_by_area = {g["area"]: g for g in GUIDES} if code == "fr" else {}
    areas = "".join(
        f'<li class="area reveal"><span class="num">{n:02d}</span><h4>{escape(t)}</h4><p>{escape(d)}'
        + (f' <a class="area-link" href="{guide_by_area[n - 1]["slug"]}/">{escape(GUIDE_LABELS["read_guide"])} →</a>'
           if n - 1 in guide_by_area else "")
        + "</p></li>"
        for n, (t, d) in enumerate(c["areas"], 1)
    )
    services = "".join(
        f'<li><span class="num">{n:02d}</span><span>{escape(s)}</span></li>' for n, s in enumerate(c["services"], 1)
    )
    faq = "".join(
        f'<details class="qa"><summary><span>{escape(q)}</span><i aria-hidden="true"></i></summary>'
        f'<div class="answer">{"".join(f"<p>{escape(p)}</p>" for p in ps)}</div></details>'
        for q, ps in c["faq"]
    )
    foot_nav = "".join(f'<li><a href="#{i}">{escape(t)}</a></li>' for i, t in zip(IDS, c["nav"]))

    return f"""<!doctype html>
<html lang="{c['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(c['title'])}</title>
  <meta name="description" content="{escape(c['description'])}">
  <meta name="theme-color" content="#13221d">
  <link rel="canonical" href="{url}">
{alternates}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Kilian de Sousa Pinget · {escape(c['role'])}">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{escape(c['title'])}">
  <meta property="og:description" content="{escape(c['description'])}">
  <meta property="og:locale" content="{OG_LOCALE[code]}">{og_alt}
  <meta property="og:image" content="{SITE}assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Kilian de Sousa Pinget · Advogado · Avocat · Lawyer">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a}favicon.png">
  <link rel="apple-touch-icon" href="{a}favicon.png">
  <script type="application/ld+json">{structured_data(code, url)}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Rethink+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{a}styles.css">
</head>
<body>
  <a class="skip" href="#main">↓</a>
  <header class="site-header" id="top">
    <div class="bar">
      <a class="brand" href="#top" aria-label="Kilian de Sousa Pinget">
        <img src="{a}monogram-green.webp" alt="" width="22" height="31">
        <span>Kilian de Sousa Pinget <em>· {escape(c['role'])}</em></span>
      </a>
      <nav class="nav" id="nav" aria-label="{escape(c['menu'])}">{nav}</nav>
      <div class="bar-end">
        <div class="lang" role="group" aria-label="{escape(c['lang_label'])}">{lang_switch(code, depth)}</div>
        <a class="btn btn-dark btn-sm" href="#contactos">{escape(c['cta'])}</a>
        <button class="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="{escape(c['menu'])}"><span></span><span></span></button>
      </div>
    </div>
  </header>

  <main id="main">
{hero_html(c, a)}

    <section class="section about" id="sobre">
      <div class="wrap about-grid">
        <figure class="portrait reveal">
          <img src="{a}kilian-pinget.webp" alt="{escape(c['photo_alt'])}" width="1119" height="1092" loading="lazy">
        </figure>
        <div class="about-copy">
          <p class="kicker">{escape(c['about_kicker'])}</p>
          <h2 class="about-title">{escape(c['about_title'])}</h2>
          <ul class="degrees">{degrees}</ul>
          <div class="prose">{about}</div>
        </div>
      </div>
    </section>

    <section class="section areas" id="areas">
      <div class="wrap">
        <div class="section-head">
          <p class="kicker">{escape(c['areas_kicker'])}</p>
          <h2>{escape(c['areas_title'])}</h2>
          <p class="lead">{escape(c['areas_lead'])}</p>
        </div>
        <h3 class="label">{escape(c['areas_label'])}</h3>
        <ol class="area-grid">{areas}</ol>
        <div class="services">
          <h3 class="label">{escape(c['services_label'])}</h3>
          <ol class="service-list">{services}</ol>
        </div>
      </div>
    </section>

    <section class="section faq" id="faq">
      <div class="wrap faq-grid">
        <div class="section-head sticky">
          <p class="kicker">{escape(c['faq_kicker'])}</p>
          <h2>{escape(c['faq_title'])}</h2>
          <p class="lead">{escape(c['faq_lead'])}</p>
        </div>
        <div class="qa-list">{faq}</div>
      </div>
    </section>

    <section class="section contact" id="contactos">
      <img class="contact-mark" src="{a}monogram-white.webp" alt="" aria-hidden="true">
      <div class="wrap contact-grid">
        <div class="section-head">
          <p class="kicker">{escape(c['contact_kicker'])}</p>
          <h2>{escape(c['contact_title'])}</h2>
          <p class="lead">{escape(c['contact_lead'])}</p>
          <div class="contact-quick">
            <a class="btn btn-light" href="{PHONE_HREF}">{ICON['phone']} {PHONE}</a>
            <a class="btn btn-ghost" href="mailto:{EMAIL}">{ICON['mail']} {EMAIL}</a>
          </div>
        </div>
        <div class="cards">
          <div class="card">{ICON['pin']}<div><h3>{escape(c['office_lx'])}</h3><p>{escape(ADDRESS_LX)}</p><p class="muted">{escape(c['by_appt'])} · {escape(c['hours'])}</p><a class="link" href="{MAPS_LX}" target="_blank" rel="noopener">{escape(c['map'])} {ICON['arrow']}</a></div></div>
          <div class="card">{ICON['pin']}<div><h3>{escape(c['office_vs'])}</h3><p class="muted">{escape(c['by_appt'])} · {escape(c['hours'])}</p></div></div>
          <a class="card card-link" href="{PHONE_HREF}">{ICON['phone']}<div><h3>{PHONE}</h3><p class="muted">{escape(c['phone_note'])}</p></div></a>
          <a class="card card-link" href="mailto:{EMAIL}">{ICON['mail']}<div><h3>{EMAIL}</h3><p class="muted">{escape(c['email_note'])}</p></div></a>
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <div class="wrap foot-grid">
      <div class="foot-brand">
        <img src="{a}logo-full-green.webp" alt="Kilian de Sousa Pinget · Advogado · Avocat · Lawyer" width="160" height="230" loading="lazy">
      </div>
      <div><h4>{escape(c['footer_nav'])}</h4><ul>{foot_nav}</ul></div>
      <div><h4>{escape(c['footer_contact'])}</h4><ul><li><a href="{PHONE_HREF}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Lisboa · Viseu</li></ul></div>
      <div><h4>{escape(c['lang_label'])}</h4><div class="lang lang-foot">{lang_switch(code, depth)}</div></div>
    </div>
    <div class="wrap foot-base"><span>© 2026 Kilian de Sousa Pinget. {escape(c['rights'])}</span><span><a href="{PRIV_FILES[code]}">{escape(PRIVACY[code]['link'])}</a> · Ordem dos Advogados · Cédula 67695L</span></div>
  </footer>
  <script src="{a}site.js" defer></script>
</body>
</html>
"""


def render_block(text):
    text = text.format(email=EMAIL, phone=PHONE, address=ADDRESS_LX)
    return escape(text).replace(escape(EMAIL), f'<a href="mailto:{EMAIL}">{EMAIL}</a>').replace(
        "www.cnpd.pt", '<a href="https://www.cnpd.pt" target="_blank" rel="noopener">www.cnpd.pt</a>')


def privacy_page(code):
    c, pv = CONTENT[code], PRIVACY[code]
    depth = "" if code == "pt" else "../"
    a = depth + "assets/"
    home = "./"
    body = []
    for title, blocks in pv["sections"]:
        html, items = [f"<h2>{escape(title)}</h2>"], []
        for b in blocks + [""]:
            if b.startswith("- "):
                items.append(f"<li>{render_block(b[2:])}</li>")
                continue
            if items:
                html.append(f"<ul>{''.join(items)}</ul>"); items = []
            if b:
                html.append(f"<p>{render_block(b)}</p>")
        body.append(f'<section>{"".join(html)}</section>')
    alternates = "\n".join(
        f'  <link rel="alternate" hreflang="{lc}" href="{depth}{p}{PRIV_FILES[lc]}">' for lc, _, _, p in LANGS)
    return f"""<!doctype html>
<html lang="{c['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(pv['title'])} · Kilian de Sousa Pinget</title>
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#13221d">
{alternates}
  <link rel="icon" href="{a}favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Rethink+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{a}styles.css">
</head>
<body class="legal-page">
  <header class="site-header" id="top">
    <div class="bar">
      <a class="brand" href="{home}" aria-label="Kilian de Sousa Pinget">
        <img src="{a}monogram-green.webp" alt="" width="22" height="31">
        <span>Kilian de Sousa Pinget <em>· {escape(c['role'])}</em></span>
      </a>
      <div class="bar-end" style="margin-left:auto">
        <div class="lang" role="group" aria-label="{escape(c['lang_label'])}">{lang_switch(code, depth, privacy=True)}</div>
        <a class="btn btn-dark btn-sm legal-back" href="{home}">{escape(pv['back'])}</a>
      </div>
    </div>
  </header>
  <main id="main" class="legal">
    <div class="wrap legal-wrap">
      <p class="kicker">Kilian de Sousa Pinget</p>
      <h1>{escape(pv['title'])}</h1>
      <p class="legal-date">{escape(pv['updated'])}: {UPDATED[code]}</p>
      <p class="lead">{escape(pv['intro'])}</p>
      {''.join(body)}
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap foot-base"><span>© 2026 Kilian de Sousa Pinget. {escape(c['rights'])}</span><span><a href="{home}">{escape(pv['back'])}</a> · Ordem dos Advogados · Cédula 67695L</span></div>
  </footer>
  <script src="{a}site.js" defer></script>
</body>
</html>
"""


def guide_blocks(blocks):
    html, items = [], []
    for b in blocks + [""]:
        if b.startswith("- "):
            items.append(f"<li>{escape(b[2:])}</li>")
            continue
        if items:
            html.append(f"<ul>{''.join(items)}</ul>"); items = []
        if b:
            html.append(f"<p>{escape(b)}</p>")
    return "".join(html)


def guide_page(g):
    """Página de guia em francês: fr/<slug>/index.html."""
    code, c, L = "fr", CONTENT["fr"], GUIDE_LABELS
    depth = "../../"
    a = depth + "assets/"
    home = "../"
    url = f"{SITE}fr/{g['slug']}/"
    body = "".join(f'<section><h2>{escape(t)}</h2>{guide_blocks(bl)}</section>' for t, bl in g["sections"])
    others = "".join(f'<li><a href="../{o["slug"]}/">{escape(o["title"])}</a></li>' for o in GUIDES if o is not g)
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": g["title"],
                "description": g["description"],
                "inLanguage": "fr",
                "url": url,
                "mainEntityOfPage": url,
                "image": SITE + "assets/og-image.jpg",
                "author": {"@type": "Person", "@id": SITE + "#kilian", "name": "Kilian de Sousa Pinget",
                           "jobTitle": c["role"], "url": SITE + "fr/"},
                "publisher": {"@id": SITE + "#escritorio"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Kilian de Sousa Pinget · Avocat", "item": SITE + "fr/"},
                    {"@type": "ListItem", "position": 2, "name": g["title"], "item": url},
                ],
            },
        ],
    }
    ld_json = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(g['seo_title'])}</title>
  <meta name="description" content="{escape(g['description'])}">
  <meta name="theme-color" content="#13221d">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Kilian de Sousa Pinget · Avocat">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{escape(g['title'])}">
  <meta property="og:description" content="{escape(g['description'])}">
  <meta property="og:locale" content="fr_FR">
  <meta property="og:image" content="{SITE}assets/og-image.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{a}favicon.png">
  <link rel="apple-touch-icon" href="{a}favicon.png">
  <script type="application/ld+json">{ld_json}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Rethink+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{a}styles.css">
</head>
<body class="legal-page guide-page">
  <header class="site-header" id="top">
    <div class="bar">
      <a class="brand" href="{home}" aria-label="Kilian de Sousa Pinget">
        <img src="{a}monogram-green.webp" alt="" width="22" height="31">
        <span>Kilian de Sousa Pinget <em>· {escape(c['role'])}</em></span>
      </a>
      <div class="bar-end" style="margin-left:auto">
        <a class="btn btn-dark btn-sm" href="{home}#contactos">{escape(c['cta'])}</a>
      </div>
    </div>
  </header>
  <main id="main" class="legal">
    <div class="wrap legal-wrap">
      <nav class="crumbs" aria-label="Fil d'Ariane"><a href="{home}">Accueil</a> <span aria-hidden="true">/</span> {escape(L['guides_title'])}</nav>
      <p class="kicker">{escape(g['kicker'])}</p>
      <h1>{escape(g['title'])}</h1>
      <p class="legal-date">Par Kilian de Sousa Pinget, avocat au Portugal (Ordre des Avocats, n.º 67695L)</p>
      <p class="lead">{escape(g['lead'])}</p>
      {body}
      <aside class="guide-cta">
        <h2>{escape(L['cta_title'])}</h2>
        <p>{escape(L['cta_text'])}</p>
        <div class="guide-cta-actions">
          <a class="btn btn-light" href="{home}#contactos">{escape(L['cta_btn'])} {ICON['arrow']}</a>
          <a class="btn btn-ghost" href="{PHONE_HREF}">{ICON['phone']} {escape(PHONE)}</a>
        </div>
      </aside>
      <p class="guide-note">{escape(L['disclaimer'])}</p>
      <section class="guide-more"><h2>{escape(L['other_guides'])}</h2><ul>{others}</ul></section>
    </div>
  </main>
  <footer class="site-footer">
    <div class="wrap foot-base"><span>© 2026 Kilian de Sousa Pinget. {escape(c['rights'])}</span><span><a href="{home}">{escape(L['back_home'])}</a> · Ordre des Avocats portugais · 67695L</span></div>
  </footer>
  <script src="{a}site.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    for g in GUIDES:
        gout = ROOT / "fr" / g["slug"] / "index.html"
        gout.parent.mkdir(parents=True, exist_ok=True)
        gout.write_text(guide_page(g), encoding="utf-8")
        print("ok", gout.relative_to(ROOT))
    for code, _, _, path in LANGS:
        out = ROOT / path / "index.html" if path else ROOT / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(code), encoding="utf-8")
        print("ok", out.relative_to(ROOT))
        pout = out.parent / PRIV_FILES[code]
        pout.write_text(privacy_page(code), encoding="utf-8")
        print("ok", pout.relative_to(ROOT))
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print("ok sitemap.xml")
