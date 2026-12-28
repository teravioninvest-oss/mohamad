# -*- coding: utf-8 -*-
"""Sections communes (formulation adaptee par organisation) des deux dossiers TERAVION."""
import os
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
from teravion_style import *

BASE = os.path.dirname(os.path.abspath(__file__))
W = PW - 96  # 499.27 largeur utile

def cover_story(org_short_label, org_full_lines, org_subtitle):
    """Flowables de couverture (le fond est dessine sur le gabarit Cover)."""
    st = []
    logo = Image(os.path.join(BASE, "assets", "logo_T.png"), width=118, height=103)
    logo.hAlign = "CENTER"
    st.append(Spacer(1, 26))
    st.append(logo)
    st.append(Spacer(1, 14))
    st.append(Paragraph("TERAVION", S("CovName", fontName="Montserrat-ExtraBold", fontSize=44, leading=48,
                                     textColor=NAVY, alignment=TA_CENTER, spaceAfter=2)))
    st.append(Paragraph("VALORISATION INDUSTRIELLE &amp; ÉCONOMIE CIRCULAIRE",
                        S("CovSub", fontName="Montserrat-SemiBold", fontSize=10.5, leading=14,
                          textColor=INK_SOFT, alignment=TA_CENTER, spaceAfter=6)))
    st.append(HRFlowable(width=26, thickness=2.4, color=GREEN, spaceAfter=8, spaceBefore=2, hAlign="CENTER"))
    st.append(Paragraph(f"<i>{SLOGAN}</i>", S("CovSlogan", fontName="Montserrat-SemiBoldItalic", fontSize=13.5,
                                             leading=17, textColor=GREEN, alignment=TA_CENTER, spaceAfter=24)))
    # Encadre destinataire
    inner = [
        Paragraph("DOSSIER INSTITUTIONNEL", S("CovKicker", fontName="Montserrat-Bold", fontSize=9.5,
                                              leading=12, textColor=GREEN, alignment=TA_CENTER, spaceAfter=5)),
        Paragraph(org_full_lines, S("CovOrg", fontName="Montserrat-Bold", fontSize=17.5, leading=22,
                                    textColor=NAVY, alignment=TA_CENTER, spaceAfter=6)),
        Paragraph(org_subtitle, S("CovOrgSub", fontName="Montserrat", fontSize=10, leading=14,
                                  textColor=GRAY_TEXT, alignment=TA_CENTER)),
    ]
    t = Table([[inner]], colWidths=[W * 0.94])
    t.hAlign = "CENTER"
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F4F8F5")),
        ("BOX", (0, 0), (-1, -1), 0.7, GRAY_LINE),
        ("LINEBEFORE", (0, 0), (0, -1), 3, GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 16), ("RIGHTPADDING", (0, 0), (-1, -1), 16),
        ("TOPPADDING", (0, 0), (-1, -1), 12), ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    st.append(t)
    st.append(Spacer(1, 16))
    # Mini-fiche couverture
    rows = [
        ["<b>Porteur du projet</b>", PORTEUR],
        ["<b>Localisation envisagée</b>", "Ouled Hamdane, province d'El Jadida — Région Casablanca-Settat"],
        ["<b>Secteur</b>", "Économie circulaire — tri et valorisation des déchets solides (1<sup>re</sup> phase)"],
        ["<b>Stade actuel</b>", "Idée de projet — préparation — étude de faisabilité à réaliser"],
    ]
    data = [[Paragraph(a, stCell), Paragraph(b, stCell)] for a, b in rows]
    ft = Table(data, colWidths=[150, W * 0.94 - 150])
    ft.hAlign = "CENTER"
    ft.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), GRAY_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, GRAY_LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, GRAY_LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    st.append(ft)
    st.append(Spacer(1, 18))
    # Bandeau de valeurs (charte TERAVION) - aucune donnee chiffree
    vals = ["Économie<br/>Circulaire", "Durabilité<br/>Environnementale", "Croissance<br/>Responsable", "Partenariat<br/>Stratégique", "Innovation<br/>Industrielle"]
    vw = (W * 0.94) / 5
    vcells = [Paragraph(f"<b>{v}</b>", S(f"Val{i}", fontName="Montserrat-Bold", fontSize=7.8, leading=10.5, textColor=NAVY, alignment=TA_CENTER)) for i, v in enumerate(vals)]
    vt = Table([vcells], colWidths=[vw] * 5)
    vt.hAlign = "CENTER"
    vt.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), white),
        ("BOX", (0, 0), (-1, -1), 0.6, GRAY_LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.4, GRAY_LINE),
        ("LINEABOVE", (0, 0), (-1, 0), 2.2, GREEN),
        ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ]))
    st.append(vt)
    st.append(Spacer(1, 16))
    st.append(Paragraph("Province d'El Jadida  •  Région Casablanca-Settat  •  Maroc",
                        S("CovFoot", fontName="Montserrat-SemiBold", fontSize=8.5, leading=11,
                          textColor=GRAY_TEXT, alignment=TA_CENTER)))
    return st

