"""Read logic for CV landing page content."""

from typing import Any

# Médias servis en local (voir `static/images/` et `static/videos/`) pour le même
# rendu que le projet d’origine sans dépendre du blob Vercel.
_STATIC_IMG = "/static/images"
_STATIC_VID = "/static/videos"


def get_landing_page_content() -> dict[str, Any]:
    """Return structured content for Jérémy DIDIER — CV portfolio landing page."""
    return {
        "meta": {
            "title": "Jérémy DIDIER — Développeur Full stack",
            "description": (
                "Portfolio de Jérémy DIDIER, développeur Full stack. "
                "Technology of our future. Python, Django, Angular, Vue.js."
            ),
        },
        "brand": {
            "name": "Jérémy DIDIER",
            "suffix": "CV",
        },
        "navigation": {
            "links": [
                {"name": "Profil", "href": "#features"},
                {"name": "Formation", "href": "#how-it-works"},
                {"name": "Expériences", "href": "#infra"},
                {"name": "Compétences", "href": "#integrations"},
                {"name": "Atouts", "href": "#security"},
                {"name": "Contact", "href": "#contact"},
            ],
            "signInLabel": "LinkedIn",
            "signInHref": "https://www.linkedin.com/in/jeremy-didier",
            "ctaLabel": "Me contacter",
            "ctaHref": "mailto:jeremy.didier77@gmail.com",
        },
        "hero": {
            "eyebrow": "Technology of our future.",
            "headline": ["Jérémy DIDIER", "Développeur Full stack —"],
            "rotatingWords": ["Python", "Django", "Angular", "Docker"],
            "videoUrl": f"{_STATIC_VID}/bg-hero.mp4",
            "stats": [
                {"value": "29 ans", "label": "âge"},
                {"value": "6+", "label": "années d'expérience"},
                {"value": "Full stack", "label": "spécialisation"},
            ],
        },
        "features": {
            "eyebrow": "Profil",
            "title": ["Optimisme,", "persévérance."],
            "subtitle": (
                "Je prends chaque chose avec optimisme, il y a toujours un moyen de "
                "s'améliorer et c'est grâce à certains échecs que nous progressons. "
                "Il suffit de ne pas abandonner."
            ),
            "items": [
                {
                    "number": "01",
                    "title": "Développeur Full stack",
                    "description": (
                        "Ingénieur d'études et développements chez Hitpart. Analyse du "
                        "besoin, estimation, développement from scratch, méthode Agile, "
                        "Docker, migrations et design patterns."
                    ),
                    "stats": {"value": "TH", "label": "Travailleur handicapé — RQTH"},
                },
            ],
            "imageUrl": f"{_STATIC_IMG}/features-side.png",
        },
        "howItWorks": {
            "eyebrow": "Formation",
            "title": ["Apprendre.", "Construire.", "Évoluer."],
            "treeImageUrl": f"{_STATIC_IMG}/tree.png",
            "steps": [
                {
                    "number": "01",
                    "title": "IA",
                    "subtitle": "3W Academy Paris",
                    "description": (
                        "Développeur en Intelligence Artificielle (RNCP niveau 6, Bac+3). "
                        "Oct. 2021 — Sept. 2022. Python, Pandas, NumPy, Agile, Keras."
                    ),
                },
                {
                    "number": "02",
                    "title": "Soft Skills",
                    "subtitle": "ESILV La Défense",
                    "description": (
                        "Déc. 2017 — Avr. 2018. Projet professionnel, communication écrite "
                        "et orale, travail en équipe, initiation à la gestion de projet."
                    ),
                },
                {
                    "number": "03",
                    "title": "Web",
                    "subtitle": "3W Academy Paris",
                    "description": (
                        "Intégrateur et développeur WEB (RNCP niveau 5, Bac+2). "
                        "Août — Nov. 2017. HTML, CSS, Bootstrap, MySQL, PHP, JavaScript."
                    ),
                },
            ],
        },
        "infrastructure": {
            "eyebrow": "Expériences professionnelles",
            "title": ["Un parcours,", "qui avance."],
            "description": (
                "Du développement web à l'ingénierie full stack et à l'IA : "
                "chef de projet, consultant et autodidacte sur des stacks variées."
            ),
            "globeImageUrl": f"{_STATIC_IMG}/world.png",
            "mainStat": {"value": "4", "label": "expériences clés"},
            "mainStatDescription": (
                "Postes en ESN, agence digitale et événementiel, "
                "avec montée en responsabilité progressive."
            ),
            "sideStats": [
                {"value": "2022", "label": "Hitpart — en cours"},
                {"value": "Agile", "label": "Méthode de travail"},
            ],
            "regions": [
                {
                    "name": "Hitpart — Montrouge",
                    "nodes": "Ingénieur études & dev",
                    "status": "depuis déc. 2022",
                },
                {
                    "name": "Factoria — Boulogne",
                    "nodes": "Full-Stack / Chef de projet",
                    "status": "2021 — 2022",
                },
                {
                    "name": "IWI Event — Paris",
                    "nodes": "Développeur informatique",
                    "status": "2019 — 2020",
                },
                {
                    "name": "Digifactory — Paris",
                    "nodes": "Dev web — Chef de projet",
                    "status": "2018",
                },
            ],
        },
        "metrics": {
            "eyebrow": "LIVE",
            "title": ["Parcours", "en chiffres."],
            "graphImageUrl": f"{_STATIC_IMG}/metrics-graph.png",
            "items": [
                {
                    "value": 29,
                    "suffix": " ans",
                    "prefix": "",
                    "label": "Âge",
                    "sublabel": "né en 1996",
                },
                {
                    "value": 6,
                    "suffix": "+",
                    "prefix": "",
                    "label": "Années d'expérience",
                    "sublabel": "développement web & full stack",
                },
                {
                    "value": 20,
                    "suffix": "+",
                    "prefix": "",
                    "label": "Technologies",
                    "sublabel": "front, back, DevOps & IA",
                },
            ],
            "models": [
                "Python",
                "Django",
                "Angular",
                "Vue.js",
                "Symfony",
                "Docker",
                "Git",
                "Jira",
            ],
        },
        "integrations": {
            "eyebrow": "Compétences",
            "title": ["Maîtriser", "la stack."],
            "description": (
                "Front-end, back-end, CMS, IDE et outils de gestion de projet : "
                "un profil polyvalent orienté livraison et qualité."
            ),
            "bannerImageUrl": f"{_STATIC_IMG}/connection.png",
            "items": [
                {"name": "Python", "category": "Back-end"},
                {"name": "Django", "category": "Back-end"},
                {"name": "Angular", "category": "Front-end"},
                {"name": "Vue.js", "category": "Front-end"},
                {"name": "Symfony", "category": "Back-end"},
                {"name": "Docker", "category": "DevOps"},
                {"name": "Git", "category": "Outils"},
                {"name": "Jira", "category": "Agile"},
                {"name": "PHP", "category": "Back-end"},
                {"name": "MySQL", "category": "BDD"},
                {"name": "TypeScript", "category": "Front-end"},
                {"name": "WordPress", "category": "CMS"},
            ],
            "stats": [
                {"value": "15+", "label": "Technologies"},
                {"value": "Agile", "label": "Trello & Jira"},
                {"value": "RNCP", "label": "Bac+2 & Bac+3"},
            ],
            "footerLink": "Voir le détail des compétences",
        },
        "security": {
            "eyebrow": "Atouts",
            "title": ["Persévérer,", "relever le défi."],
            "description": (
                "Des qualités humaines qui nourrissent ma rigueur technique "
                "et ma capacité à tenir les engagements projet."
            ),
            "highlightTitle": "Active protection",
            "highlightValue": "0",
            "highlightLabel": "Security incidents this year",
            "features": [
                {
                    "title": "Persévérance",
                    "description": (
                        "Je ne suis pas du genre à laisser tomber : si je n'y arrive pas, "
                        "je m'accroche jusqu'à la réussite."
                    ),
                    "image": f"{_STATIC_IMG}/isolated.png",
                },
                {
                    "title": "Challenge",
                    "description": (
                        "J'aime les défis qui me poussent plus loin et plus haut — "
                        "une grande source de motivation."
                    ),
                    "image": f"{_STATIC_IMG}/encrypted.png",
                },
                {
                    "title": "Autodidacte",
                    "description": (
                        "Curiosité constante : nouvelles stacks, IA, plantUML, "
                        "prompt engineering et veille technologique."
                    ),
                    "image": f"{_STATIC_IMG}/audit.png",
                },
                {
                    "title": "Centres d'intérêt",
                    "description": (
                        "Escalade — goût du défi. Urbex — exploration et "
                        "observation attentive des environnements."
                    ),
                    "image": f"{_STATIC_IMG}/permissions.png",
                },
            ],
            "certifications": ["Agile", "Design patterns", "Gestion de projet", "Permis B"],
        },
        "developers": {
            "eyebrow": "Stack Hitpart",
            "title": ["Code.", "Concevoir.", "Livrer."],
            "description": (
                "Angular, Python, Django, Symfony, Docker, Git, Jira, TypeScript, "
                "plantUML, contextualisation LLM et prompt engineering."
            ),
            "imageUrl": f"{_STATIC_IMG}/developers-side.png",
            "features": [
                {
                    "title": "Convertisseur plantUML",
                    "description": "Développement d'un convertisseur de langage / plantUML.",
                },
                {
                    "title": "Contextualisation LLM",
                    "description": "Prompt engineering et optimisation de prompts.",
                },
                {
                    "title": "Environnements",
                    "description": "Mise en place Docker, venv et pipelines de migration.",
                },
                {
                    "title": "Design patterns",
                    "description": "Conception logicielle et gestionnaire de Ko.",
                },
            ],
        },
        "testimonials": {
            "eyebrow": "Profil",
            "title": "Ce qui me définit.",
            "titleMuted": " au travail.",
            "items": [
                {
                    "quote": (
                        "Je prends chaque chose avec optimisme, il y a toujours un moyen "
                        "de s'améliorer et c'est grâce à certains échecs que nous progressons. "
                        "Il suffit de ne pas abandonner."
                    ),
                    "author": "Jérémy DIDIER",
                    "role": "Développeur Full stack",
                    "company": "Hitpart",
                    "metric": {"value": "2022", "label": "Poste actuel"},
                },
                {
                    "quote": (
                        "Création de projets from scratch, responsable de projet et "
                        "amélioration d'outils internes chez Factoria."
                    ),
                    "author": "Jérémy DIDIER",
                    "role": "Chef de projet",
                    "company": "Factoria",
                    "metric": {"value": "Vue.js", "label": "Stack principale"},
                },
                {
                    "quote": (
                        "Participation à l'effort d'innovation, gabarits d'emailing et "
                        "intégration d'applications web chez IWI Event."
                    ),
                    "author": "Jérémy DIDIER",
                    "role": "Développeur informatique",
                    "company": "IWI Event",
                    "metric": {"value": "AngularJS", "label": "Intégration web"},
                },
                {
                    "quote": (
                        "Intégration HTML/CSS, assistance technique en événementiel et "
                        "gestion de projet chez Digifactory."
                    ),
                    "author": "Jérémy DIDIER",
                    "role": "Chargé de projet",
                    "company": "Digifactory",
                    "metric": {"value": "PHP", "label": "Stack web"},
                },
            ],
        },
        "pricing": {
            "eyebrow": "Contact",
            "title": ["Restons", "en lien."],
            "whaleImageUrl": f"{_STATIC_IMG}/whale.png",
            "plans": [
                {
                    "name": "Email",
                    "description": "Pour un échange professionnel",
                    "displayValue": "jeremy.didier77@gmail.com",
                    "price": {"monthly": None, "annual": None},
                    "features": [
                        "Réponse sous 48h ouvrées",
                        "Disponible pour mission ou CDI",
                        "Profil Full stack & IA",
                    ],
                    "cta": "Envoyer un email",
                    "ctaHref": "mailto:jeremy.didier77@gmail.com",
                    "highlight": False,
                },
                {
                    "name": "Téléphone",
                    "description": "Joignable directement",
                    "displayValue": "06 77 18 33 49",
                    "price": {"monthly": None, "annual": None},
                    "features": [
                        "Appels sur rendez-vous",
                        "Permis B — mobile",
                        "Neuilly-Saint-Front (02)",
                    ],
                    "cta": "Appeler",
                    "ctaHref": "tel:+33677183349",
                    "highlight": True,
                },
                {
                    "name": "Adresse",
                    "description": "Basé dans l'Aisne",
                    "displayValue": "02470 Neuilly-Saint-Front",
                    "price": {"monthly": None, "annual": None},
                    "features": [
                        "15 rue René Roy",
                        "Télétravail & sur site",
                        "Île-de-France & remote",
                    ],
                    "cta": "Voir sur Maps",
                    "ctaHref": "https://maps.google.com/?q=15+rue+René+Roy+02470+Neuilly-Saint-Front",
                    "highlight": False,
                },
            ],
            "footerNotes": [
                "Travailleur handicapé (RQTH)",
                "Disponible pour missions",
                "Stack Python / Django / Angular",
            ],
            "footerLink": "Télécharger le CV PDF",
            "footerLinkHref": "mailto:jeremy.didier77@gmail.com?subject=Demande%20CV%20Jérémy%20DIDIER",
        },
        "cta": {
            "title": ["Prêt à", "collaborer ?"],
            "description": (
                "Développeur Full stack, orienté qualité, Agile et innovation. "
                "Discutons de votre prochain projet."
            ),
            "primaryCta": "Me contacter par email",
            "primaryHref": "mailto:jeremy.didier77@gmail.com",
            "secondaryCta": "Appeler",
            "secondaryHref": "tel:+33677183349",
            "note": "29 ans — Permis B — RQTH",
            "bridgeImageUrl": f"{_STATIC_IMG}/bridge.png",
        },
        "footer": {
            "bannerImageUrl": f"{_STATIC_IMG}/footer-banner.png",
            "tagline": (
                "Jérémy DIDIER — Développeur Full stack. Technology of our future. "
                "Python, Django, Angular, Docker."
            ),
            "statusLabel": "Disponible pour opportunités",
            "links": {
                "Parcours": [
                    {"name": "Profil", "href": "#features"},
                    {"name": "Formation", "href": "#how-it-works"},
                    {"name": "Expériences", "href": "#infra"},
                    {"name": "Compétences", "href": "#integrations"},
                ],
                "Expertise": [
                    {"name": "Stack technique", "href": "#developers"},
                    {"name": "Atouts", "href": "#security"},
                    {"name": "Profil détaillé", "href": "#testimonials"},
                    {"name": "Contact", "href": "#contact"},
                ],
                "Contact": [
                    {
                        "name": "jeremy.didier77@gmail.com",
                        "href": "mailto:jeremy.didier77@gmail.com",
                    },
                    {"name": "06 77 18 33 49", "href": "tel:+33677183349"},
                    {"name": "Neuilly-Saint-Front", "href": "#contact"},
                ],
                "Infos": [
                    {"name": "29 ans", "href": "#"},
                    {"name": "Permis B", "href": "#"},
                    {"name": "RQTH", "href": "#"},
                    {"name": "Photoshop / Movie Maker", "href": "#"},
                ],
            },
            "social": [
                {"name": "Email", "href": "mailto:jeremy.didier77@gmail.com"},
                {"name": "Téléphone", "href": "tel:+33677183349"},
                {"name": "LinkedIn", "href": "https://www.linkedin.com/in/jeremy-didier"},
            ],
        },
    }