def fiche_signaletique(org_name):
    st = []
    st.append(H2("Fiche signalétique du projet"))
    rows = [
        ["Nom du projet", "<b>TERAVION</b>"],
        ["Porteur du projet", f"<b>{PORTEUR}</b>"],
        ["Slogan", f"<i>{SLOGAN}</i>"],
        ["Localisation envisagée", "Ouled Hamdane, province d'El Jadida, région Casablanca-Settat, Maroc"],
        ["Secteur d'activité", "Économie circulaire — gestion, tri et valorisation des déchets"],
        ["Activité de première phase", "Unité de réception, tri, séparation, classification, préparation et conditionnement de déchets solides recyclables, en vue de leur commercialisation auprès d'opérateurs spécialisés"],
        ["Perspective ultérieure", "Étude d'une filière de valorisation des déchets organiques (compost, vermicompost et autres procédés biologiques adaptés), uniquement si les études la justifient"],
        ["Stade actuel", "Idée de projet — préparation — recherche d'accompagnement — étude de faisabilité à réaliser"],
        ["Terrain identifié (à étudier)", "23 451 m² à Ouled Hamdane — Titre foncier 75/12954 — Prix annoncé : 700 000 MAD (terrain non acquis)"],
        ["Capacité cible communiquée", "15 tonnes par heure (15 t/h) — hypothèse de dimensionnement à vérifier par une étude technique"],
        ["Bâtiment envisagé (hypothèse)", "Hangar industriel d'environ 1 000 m² — surface à valider par l'étude de dimensionnement"],
        ["Emplois envisagés au démarrage", "20 à 30 emplois directs (objectif prévisionnel, à confirmer par l'étude technique)"],
        ["Destinataire du présent dossier", org_name],
        ["Coordonnées du porteur", f"{EMAIL} — {TEL}"],
    ]
    st.append(DataTable(["Rubrique", "Information"], rows, [155, W - 155]))
    st.append(Spacer(1, 4))
    st.append(Paragraph("Les données chiffrées ci-dessus sont celles communiquées par le porteur du projet. Elles constituent des hypothèses de départ à vérifier par l'étude de faisabilité ; elles ne doivent pas être lues comme des résultats acquis.", stCaption))
    return st

def section_concept(org):
    """Concept: 1re phase tri solides + perspective organique. org='CRI' ou 'ORMVAD'."""
    st = []
    st.append(H1("3. Concept du projet et activités envisagées"))
    st.append(Rule())
    st.append(P("TERAVION est un projet indépendant de création d'une unité industrielle destinée à organiser le tri et la valorisation des déchets dans la province d'El Jadida. L'objectif est de développer progressivement une activité industrielle qui contribue à l'économie circulaire, à la réduction des déchets non valorisés et à la création d'emplois locaux."))
    st.append(P("Le projet est volontairement conçu en deux temps : une <b>première phase consacrée au tri des déchets solides</b> (décision actuelle du porteur, à mettre en œuvre après l'étude de faisabilité), puis une <b>perspective de développement ultérieur</b> consacrée à la valorisation des déchets organiques, qui reste subordonnée aux résultats des études. Cette distinction constitue un principe directeur du présent dossier et sera rappelée à chaque étape de l'accompagnement sollicité."))
    st.append(H2("3.1 Première phase : unité de tri des déchets solides"))
    st.append(P("La première phase consiste à créer une unité industrielle spécialisée dans la réception, le tri, la séparation, la classification et la préparation des déchets solides recyclables. TERAVION préparera les matières triées et les commercialisera auprès d'entreprises et de recycleurs spécialisés, qui assureront les opérations de recyclage industriel lorsque celles-ci ne relèvent pas de la première phase du projet."))
    steps = [
        ["1. Réception", "Réception contrôlée des déchets solides livrés à l'unité, selon des procédures d'admission à définir (nature, horaires, traçabilité)."],
        ["2. Pesée et contrôle", "Pesée systématique et contrôle des matières entrantes : nature, qualité apparente, conformité aux catégories acceptées."],
        ["3. Tri et séparation", "Tri et séparation par catégories, selon des méthodes (manuelles, mécanisées ou mixtes) que l'étude technique devra déterminer."],
        ["4. Classification", "Classification des matières recyclables par type et par qualité, en vue de leur préparation commerciale."],
        ["5. Préparation et conditionnement", "Préparation et conditionnement adaptés aux exigences des acheteurs (mise en balles, conditionnement, étiquetage) — modalités à définir avec les débouchés identifiés."],
        ["6. Stockage temporaire organisé", "Stockage temporaire organisé et sécurisé des matières triées, dans le respect des règles applicables en matière de stockage de déchets."],
        ["7. Commercialisation", "Vente et livraison des matières préparées à des entreprises et recycleurs spécialisés, dans le cadre de conditions commerciales à négocier."],
    ]
    st.append(DataTable(["Étape", "Contenu envisagé"], steps, [140, W - 140]))
    st.append(Spacer(1, 2))
    st.append(Paragraph("Chaîne d'activités envisagée pour la première phase. Le dimensionnement, les équipements et l'organisation précise restent à établir par l'étude technique.", stCaption))
    st.append(H3("Catégories de matières à examiner"))
    st.append(P("Les catégories de matières dont la disponibilité, la qualité et les débouchés devront être examinés par l'étude comprennent notamment :"))
    st += Bullets([
        "<b>Plastiques</b> — à caractériser par type de polymère et par qualité, selon les besoins des recycleurs.",
        "<b>Cartons et papiers</b> — à examiner en fonction des volumes disponibles et des circuits de reprise existants.",
        "<b>Métaux</b> — ferreux et non-ferreux, sous réserve de la disponibilité et de la rentabilité du transport.",
        "<b>Verre</b> — à étudier notamment eu égard aux distances de transport vers les débouchés.",
        "<b>Bois et autres matières compatibles</b> — uniquement si leur disponibilité et leur faisabilité technique et commerciale sont confirmées.",
    ])
    st += Encadre("Point de vigilance — sélection des matières",
        ["<b>TERAVION n'affirme pas que toutes ces catégories seront nécessairement traitées dès le démarrage.</b> Leur sélection définitive devra être confirmée par l'étude technique et commerciale, en fonction des quantités réellement disponibles, de leur qualité, des débouchés identifiés et des contraintes logistiques. Aucun volume d'approvisionnement n'est à ce stade garanti."],
        variant="navy")
    st.append(H2("3.2 Deuxième phase (perspective) : valorisation future des déchets organiques"))
    st.append(P("Une extension future pourra être étudiée afin d'intégrer une filière de valorisation des déchets organiques. Les pistes à examiner comprennent les déchets organiques et les résidus alimentaires, la production de compost, la production de vermicompost et d'autres procédés biologiques adaptés, si les études le justifient."))
    st.append(P("Cette deuxième phase ne sera envisagée qu'<b>après</b> l'étude des quantités réellement disponibles, de la qualité des matières, des besoins du marché, des investissements nécessaires et des exigences réglementaires applicables. Elle n'est ni lancée ni opérationnelle à ce jour."))
    st += Encadre("Règle impérative du projet",
        ["<b>La première phase concerne le tri des déchets solides. La filière organique est une perspective de développement ultérieur, et non une activité opérationnelle déjà lancée.</b> Aucune production de compost ou de vermicompost n'est revendiquée à ce stade."],
        variant="green" if org == "ORMVAD" else "navy")
    return st

def section_donnees(org):
    st = []
    st.append(H1("4. Données techniques et foncières connues à ce stade"))
    st.append(Rule())
    st.append(P("Le présent chapitre rassemble uniquement les informations communiquées par le porteur du projet. Chacune d'elles est présentée avec son statut exact : donnée cible, opportunité foncière à étudier ou hypothèse de départ. Aucune ne doit être interprétée comme un engagement de résultat."))
    st.append(H2("4.1 Capacité industrielle envisagée : 15 t/h (cible à vérifier)"))
    st.append(P("La capacité communiquée par le porteur est de <b>15 tonnes par heure (15 t/h)</b>. Il s'agit d'une <b>capacité cible, ou hypothèse de dimensionnement, à vérifier par un bureau d'études spécialisé</b>. Conformément à la prudence qui s'impose à ce stade, cette donnée <b>n'est pas convertie</b> en capacité quotidienne, mensuelle ou annuelle : une telle conversion supposerait de connaître les heures de fonctionnement, les jours d'activité et les rendements réels, qui restent à déterminer."))
    st.append(P("L'étude de faisabilité devra notamment établir : la capacité réelle de réception et de tri ; la capacité de chaque équipement et le nombre de lignes nécessaires ; les heures et jours de fonctionnement ; les rendements techniques attendus ; les besoins en personnel, en énergie, en logistique et en stockage ; ainsi que les contraintes de circulation et de sécurité."))
    st.append(H2("4.2 Terrain envisagé à Ouled Hamdane"))
    trows = [
        ["Localisation", "Ouled Hamdane, province d'El Jadida, région Casablanca-Settat"],
        ["Surface totale", "23 451 m²"],
        ["Référence du titre foncier", "75/12954"],
        ["Prix de vente annoncé", "700 000 MAD"],
        ["Statut", "<b>Opportunité foncière à étudier — terrain non acquis par le porteur à ce jour</b>"],
    ]
    st.append(DataTable(["Élément", "Information communiquée"], trows, [165, W - 165]))
    st.append(Spacer(1, 4))
    st.append(P("L'étude devra examiner la situation juridique du terrain et la vérification du titre foncier, la vocation urbanistique et la compatibilité avec une activité industrielle de tri, les autorisations nécessaires, les accès routiers et la circulation des poids lourds, la disponibilité de l'eau et de l'électricité, l'assainissement, la gestion des eaux pluviales, les contraintes environnementales, les servitudes éventuelles et les possibilités d'extension."))
    if org == "ORMVAD":
        st.append(P("Dans le contexte territorial des Doukkala, l'étude devra également vérifier la compatibilité de l'implantation envisagée avec les usages et les équipements agricoles environnants, ainsi que les interfaces avec les réseaux et les services locaux concernés — points sur lesquels l'orientation de l'ORMVAD est particulièrement sollicitée (voir chapitres 7 et 8)."))
    st.append(H2("4.3 Construction envisagée : hangar d'environ 1 000 m² (hypothèse)"))
    st.append(P("La première hypothèse du porteur est la construction d'un <b>hangar industriel d'environ 1 000 m²</b>. Le reste du terrain serait étudié pour permettre la circulation des camions, les opérations de réception et de chargement, le stockage extérieur adapté, les espaces de manœuvre, les installations techniques, les zones de sécurité et les possibilités d'extension future."))
    st.append(P("La surface de 1 000 m² est une <b>hypothèse de départ</b>. L'étude devra notamment déterminer si elle est suffisante pour accueillir une installation de tri dimensionnée pour une capacité cible de 15 t/h, et proposer le cas échéant des ajustements (surface couverte, surfaces extérieures, phasage). <b>Ni le plan architectural ni l'implantation ne sont présentés comme définitivement validés.</b>"))
    st.append(H2("4.4 Emplois envisagés : 20 à 30 emplois directs au démarrage (objectif)"))
    st.append(P("L'objectif prévisionnel du porteur est la création de <b>20 à 30 emplois directs au démarrage</b>. Ce nombre devra être confirmé par l'étude technique, l'organisation du travail et le dimensionnement réel de l'installation (postes de réception, de tri, de conditionnement, de logistique, de maintenance et d'encadrement). Ces emplois <b>ne sont pas présentés comme déjà créés</b> ; ils expriment l'ambition sociale du projet sur le territoire d'El Jadida, à objectiver par l'étude."))
    return st

def section_transparence():
    st = []
    st.append(H1("5. État d'avancement et engagements de transparence"))
    st.append(Rule())
    st.append(P("Le projet TERAVION est actuellement au stade de <b>l'idée et de la préparation</b>. La présente démarche vise précisément à obtenir l'accompagnement nécessaire pour étudier sa faisabilité et structurer le projet jusqu'à un stade finançable et réalisable."))
    rows = [
        ["<b>IDÉE STRUCTURÉE</b>", "Concept défini : première phase consacrée au tri des déchets solides, perspective organique ultérieure distincte."],
        ["<b>TERRAIN IDENTIFIÉ</b>", "Opportunité foncière repérée à Ouled Hamdane (23 451 m², titre 75/12954, prix annoncé 700 000 MAD) — acquisition non réalisée, à étudier."],
        ["<b>HYPOTHÈSES CHIFFRÉES DU PORTEUR</b>", "Capacité cible de 15 t/h ; hangar d'environ 1 000 m² ; 20 à 30 emplois directs visés au démarrage — toutes à vérifier par l'étude."],
        ["<b>À ÉTUDIER / VÉRIFIER / CONFIRMER</b>", "Création juridique de l'entreprise ; acquisition du terrain ; construction ; autorisations ; contrats d'approvisionnement et clients ; partenariats et investisseurs ; financement et coût définitif du projet ; chiffre d'affaires, rendements, bénéfices et rentabilité."],
    ]
    st.append(DataTable(["Statut", "Contenu"], rows, [150, W - 150]))
    st.append(Spacer(1, 4))
    st += Encadre("Engagement de transparence du porteur",
        ["Aucun élément figurant dans la dernière ligne du tableau ci-dessus n'est présenté comme acquis dans le présent dossier. <b>Aucun montant d'investissement global n'est avancé</b> : les coûts devront être estimés par les études et les devis. Aucune hypothèse ancienne de capacité ou de production, étrangère à la décision actuelle de démarrer par le tri des déchets solides, n'est reprise."],
        variant="navy")
    st.append(P("Cette transparence est le fondement de la demande d'accompagnement : le porteur sollicite un appui pour transformer une idée industrielle en un projet étudié, dimensionné et crédible — et non pour faire valider des résultats qui n'existent pas encore."))
    return st

def section_faisabilite(org):
    st = []
    st.append(H1("6. Étude de faisabilité demandée"))
    st.append(Rule())
    st.append(P("Dans les deux dossiers, le porteur sollicite une aide pour réaliser une étude de faisabilité complète. Le présent chapitre en définit les volets attendus. Leur périmètre précis, leur calendrier et leurs modalités de réalisation seront arrêtés avec l'organisme destinataire et, le cas échéant, les bureaux d'études mobilisés."))
    st.append(H2("6.1 Volet technique"))
    st += Bullets([
        "Capacité réelle de traitement : réception, tri, et conversion prudente de la cible de 15 t/h en régimes de fonctionnement (heures, jours, rendements).",
        "Choix des équipements et organisation de la ligne de tri ; nombre de lignes nécessaires.",
        "Dimensionnement du bâtiment (pertinence du hangar d'environ 1 000 m²) et organisation des espaces extérieurs.",
        "Besoins énergétiques et en eau ; assainissement et gestion des eaux pluviales.",
        "Besoins en personnel (organisation du travail, postes) et en logistique/transport.",
        "Sécurité industrielle, santé au travail et maintenance des équipements.",
    ])
    st.append(H2("6.2 Volet des approvisionnements"))
    st += Bullets([
        "Sources potentielles de déchets solides à mobiliser dans la province et la région ; quantités réellement disponibles et régularité des approvisionnements.",
        "Qualité et composition des matières ; saisonnalité éventuelle des gisements.",
        "Coûts de collecte et de transport jusqu'à l'unité ; conditions contractuelles envisageables.",
        "Concurrence avec les filières et opérateurs déjà en place.",
    ])
    st.append(P("<i>Les estimations générales de production de déchets ne seront jamais présentées comme des quantités garanties pour TERAVION : seuls les volumes documentés et contractualisables pourront fonder le dimensionnement.</i>"))
    if org == "ORMVAD":
        st.append(P("Pour la perspective organique ultérieure, ce volet comprendra en outre l'identification des ressources organiques du territoire des Doukkala, leur caractérisation et l'analyse de leur saisonnalité (voir chapitre 7)."))
    st.append(H2("6.3 Volet commercial"))
    st += Bullets([
        "Identification des acheteurs potentiels des matières triées (entreprises et recycleurs spécialisés) et des matières qu'ils demandent effectivement.",
        "Prix de vente à vérifier auprès des opérateurs ; conditions de qualité, de conditionnement et de livraison exigées.",
        "Volumes potentiels par matière, concurrents en présence et débouchés régionaux et nationaux.",
        "Stratégie commerciale de démarrage : catégories prioritaires, clients cibles, conditions de paiement.",
    ])
    st.append(H2("6.4 Volet financier"))
    st += Bullets([
        "Estimation documentée des coûts : terrain, études, construction, équipements, installation et mise en service.",
        "Charges d'exploitation : salaires, électricité et eau, maintenance, transport, charges administratives ; fonds de roulement.",
        "Besoin total de financement, plan de financement envisageable, prévisions de trésorerie et seuil de rentabilité.",
        "Analyse des risques financiers et scénarios (prudent, central, dégradé).",
    ])
    st.append(P("<i>Aucun coût n'est inventé dans le présent dossier : chaque montant devra résulter des études, des devis des fournisseurs et des conditions des financeurs sollicités.</i>"))
    st.append(H2("6.5 Volet juridique et environnemental"))
    st += Bullets([
        "Statut juridique adapté à l'activité retenue et modalités de création de l'entreprise.",
        "Réglementation applicable aux déchets : collecte, réception, tri, stockage et traçabilité des matières, selon les activités définitivement retenues.",
        "Autorisations environnementales et administratives éventuellement requises, urbanisme et compatibilité du terrain avec l'activité.",
        "Sécurité et santé au travail ; gestion des eaux et des rejets ; prévention des nuisances (poussières, bruit, trafic).",
    ])
    st.append(P("<i>Le présent dossier n'affirme qu'une autorisation est obligatoire ou obtenue sans avoir vérifié les textes applicables et les caractéristiques exactes de l'activité. Cette vérification fait partie intégrante de l'étude demandée.</i>"))
    st.append(H2("6.6 Livrable attendu de l'étude"))
    st.append(P("À l'issue de l'étude, le porteur souhaite disposer d'un dossier de faisabilité argumenté — incluant, selon le cas, un business plan réaliste — permettant de décider en connaissance de cause : confirmer ou ajuster la capacité, les catégories de matières et le dimensionnement ; chiffrer l'investissement et le plan de financement ; identifier les autorisations et les partenaires ; et préparer, le cas échéant, un dossier d'investissement crédible destiné aux partenaires financiers et industriels."))
    return st

def section_rdv_expectations(org):
    """Points 11.1-11.10 adaptes + formulation type."""
    if org == "CRI":
        items = [
            "Présenter TERAVION et expliquer son stade actuel (idée — préparation — faisabilité à réaliser), en toute transparence.",
            "Examiner les besoins d'accompagnement du porteur à chaque étape de maturation du projet.",
            "Discuter de l'étude de faisabilité : périmètre, organismes ou bureaux d'études mobilisables, modalités de réalisation.",
            "Être orienté vers les experts et organismes compétents (technique, foncier, juridique, environnemental).",
            "Étudier les possibilités de <b>recherche d'investisseurs</b> et de mise en relation avec des partenaires financiers et industriels.",
            "S'informer sur les dispositifs de financement et d'appui pertinents, selon les conditions d'éligibilité en vigueur.",
            "Définir les démarches administratives et les interlocuteurs compétents, notamment s'agissant du terrain envisagé.",
            "Établir une feuille de route concrète et partagée des prochaines étapes.",
            "Identifier, si possible, un conseiller ou interlocuteur de référence pour le suivi du dossier.",
            "Obtenir une réponse aux questions figurant au chapitre 9 du présent dossier.",
        ]
        quote = ("« Au-delà de l'accompagnement relatif à l'étude de faisabilité, je souhaiterais également bénéficier de votre orientation et de votre appui dans "
                 "<b>l'identification d'investisseurs potentiels</b>, la recherche de partenaires techniques et financiers ainsi que la <b>mise en relation</b> avec les organismes et acteurs "
                 "susceptibles de contribuer à la concrétisation du projet TERAVION. Je sollicite également, dans la mesure de vos possibilités et de vos compétences, un accompagnement progressif "
                 "permettant de faire évoluer cette initiative depuis son stade actuel de conception vers un projet industriel structuré, financé et réalisable. »")
    else:
        items = [
            "Présenter TERAVION, sa première phase de tri des déchets solides et la perspective future de valorisation organique, en toute transparence sur le stade actuel.",
            "Examiner les besoins d'accompagnement technique et institutionnel du porteur auprès de l'ORMVAD et des organismes agricoles compétents.",
            "Discuter de l'étude des ressources organiques des Doukkala et des besoins agricoles en amendements organiques.",
            "Être orienté vers les experts, laboratoires et organismes susceptibles d'accompagner la caractérisation des matières et les analyses.",
            "Étudier les possibilités d'<b>orientation et de mise en relation</b> avec des agriculteurs, coopératives, organisations professionnelles et partenaires techniques ou économiques intéressés.",
            "S'informer sur les programmes d'accompagnement agricole pertinents pour une future filière de valorisation organique, selon les conditions en vigueur.",
            "Définir les étapes de préparation de la future filière organique et les interlocuteurs compétents.",
            "Établir une feuille de route concrète et partagée des prochaines étapes d'étude.",
            "Identifier, si possible, un interlocuteur technique de référence pour le suivi.",
            "Obtenir une réponse aux questions figurant au chapitre 10 du présent dossier.",
        ]
        quote = ("« Au-delà de l'accompagnement relatif à l'étude de la future filière organique, je souhaiterais également bénéficier de votre orientation et de votre appui, "
                 "dans la limite de vos missions et de vos possibilités, dans <b>l'identification de partenaires agricoles, techniques et économiques</b> ainsi que dans la <b>mise en relation</b> "
                 "avec les acteurs susceptibles de contribuer au développement du projet TERAVION. Je sollicite également un accompagnement progressif permettant de faire évoluer cette initiative "
                 "depuis son stade actuel de conception vers un projet industriel structuré, étudié et réalisable. »")
    st = []
    st += NumList(items)
    st.append(Spacer(1, 4))
    st += Encadre("Demande portée par le présent dossier", [quote], variant="green")
    return st
