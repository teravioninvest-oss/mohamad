# -*- coding: utf-8 -*-
"""Generation des deux dossiers institutionnels TERAVION (CRI et ORMVAD)."""
import os
from reportlab.lib.colors import HexColor, white
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (Paragraph, Spacer, Table, TableStyle, Image, PageBreak,
                                HRFlowable, NextPageTemplate, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents
from teravion_style import *
from teravion_content_common import (cover_story, fiche_signaletique, section_concept,
                                     section_donnees, section_transparence, section_faisabilite,
                                     section_rdv_expectations)

BASE = os.path.dirname(os.path.abspath(__file__))
W = PW - 96

def sommaire():
    st = []
    st.append(Paragraph("Sommaire", S("SommaireTitle", fontName="Montserrat-Bold", fontSize=15, leading=18,
                                     textColor=NAVY, spaceAfter=2)))
    st.append(Rule(spaceAfter=6))
    toc = TableOfContents()
    toc.levelStyles = [stTOC1, stTOC2]
    toc.dotsMinLevel = 0
    st.append(toc)
    st.append(Spacer(1, 8))
    return st

def resume_exec_cri():
    st = []
    st.append(H1("1. Résumé exécutif"))
    st.append(Rule())
    st.append(P("<b>TERAVION</b> est un projet d'unité industrielle de tri et de valorisation des déchets solides, envisagé à <b>Ouled Hamdane, dans la province d'El Jadida</b> (région Casablanca-Settat), porté par <b>Mohamed Amine Boumaghdar</b>. L'ambition est de contribuer à l'économie circulaire au Maroc — « <i>Ensemble pour un Maroc plus durable</i> » — en organisant la réception, le tri, la séparation, la classification et la préparation de déchets solides recyclables, puis leur commercialisation auprès d'entreprises et de recycleurs spécialisés."))
    st.append(P("Le projet est aujourd'hui au <b>stade de l'idée et de la préparation</b>. TERAVION n'est ni une société déjà constituée, ni une usine déjà opérationnelle : le terrain identifié n'est pas acquis, le bâtiment n'est pas construit, les autorisations, les contrats, les clients et le financement restent à construire. C'est précisément pour transformer cette idée en projet structuré, étudié, finançable et réalisable que le présent dossier est adressé au <b>Centre Régional d'Investissement de Casablanca-Settat (CRI)</b>."))
    st.append(H3("Données de départ communiquées par le porteur (à vérifier)"))
    rows = [
        ["Capacité cible", "15 tonnes par heure (15 t/h) — hypothèse de dimensionnement à valider par une étude technique"],
        ["Terrain identifié", "23 451 m² à Ouled Hamdane — Titre foncier 75/12954 — Prix annoncé : 700 000 MAD (non acquis)"],
        ["Bâtiment envisagé", "Hangar industriel d'environ 1 000 m² (hypothèse à valider)"],
        ["Emplois visés", "20 à 30 emplois directs au démarrage (objectif à confirmer par l'étude)"],
    ]
    st.append(DataTable(["Élément", "Hypothèse de départ"], rows, [150, W - 150]))
    st.append(Spacer(1, 6))
    st.append(P("La décision actuelle du porteur est de <b>démarrer par le tri des déchets solides</b>. Une filière de valorisation des déchets organiques (compost, vermicompost, autres procédés biologiques) pourra être étudiée ultérieurement, uniquement si les études la justifient ; elle n'est pas opérationnelle à ce jour."))
    st.append(H3("Ce que le porteur demande au CRI"))
    st += Bullets([
        "Un <b>accompagnement pour la réalisation d'une étude de faisabilité complète</b> (technique, approvisionnements, commerciale, financière, juridique et environnementale), incluant la vérification de la capacité cible de 15 t/h et du dimensionnement du hangar de 1 000 m².",
        "Une <b>orientation sur le foncier et les procédures</b> : compatibilité du terrain d'Ouled Hamdane avec l'activité, autorisations nécessaires, démarches de création et d'investissement, interlocuteurs compétents.",
        "Une <b>aide à la recherche d'investisseurs</b> et à la mise en relation avec des partenaires financiers, industriels et techniques intéressés par l'économie circulaire — demande aussi importante que l'étude de faisabilité elle-même.",
        "Une <b>information sur les dispositifs d'appui et de financement</b> pertinents (Maroc PME, Tamwilcom, fonds d'investissement, programmes publics de soutien aux TPME, mécanismes dédiés aux projets industriels et environnementaux), sans qu'aucune éligibilité ne soit présumée.",
        "Un <b>suivi progressif</b> jusqu'à la maturation du projet, si possible avec un interlocuteur de référence, et la définition d'une feuille de route concrète à l'issue d'un premier rendez-vous.",
    ])
    st += Encadre("Nature de la demande au CRI",
        ["Le CRI est sollicité pour son rôle d'accompagnement des porteurs de projets, d'orientation sur les procédures, les solutions foncières et les mécanismes de financement, ainsi que pour son rôle de mise en relation avec les organismes pertinents. <b>Il ne lui est pas demandé de financer directement le projet</b>, et le présent dossier ne présente aucune demande comme un droit acquis à une subvention ou à un investisseur."],
        variant="navy")
    st.append(P("<b>Contact du porteur :</b> Mohamed Amine Boumaghdar — teravioninvest@gmail.com — 0605909505."))
    st += Encadre("Lecture du présent dossier", [
        "Ce document présente le projet TERAVION <b>tel qu'il est à ce jour</b> : une idée industrielle en préparation, dont la première phase envisagée est le tri des déchets solides. Les données chiffrées mentionnées (capacité cible de 15 t/h, terrain de 23 451 m², hangar d'environ 1 000 m², 20 à 30 emplois visés) sont des <b>hypothèses communiquées par le porteur</b>, à vérifier par l'étude de faisabilité sollicitée. La lettre officielle de demande de rendez-vous figure en annexe, prête à être signée et déposée.",
    ], variant="green")
    return st

def resume_exec_ormvad():
    st = []
    st.append(H1("1. Résumé exécutif"))
    st.append(Rule())
    st.append(P("<b>TERAVION</b> est un projet d'unité industrielle de tri et de valorisation des déchets solides, envisagé à <b>Ouled Hamdane, dans la province d'El Jadida</b> (territoire des Doukkala, région Casablanca-Settat), porté par <b>Mohamed Amine Boumaghdar</b>. L'ambition est de contribuer à l'économie circulaire au Maroc — « <i>Ensemble pour un Maroc plus durable</i> » — en organisant la réception, le tri, la séparation, la classification et la préparation de déchets solides recyclables, puis leur commercialisation auprès d'entreprises et de recycleurs spécialisés."))
    st.append(P("Le projet est aujourd'hui au <b>stade de l'idée et de la préparation</b>. TERAVION n'est ni une société déjà constituée, ni une usine déjà opérationnelle : le terrain identifié n'est pas acquis, le bâtiment n'est pas construit, les autorisations, les contrats, les clients et le financement restent à construire."))
    st.append(H3("Deux temps de développement, clairement distingués"))
    st += Bullets([
        "<b>Première phase (décision actuelle) :</b> unité de tri des déchets solides — réception, pesée, tri, classification, préparation, stockage temporaire organisé et commercialisation des matières triées.",
        "<b>Perspective ultérieure (à étudier) :</b> filière de valorisation des déchets organiques — déchets organiques, résidus alimentaires et résidus agricoles compatibles, compost, vermicompost et autres procédés biologiques adaptés, <b>uniquement si les études le justifient</b>. Elle n'est ni lancée ni opérationnelle.",
    ])
    st.append(P("C'est au titre de cette perspective, et des interfaces entre le projet et le secteur agricole des Doukkala, que le présent dossier est adressé à <b>l'Office Régional de Mise en Valeur Agricole des Doukkala (ORMVAD)</b> : le porteur recherche une orientation technique et institutionnelle sur les ressources organiques du territoire, les besoins des agriculteurs en matière d'amendements organiques, les exigences de qualité à respecter, ainsi que les acteurs susceptibles de contribuer, le moment venu, à l'étude de la future filière."))
    st.append(H3("Données de départ communiquées par le porteur (à vérifier)"))
    rows = [
        ["Capacité cible", "15 tonnes par heure (15 t/h) — hypothèse de dimensionnement à valider par une étude technique"],
        ["Terrain identifié", "23 451 m² à Ouled Hamdane — Titre foncier 75/12954 — Prix annoncé : 700 000 MAD (non acquis)"],
        ["Bâtiment envisagé", "Hangar industriel d'environ 1 000 m² (hypothèse à valider)"],
        ["Emplois visés", "20 à 30 emplois directs au démarrage (objectif à confirmer par l'étude)"],
    ]
    st.append(DataTable(["Élément", "Hypothèse de départ"], rows, [150, W - 150]))
    st.append(Spacer(1, 6))
    st.append(H3("Ce que le porteur demande à l'ORMVAD"))
    st += Bullets([
        "Une <b>orientation technique agricole</b> : ressources organiques et résidus agricoles pouvant être étudiés, données disponibles sur les quantités et la saisonnalité, méthodes de caractérisation et analyses nécessaires.",
        "Des <b>orientations sur les besoins agricoles</b> en amendements organiques et sur les exigences de qualité et de conformité que de futurs produits organiques devraient respecter.",
        "Une <b>orientation vers les acteurs du territoire</b> : agriculteurs, coopératives, organisations professionnelles agricoles, entreprises agricoles et agroalimentaires, organismes techniques et laboratoires compétents.",
        "Dans la limite de ses missions et de ses possibilités, une <b>aide à l'identification de partenaires techniques et économiques</b> et une éventuelle mise en relation avec des acteurs intéressés — l'ORMVAD n'étant pas nécessairement un organisme de financement ou de recherche d'investisseurs, la demande porte sur son orientation, son conseil et ses possibilités de relation dans le cadre de ses compétences.",
        "Un <b>accompagnement progressif</b>, si possible avec un interlocuteur technique, pour structurer les futures études et définir les prochaines étapes concrètes.",
    ])
    st.append(P("<b>Contact du porteur :</b> Mohamed Amine Boumaghdar — teravioninvest@gmail.com — 0605909505."))
    st += Encadre("Lecture du présent dossier", [
        "Ce document présente le projet TERAVION <b>tel qu'il est à ce jour</b> : une idée industrielle en préparation, dont la première phase envisagée est le tri des déchets solides. Les données chiffrées mentionnées (capacité cible de 15 t/h, terrain de 23 451 m², hangar d'environ 1 000 m², 20 à 30 emplois visés) sont des <b>hypothèses communiquées par le porteur</b>, à vérifier par l'étude de faisabilité sollicitée. La lettre officielle de demande de rendez-vous figure en annexe, prête à être signée et déposée.",
    ], variant="green")
    return st

# ================= CRI : chapitres specifiques =================
def cri_ch7_demandes():
    st = []
    st.append(H1("7. Demandes d'accompagnement adressées au CRI"))
    st.append(Rule())
    st.append(P("Le Centre Régional d'Investissement de Casablanca-Settat a pour missions l'aide aux investisseurs nationaux et étrangers, notamment les TPME, dans toutes les étapes de leur parcours (guichet unique « Maison de l'investisseur », plateforme cri-invest.ma), un rôle d'accompagnateur — information, facilitation des solutions foncières et immobilières, suivi des dossiers — et un rôle de conciliateur avec les administrations concernées. Le présent dossier s'inscrit dans ce cadre ; il sollicite l'accompagnement du CRI dans les cinq volets suivants."))
    st.append(H2("7.1 Étude de faisabilité : orientation et accompagnement demandés"))
    st.append(P("Le porteur demande à être orienté et accompagné pour réaliser :"))
    st += Bullets([
        "une <b>étude de faisabilité technique</b> : capacité réelle de tri, équipements, organisation de la ligne, dimensionnement du hangar d'environ 1 000 m² au regard de la cible de 15 t/h, espaces extérieurs, besoins en énergie, eau, personnel et logistique, sécurité et maintenance ;",
        "une <b>étude des approvisionnements</b> : analyse du marché régional, disponibilité réelle et régulière des matières à trier (quantités, qualité, composition, saisonnalité), coûts de collecte et de transport, concurrence des filières existantes ;",
        "une <b>étude commerciale</b> : identification des clients potentiels parmi les entreprises et recycleurs spécialisés, matières demandées, prix à vérifier, conditions de qualité et de livraison, volumes et débouchés ;",
        "une <b>étude économique et financière</b> : estimation documentée des investissements, charges d'exploitation, besoin total de financement, prévisions de trésorerie, seuil de rentabilité, analyse des risques ;",
        "la <b>préparation d'un business plan réaliste</b>, fondé sur les résultats des volets ci-dessus et non sur des hypothèses non vérifiées.",
    ])
    st.append(H2("7.2 Recherche d'investisseurs : aide et mise en relation demandées"))
    st.append(P("Le porteur demande <b>explicitement</b> au CRI, dans la limite de ses missions et de ses possibilités :"))
    st += Bullets([
        "une aide à <b>l'identification d'investisseurs potentiels</b> — marocains ou étrangers — intéressés par l'économie circulaire, le tri des déchets et les projets industriels environnementaux ;",
        "une <b>orientation vers des groupes industriels</b>, des <b>fonds d'investissement</b> et, lorsque le profil du projet s'y prête, des <b>business angels</b> ;",
        "une <b>mise en relation éventuelle</b> avec des partenaires financiers et stratégiques, ainsi qu'une information sur les <b>événements B2B et rencontres professionnelles</b> pertinents ;",
        "une orientation vers les <b>structures spécialisées dans le financement</b> des projets industriels et environnementaux ;",
        "une aide à la <b>préparation du dossier d'investissement</b> destiné aux investisseurs (présentation du projet, étude de faisabilité, plan de financement) ;",
        "une information sur les <b>modalités possibles de participation au capital</b> ou de partenariat, sans qu'aucune structure financière ni répartition du capital ne soit à ce stade décidée ou imposée.",
    ])
    st.append(P("<i>Le porteur ne prétend pas que des investisseurs ont déjà exprimé leur intérêt pour TERAVION. La présente demande vise à construire cette mise en relation de manière progressive et crédible, à mesure de la maturation du dossier.</i>"))
    st.append(H2("7.3 Financement et dispositifs d'appui à examiner"))
    st.append(P("Le porteur demande au CRI des informations sur les dispositifs pertinents, <b>selon les conditions d'éligibilité en vigueur</b>, notamment :"))
    rows = [
        ["<b>Maroc PME</b>", "Programmes d'accompagnement des TPME (expertise, assistance technique, développement des marchés).", "Vérifier les appels et programmes ouverts, les critères et le calendrier."],
        ["<b>Tamwilcom</b>", "Instruments de financement et de garantie des TPME ; à examiner notamment les produits à finalité environnementale, dont le cofinancement vert « Green Invest » couvrant, sous conditions, la valorisation des déchets.", "Vérifier l'éligibilité réelle, les plafonds, les taux et les modalités via les banques partenaires."],
        ["<b>Fonds d'investissement / capital</b>", "Fonds et investisseurs privés susceptibles d'entrer au capital ou de cofinancer le projet.", "Identifier les fonds actifs sur l'économie circulaire et l'industrie environnementale."],
        ["<b>Programmes publics de soutien</b>", "Dispositifs d'accompagnement des TPME et mécanismes de financement des projets industriels (banques, garanties publiques).", "Cartographier les dispositifs réellement disponibles au moment du dépôt."],
        ["<b>Charte de l'investissement / CRUI</b>", "Cadre de soutien à l'investissement et procédures auprès de la Commission Régionale Unifiée d'Investissement, lorsque les seuils et critères sont remplis.", "Vérifier les critères, les conventions possibles et la procédure via cri-invest.ma."],
        ["<b>Innovation &amp; économie circulaire</b>", "Programmes liés à l'innovation, à la transition verte et à l'économie circulaire.", "Identifier les interlocuteurs et les appels pertinents pour le tri des déchets."],
    ]
    st.append(DataTable(["Dispositif", "Objet recherché", "Point à vérifier"], rows, [130, 185, W - 315], font_small=True))
    st.append(Spacer(1, 4))
    st.append(Paragraph("Tableau indicatif des dispositifs à examiner avec le CRI. La mention d'un dispositif ne vaut ni garantie de financement, ni reconnaissance d'éligibilité de TERAVION.", stCaption))
    st.append(H2("7.4 Foncier et procédures"))
    st.append(P("Le porteur demande une orientation sur : la situation du terrain envisagé à Ouled Hamdane (23 451 m², titre foncier 75/12954, prix annoncé de 700 000 MAD — terrain non acquis) et les vérifications à effectuer ; la compatibilité urbanistique de l'activité de tri avec la vocation du terrain ; les autorisations nécessaires au regard de la réglementation applicable aux déchets et de l'activité retenue ; les démarches de création de l'entreprise et les procédures d'investissement ; les contraintes administratives et environnementales ; et les interlocuteurs compétents à saisir, le cas échéant avec l'appui du CRI."))
    st.append(H2("7.5 Accompagnement continu et suivi"))
    st += Bullets([
        "Désignation, si possible, d'un <b>conseiller ou interlocuteur de référence</b> au sein du CRI pour le suivi du dossier TERAVION.",
        "Un <b>suivi des démarches</b> engagées et une orientation, au fil de l'avancement, vers les organismes techniques compétents.",
        "Une aide à la <b>préparation des prochaines étapes</b> : étude de faisabilité, dossier d'investissement, montage du plan de financement, demandes d'autorisation.",
        "Un <b>accompagnement progressif jusqu'à la maturation du projet</b>, du stade actuel de conception vers un projet industriel structuré, finançable et réalisable.",
    ])
    return st

def cri_ch8_investisseurs():
    st = []
    st.append(H1("8. Recherche d'investisseurs et de partenaires"))
    st.append(Rule())
    st.append(P("La recherche d'investisseurs et de partenaires constitue une demande <b>centrale</b> du présent dossier, au même titre que l'étude de faisabilité. Le porteur souhaite bénéficier de l'appui du CRI pour identifier les acteurs suivants et, lorsque cela est possible, être mis en relation avec eux :"))
    rows = [
        ["Investisseurs privés", "Personnes physiques ou structures investissant dans les projets industriels et environnementaux à fort impact territorial."],
        ["Groupes industriels", "Groupes susceptibles d'un partenariat industriel, d'une prise de participation ou d'un débouché pour les matières triées."],
        ["Partenaires financiers", "Banques, institutions de financement et de garantie, fonds d'investissement, business angels (selon l'adéquation du profil)."],
        ["Partenaires techniques", "Bureaux d'études, fournisseurs d'équipements de tri, opérateurs spécialisés en environnement et en économie circulaire."],
        ["Entreprises de tri et recycleurs", "Opérateurs aval appelés à acheter et transformer les matières préparées par TERAVION (plastiques, cartons/papiers, métaux, verre)."],
        ["Acteurs de l'économie circulaire", "Structures fédérant la filière, réseaux professionnels et plateformes de rencontres B2B."],
    ]
    st.append(DataTable(["Catégorie d'acteur recherchée", "Recherche envisagée"], rows, [165, W - 165]))
    st.append(Spacer(1, 4))
    st.append(P("Les formes de collaboration susceptibles d'être étudiées — <b>sans préjuger d'aucune structure arrêtée</b> — comprennent la participation au capital, le partenariat industriel, le partenariat technique, le financement bancaire ou institutionnel, l'accompagnement entrepreneurial et les programmes publics de soutien et d'investissement. <b>Aucune répartition du capital n'a été décidée, aucun financement n'est annoncé comme disponible ou garanti, et aucun investisseur n'a à ce jour manifesté d'intérêt formel pour le projet.</b>"))
    st.append(P("Le rôle demandé au CRI est triple : aider à <b>identifier</b> les acteurs pertinents, <b>préparer</b> un dossier d'investissement crédible (fondé sur l'étude de faisabilité), et <b>faciliter la mise en relation</b> lorsque les conditions sont réunies. Cette démarche sera conduite en parallèle de la maturation technique du projet, afin que les échanges avec les investisseurs reposent sur des données vérifiées."))
    return st

def cri_ch9_questions():
    st = []
    st.append(H1("9. Questions destinées au CRI"))
    st.append(Rule())
    st.append(P("Afin de préparer utilement le rendez-vous sollicité, le porteur soumet respectueusement au CRI les questions suivantes :"))
    qs = [
        "Le CRI peut-il accompagner TERAVION dans la réalisation de son étude de faisabilité ?",
        "Quels organismes ou bureaux d'études peuvent être mobilisés pour les volets technique, commercial, financier et juridique/environnemental de l'étude ?",
        "Comment vérifier la compatibilité du terrain envisagé à Ouled Hamdane (23 451 m², titre 75/12954) avec l'activité de tri projetée, et quelles vérifications foncières et urbanistiques sont nécessaires ?",
        "Quelles sont les démarches administratives à effectuer — création de l'entreprise, procédures d'investissement, autorisations liées à la réception, au tri et au stockage de déchets — et auprès de quels interlocuteurs ?",
        "Quels dispositifs de financement pourraient correspondre au projet (Maroc PME, Tamwilcom, fonds d'investissement, programmes publics de soutien), et quelles sont leurs conditions d'éligibilité ?",
        "Le CRI peut-il aider à identifier des investisseurs intéressés par l'économie circulaire et le tri des déchets ?",
        "Existe-t-il des réseaux d'investisseurs, des événements B2B ou des rencontres professionnelles auxquels TERAVION pourrait participer ?",
        "Comment préparer un dossier d'investissement crédible, et quel accompagnement le CRI peut-il apporter à cette préparation ?",
        "Quel accompagnement peut être assuré pendant les différentes étapes de maturation du projet, et un interlocuteur de référence peut-il être désigné ?",
        "Quelle est la prochaine démarche concrète recommandée à l'issue de ce premier rendez-vous ?",
    ]
    st += NumList(qs)
    return st

def cri_ch10_rdv():
    st = []
    st.append(H1("10. Rendez-vous sollicité et feuille de route attendue"))
    st.append(Rule())
    st.append(P("Le porteur sollicite un rendez-vous avec les services du CRI afin de présenter le projet et de convenir des suites concrètes. Ce rendez-vous devra permettre de :"))
    st += section_rdv_expectations("CRI")
    st.append(P("Le porteur se tient à la disposition du CRI pour tout complément d'information et pour adapter la date et le format de la rencontre aux disponibilités de ses services. La demande peut également être introduite via la plateforme d'accompagnement du CRI, si elle doit l'être par cette voie."))
    return st

def cri_ch11_refs():
    st = []
    st.append(H1("11. Références institutionnelles"))
    st.append(Rule())
    st.append(P("Les informations institutionnelles ci-dessous ont été vérifiées sur les sources officielles au mois de décembre 2026. Elles ne créent aucun droit et ne préjugent pas des décisions des organismes concernés."))
    rows = [
        ["Centre Régional d'Investissement de Casablanca-Settat — Missions", "Aide aux investisseurs et aux TPME dans toutes les étapes de leur parcours, « Maison de l'investisseur » (guichet unique), plateforme cri-invest.ma, rôle d'accompagnateur (information, solutions foncières, suivi) et de conciliateur.", "www.casainvest.ma — rubrique « Nos missions »"],
        ["CRI Casablanca-Settat — Accompagnement et financement", "Orientation des porteurs vers le mécanisme de financement adapté au profil du projet (innovation, investissement…) et vers les organismes clés : Maroc PME, Tamwilcom, fonds d'investissement, business angels. Prise de rendez-vous via la plateforme « CRI Accompagnement ».", "www.casainvest.ma — Foire aux questions ; www.cri-accompagnement.casainvest.ma"],
        ["CRI Casablanca-Settat — Coordonnées du siège", "Angle Boulevard Ghandi et rue Larbi Doghmi, Casablanca 20000. Tél. : +212 5 22 49 42 42 — Courriel : info@casainvest.ma.", "www.casainvest.ma — « Nous contacter » / Mentions légales"],
        ["Réforme des CRI", "Loi n° 47-18 relative à la réforme des CRI et à la création des Commissions Régionales Unifiées d'Investissement (CRUI), modifiée et complétée par la loi n° 22-24.", "www.casainvest.ma — « Nos missions » (liens de téléchargement des lois)"],
        ["Charte de l'investissement", "Loi-cadre n° 03-22 formant charte de l'investissement ; dispositifs de soutien accordés selon les critères requis, avec approbation de la Commission des Investissements ou de la CRUI selon les montants. Procédures via www.cri-invest.ma.", "www.casainvest.ma — Foire aux questions"],
        ["Gestion des déchets — cadre législatif", "Loi n° 28-00 relative à la gestion des déchets et à leur élimination (déchets, gestion incluant tri, stockage, valorisation et recyclage ; installations et autorisations selon la nature des déchets).", "Textes réglementaires officiels (Bulletin officiel)"],
        ["Maroc PME", "Agence pour la promotion de la TPME : programmes d'accompagnement et d'assistance technique des très petites, petites et moyennes entreprises.", "marocpme.gov.ma"],
        ["Tamwilcom", "Société de financement et de garantie des TPME : instruments de cofinancement et de garantie, dont des produits à finalité environnementale (à vérifier selon les conditions en vigueur, via les banques partenaires).", "tamwilcom.ma"],
    ]
    st.append(DataTable(["Référence", "Contenu vérifié", "Source officielle"], rows, [132, 225, W - 357], font_small=True))
    st.append(Spacer(1, 4))
    st.append(Paragraph("Les adresses et dispositifs ci-dessus doivent être confirmés au moment du dépôt du dossier, les programmes et leurs conditions pouvant évoluer.", stCaption))
    return st

# ================= ORMVAD : chapitres specifiques =================
def ormvad_ch7_agricole():
    st = []
    st.append(H1("7. Perspective organique et relations avec le secteur agricole"))
    st.append(Rule())
    st.append(P("Le présent chapitre est le cœur de la demande adressée à l'ORMVAD. Il présente, comme <b>perspective de développement ultérieur</b>, l'étude d'une filière de valorisation des déchets organiques au service du territoire des Doukkala, et les relations à construire avec le secteur agricole pour l'instruire. <b>Rappel impératif : la première phase du projet TERAVION concerne le tri des déchets solides ; la filière organique n'est pas opérationnelle et aucune production de compost ou de vermicompost n'est revendiquée à ce stade.</b>"))
    st.append(H2("7.1 Filières organiques envisageables (à étudier)"))
    st += Bullets([
        "<b>Déchets organiques et résidus alimentaires</b> — ménagers, de restauration collective, de marchés et d'unités agroalimentaires, sous réserve de leur disponibilité, de leur collecte sélective et de leur qualité.",
        "<b>Résidus agricoles compatibles</b> — résidus de cultures et sous-produits agricoles du territoire pouvant être étudiés (catégories à identifier avec l'ORMVAD : pailles, fanes, résidus de taille, composts de ferme, etc.).",
        "<b>Production de compost</b> — à étudier en fonction des gisements, des technologies adaptées à l'échelle du projet et des débouchés agricoles identifiés.",
        "<b>Production de vermicompost</b> — piste à examiner au même titre, sur la base d'un dimensionnement et d'une conduite technique validés par l'étude.",
        "<b>Autres procédés biologiques adaptés</b> — uniquement si les études techniques, sanitaires et économiques les justifient.",
    ])
    st.append(P("Aucune de ces filières ne sera retenue sans une étude préalable portant sur les quantités réellement disponibles, la qualité des matières, les besoins du marché, les investissements nécessaires et les exigences réglementaires."))
    st.append(H2("7.2 Ressources organiques du territoire : ce qu'il reste à établir"))
    st.append(P("Le porteur demande à l'ORMVAD une orientation sur : les catégories de résidus agricoles du territoire des Doukkala pouvant être étudiées ; les données éventuellement disponibles sur les quantités produites et leur saisonnalité ; les méthodes de caractérisation des matières (échantillonnage, paramètres à mesurer) ; les analyses nécessaires avant d'envisager toute valorisation ; et les conditions de collecte et de séparation à la source qui conditionnent la qualité des intrants. À ce jour, <b>aucune quantité n'est documentée ni garantie pour TERAVION</b> : c'est précisément cet inventaire qui est sollicité."))
    st.append(H2("7.3 Besoins agricoles en amendements organiques"))
    st.append(P("L'étude devra déterminer, avec l'appui des services et des partenaires agricoles, les besoins réels des agriculteurs des Doukkala en matière d'amendements organiques : types de produits attendus, volumes et périodes d'épandage, contraintes de transport et d'application, prix acceptables au regard des pratiques actuelles, et freins éventuels (qualité irrégulière, salinité, éléments indésirables, délais). La future filière ne présentera d'intérêt que si elle répond à une demande agricole documentée."))
    st.append(H2("7.4 Exigences de qualité et de conformité (à vérifier)"))
    st.append(P("Le porteur demande des orientations sur les exigences de qualité, les analyses et les conditions d'utilisation agricole que de futurs produits organiques (compost, vermicompost) devraient respecter : paramètres physico-chimiques et biologiques, maîtrise des contaminations et des éléments traces, conditions d'hygiénisation, étiquetage et traçabilité, ainsi que les laboratoires ou organismes compétents pour réaliser et interpréter les analyses. <b>Le présent dossier n'affirme aucune norme précise sans vérification auprès des autorités et organismes compétents</b> ; cette vérification fait partie de l'étude demandée."))
    st.append(H2("7.5 Acteurs agricoles susceptibles d'être associés à l'étude"))
    st += Bullets([
        "Agriculteurs et exploitations des Doukkala intéressés par des démarches de valorisation (fourniture de résidus, essais d'utilisation de produits organiques).",
        "Coopératives agricoles et organisations professionnelles agricoles représentatives du territoire.",
        "Entreprises agricoles et agroalimentaires susceptibles de produire des résidus organiques compatibles ou de devenir débouchés.",
        "Organismes techniques, centres de développement agricole et laboratoires d'analyse compétents.",
        "Collectivités et opérateurs de collecte, pour les gisements de déchets organiques urbains et assimilés.",
    ])
    st.append(P("L'ORMVAD est sollicité pour orienter le porteur vers ces acteurs et lui indiquer la manière appropriée de les associer à une éventuelle étude de terrain. Aucun partenariat n'est à ce jour conclu ni revendiqué."))
    return st

def ormvad_ch8_demandes():
    st = []
    st.append(H1("8. Demandes d'accompagnement adressées à l'ORMVAD"))
    st.append(Rule())
    st.append(P("Créé par Décret Royal n° 827-66 du 22 octobre 1966, l'Office Régional de Mise en Valeur Agricole des Doukkala (ORMVAD) est un établissement public placé sous la tutelle du Ministère de l'Agriculture, dont le siège est à El Jadida. Ses trois principales missions sont l'aménagement des terres agricoles, la gestion des réseaux d'irrigation et de drainage, et le soutien au développement agricole, déclinées notamment à travers ses départements opérationnels (Aménagement, Irrigation, Développement Agricole), ses arrondissements et ses centres de développement agricole. Le présent dossier sollicite l'ORMVAD dans ce cadre."))
    st.append(H2("8.1 Accompagnement technique agricole demandé"))
    st += Bullets([
        "Une orientation sur les <b>ressources organiques disponibles</b> dans le territoire des Doukkala et l'identification des catégories de résidus agricoles pouvant être étudiées.",
        "Des informations sur leur <b>disponibilité et leur saisonnalité</b>, si des données existent, ainsi que sur les circuits de collecte actuels.",
        "Une orientation sur les <b>méthodes de caractérisation</b> des matières et l'<b>identification des analyses nécessaires</b> (paramètres, laboratoires compétents).",
        "Une orientation sur les <b>conditions de collecte et de séparation</b> propres à garantir la qualité des intrants organiques.",
        "Des informations sur les <b>besoins agricoles en amendements organiques</b> et sur les pratiques actuelles des agriculteurs du territoire.",
    ])
    st.append(H2("8.2 Étude de la future filière organique"))
    st.append(P("Le porteur demande à l'ORMVAD des orientations sur les exigences de qualité, les analyses et les conditions d'utilisation agricole des futurs produits, en vue d'étudier — lorsque les conditions seront réunies — la valorisation des déchets organiques, des résidus alimentaires et des résidus agricoles compatibles par la production de compost, de vermicompost ou d'autres procédés biologiques adaptés. Cette orientation portera notamment sur la pertinence agronomique des filières envisagées pour les sols et les cultures des Doukkala, et sur les précautions à prendre pour garantir la qualité des produits et la sécurité des usages."))
    st.append(H2("8.3 Relations avec les agriculteurs et partenaires agricoles"))
    st += Bullets([
        "Une orientation vers les <b>organisations professionnelles agricoles</b> du territoire et leurs représentants.",
        "Une éventuelle <b>mise en relation avec des coopératives</b> et des <b>agriculteurs intéressés</b> par des démarches de valorisation.",
        "Une identification d'<b>acteurs susceptibles de participer à une étude de terrain</b> (gisements, essais, retours d'expérience).",
        "Une orientation vers les <b>entreprises agricoles et agroalimentaires</b> concernées par les résidus organiques.",
        "Une possibilité de <b>coopération technique</b> avec des organismes spécialisés (développement agricole, recherche appliquée, laboratoires).",
    ])
    st.append(H2("8.4 Recherche de partenaires et d'investisseurs (dans la limite des missions de l'ORMVAD)"))
    st.append(P("Le porteur demande à l'ORMVAD, <b>dans la limite de ses missions et de ses possibilités</b> :"))
    st += Bullets([
        "une orientation vers des <b>partenaires agricoles et agro-industriels</b> susceptibles de contribuer au projet ;",
        "une <b>mise en relation éventuelle</b> avec des acteurs intéressés par la valorisation des déchets organiques et par l'agriculture durable ;",
        "une orientation vers des <b>investisseurs ou entreprises</b> intervenant dans l'agriculture durable et l'économie circulaire ;",
        "une aide à <b>l'identification de partenaires techniques</b> et des interlocuteurs institutionnels compétents ;",
        "une information sur les <b>programmes d'accompagnement agricole</b> pertinents pour une future filière de valorisation organique.",
    ])
    st += Encadre("Précision sur la nature de la demande à l'ORMVAD",
        ["L'ORMVAD n'est pas nécessairement un organisme de financement ou de recherche d'investisseurs. La demande ci-dessus porte sur son <b>éventuelle contribution à l'orientation, au conseil et à la mise en relation</b>, dans le cadre de ses compétences agricoles et territoriales. Le porteur ne présente aucune demande comme un droit acquis à un financement ou à un investisseur."],
        variant="navy")
    st.append(H2("8.5 Accompagnement continu et interlocuteur technique"))
    st += Bullets([
        "La désignation, si possible, d'un <b>interlocuteur technique</b> au sein de l'ORMVAD pour le suivi des orientations demandées.",
        "Une <b>orientation vers les organismes compétents</b> (services agricoles, laboratoires, organisations professionnelles) au fil de l'avancement.",
        "Un accompagnement dans <b>l'identification des besoins agricoles</b> et la <b>structuration des futures études</b> relatives à la filière organique.",
        "Une orientation vers les <b>programmes et partenariats pertinents</b> susceptibles de soutenir les étapes d'étude du projet.",
    ])
    return st

def ormvad_ch9_partenaires():
    st = []
    st.append(H1("9. Recherche de partenaires et d'investisseurs"))
    st.append(Rule())
    st.append(P("La recherche de partenaires — et, dans la limite des missions de l'ORMVAD, l'orientation vers des investisseurs — constitue une demande visible du présent dossier, adaptée aux compétences de l'Office. Le porteur souhaite être aidé à identifier :"))
    rows = [
        ["Partenaires agricoles", "Agriculteurs, coopératives et organisations professionnelles des Doukkala, pour les gisements de résidus et les débouchés en amendements organiques."],
        ["Partenaires agro-industriels", "Entreprises agricoles et agroalimentaires produisant des résidus organiques compatibles ou intéressées par une valorisation locale."],
        ["Partenaires techniques", "Bureaux d'études, laboratoires d'analyse, organismes de développement agricole et fournisseurs de technologies biologiques (compostage, vermicompostage)."],
        ["Opérateurs du tri et du recyclage", "Entreprises et recycleurs spécialisés, acheteurs des matières préparées par la première phase de tri des déchets solides."],
        ["Investisseurs et financeurs", "Investisseurs privés, groupes industriels et partenaires financiers intéressés par l'économie circulaire et l'agriculture durable — par l'orientation et la mise en relation possibles."],
    ]
    st.append(DataTable(["Catégorie", "Recherche envisagée"], rows, [165, W - 165]))
    st.append(Spacer(1, 4))
    st.append(P("Les formes de collaboration susceptibles d'être étudiées — <b>sans préjuger d'aucune structure arrêtée</b> — comprennent le partenariat technique et industriel, la coopération agricole, le financement bancaire ou institutionnel, l'accompagnement entrepreneurial et, le moment venu, une éventuelle participation au capital. <b>Aucun partenaire ni investisseur n'a, à ce jour, manifesté d'intérêt formel pour le projet, et aucun financement n'est présenté comme garanti.</b> Pour les questions d'investissement et de financement au sens propre, le porteur s'adressera également, par un dossier distinct, aux organismes compétents en matière d'investissement ; l'appui demandé à l'ORMVAD porte sur l'orientation territoriale et agricole et les mises en relation relevant de ses missions."))
    return st

def ormvad_ch10_questions():
    st = []
    st.append(H1("10. Questions destinées à l'ORMVAD"))
    st.append(Rule())
    st.append(P("Afin de préparer utilement le rendez-vous sollicité, le porteur soumet respectueusement à l'ORMVAD les questions suivantes :"))
    qs = [
        "Quelles catégories de résidus agricoles du territoire des Doukkala pourraient être étudiées en vue d'une valorisation organique ?",
        "Existe-t-il des données disponibles sur les quantités produites et leur saisonnalité ?",
        "Quels types d'analyses faut-il réaliser avant d'envisager la valorisation de ces matières ?",
        "Quels sont les besoins des agriculteurs en matière d'amendements organiques ?",
        "Quelles exigences de qualité et de conformité devront respecter de futurs produits organiques (compost, vermicompost) ?",
        "Quels laboratoires ou organismes peuvent accompagner les analyses et leur interprétation ?",
        "L'ORMVAD peut-il orienter TERAVION vers des agriculteurs, des coopératives ou des organisations professionnelles agricoles ?",
        "Existe-t-il des programmes de soutien pertinents pour une future filière de valorisation organique ?",
        "L'Office peut-il, dans la limite de ses missions, faciliter une mise en relation avec des partenaires techniques ou économiques ?",
        "Quelle démarche l'ORMVAD recommande-t-il pour étudier la faisabilité de cette future filière, dans le respect de la priorité donnée à la première phase de tri des déchets solides ?",
    ]
    st += NumList(qs)
    return st

def ormvad_ch11_rdv():
    st = []
    st.append(H1("11. Rendez-vous sollicité et feuille de route attendue"))
    st.append(Rule())
    st.append(P("Le porteur sollicite un rendez-vous avec les services de l'ORMVAD afin de présenter le projet et de convenir des suites concrètes. Ce rendez-vous devra permettre de :"))
    st += section_rdv_expectations("ORMVAD")
    st.append(P("Le porteur se tient à la disposition de l'ORMVAD pour tout complément d'information et pour adapter la date et le format de la rencontre aux disponibilités de ses services."))
    return st

def ormvad_ch12_refs():
    st = []
    st.append(H1("12. Références institutionnelles"))
    st.append(Rule())
    st.append(P("Les informations institutionnelles ci-dessous ont été vérifiées sur les sources officielles au mois de décembre 2026. Elles ne créent aucun droit et ne préjugent pas des décisions des organismes concernés."))
    rows = [
        ["ORMVAD — Présentation et missions", "Office Régional de Mise en Valeur Agricole des Doukkala, créé par Décret Royal n° 827-66 du 22 octobre 1966, établissement public sous la tutelle du Ministère de l'Agriculture, siège à El Jadida. Trois missions principales : aménagement des terres agricoles ; gestion des réseaux d'irrigation et de drainage ; soutien au développement agricole.", "Site officiel de l'ORMVAD ; Ministère de l'Agriculture"],
        ["ORMVAD — Organisation territoriale", "Direction et départements opérationnels (Aménagement, Irrigation, Développement Agricole), arrondissements, centres de développement agricole et centres de gestion des réseaux d'irrigation au service du territoire des Doukkala.", "Site officiel de l'ORMVAD"],
        ["ORMVAD — Coordonnées (Doukkala)", "ORMVA de Doukkala — Adresse : 16, avenue Mohammed VI, El Jadida. Tél. : 05 23 34 22 70 / 05 23 34 36 19 / 05 23 34 23 75. Fax : 05 23 34 22 72.", "Ministère de l'Agriculture — « Contact ORMVA » (agriculture.gov.ma)"],
        ["Ministère de l'Agriculture", "Autorité de tutelle des Offices Régionaux de Mise en Valeur Agricole ; répertoire officiel des ORMVA et de leurs coordonnées.", "www.agriculture.gov.ma"],
        ["Gestion des déchets — cadre législatif", "Loi n° 28-00 relative à la gestion des déchets et à leur élimination (déchets, gestion incluant tri, stockage, valorisation et recyclage ; installations et autorisations selon la nature des déchets).", "Textes réglementaires officiels (Bulletin officiel)"],
        ["Développement agricole — soutien aux agriculteurs", "Services et programmes de soutien au développement agricole et d'accompagnement des agriculteurs, dont la pertinence pour une future filière organique sera vérifiée avec l'ORMVAD.", "Ministère de l'Agriculture ; ORMVAD (services territorialement compétents)"],
    ]
    st.append(DataTable(["Référence", "Contenu vérifié", "Source officielle"], rows, [132, 225, W - 357], font_small=True))
    st.append(Spacer(1, 4))
    st.append(Paragraph("Les adresses et dispositifs ci-dessus doivent être confirmés au moment du dépôt du dossier.", stCaption))
    return st

# ================= Lettres officielles =================
stLetter = S("LetterBody", fontSize=10.5, leading=16, alignment=TA_JUSTIFY, spaceAfter=7)
stLetterAddr = S("LetterAddr", fontSize=10, leading=14.5, alignment=TA_LEFT, spaceAfter=0)
stLetterHead = S("LetterHead", fontSize=9.5, leading=13.5, alignment=TA_RIGHT, spaceAfter=0)
stLetterObj = S("LetterObj", fontSize=10.5, leading=15, alignment=TA_JUSTIFY, spaceAfter=7)

def letterhead():
    logo = Image(os.path.join(BASE, "assets", "logo_T.png"), width=54, height=47)
    left = Table([[logo, Paragraph("<b><font color=\"#0A3A4E\" size=\"13\">TERAVION</font></b><br/><font color=\"#43525C\" size=\"6.5\">VALORISATION INDUSTRIELLE &amp; ÉCONOMIE CIRCULAIRE</font>", S("LH1", fontSize=9, leading=12, alignment=TA_LEFT))]], colWidths=[60, 240])
    left.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "MIDDLE"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
    right = Paragraph(f"{PORTEUR}<br/>Porteur du projet TERAVION<br/>El Jadida — Maroc<br/>{EMAIL}<br/>{TEL}", stLetterHead)
    t = Table([[left, right]], colWidths=[300, W - 300])
    t.setStyle(TableStyle([("VALIGN", (0,0), (-1,-1), "TOP"), ("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 4)]))
    return [t, HRFlowable(width="100%", thickness=1.4, color=GREEN, spaceAfter=14, spaceBefore=2)]

def lettre_cri():
    st = []
    st += letterhead()
    # Bloc destinataire a droite
    dest = Paragraph("Monsieur le Directeur<br/>du Centre Régional d'Investissement<br/>de Casablanca-Settat<br/>Angle Boulevard Ghandi et rue Larbi Doghmi<br/>Casablanca 20000<br/>Maroc", S("DestR", parent=stLetterAddr, alignment=TA_LEFT))
    dt = Table([["", dest]], colWidths=[W - 270, 270])
    dt.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0), ("VALIGN", (0,0), (-1,-1), "TOP")]))
    st.append(dt)
    st.append(Spacer(1, 16))
    st.append(Paragraph("El Jadida, le 28 décembre 2026", S("DateR", parent=stLetterAddr, alignment=TA_RIGHT)))
    st.append(Spacer(1, 10))
    st.append(Paragraph("<b>Objet :</b> Demande de rendez-vous et d'accompagnement pour l'étude de faisabilité et la recherche de partenaires et d'investisseurs — Projet TERAVION.", stLetterObj))
    st.append(Paragraph("<b>Pièce jointe :</b> Dossier institutionnel TERAVION destiné au Centre Régional d'Investissement de Casablanca-Settat.", stLetterObj))
    st.append(Paragraph("Monsieur le Directeur,", stLetter))
    st.append(Paragraph("J'ai l'honneur de solliciter un rendez-vous avec vos services afin de vous présenter le projet <b>TERAVION</b>, dont je suis le porteur, et de bénéficier de l'accompagnement du Centre Régional d'Investissement de Casablanca-Settat pour structurer ce projet, préparer son étude de faisabilité et identifier des partenaires et des investisseurs.", stLetter))
    st.append(Paragraph("TERAVION est un projet de création d'une unité industrielle de tri des déchets solides, envisagée à <b>Ouled Hamdane, dans la province d'El Jadida</b>. Sa première phase consistera en la réception, la pesée, le tri, la séparation, la classification, la préparation et le stockage temporaire organisé de déchets solides recyclables (plastiques, cartons et papiers, métaux, verre, et autres matières compatibles sous réserve de faisabilité), en vue de leur commercialisation auprès d'entreprises et de recycleurs spécialisés. Une filière de valorisation des déchets organiques pourra être étudiée ultérieurement, si les études le justifient ; elle n'est pas opérationnelle à ce jour. J'insiste, en toute transparence, sur le stade actuel du projet : il s'agit d'une <b>idée en préparation</b>. TERAVION n'est ni une société déjà constituée ni une usine déjà opérationnelle.", stLetter))
    st.append(Paragraph("Les principales caractéristiques communiquées à ce stade — et à vérifier par l'étude de faisabilité — sont les suivantes : une capacité cible de <b>15 tonnes par heure (15 t/h)</b>, hypothèse de dimensionnement à valider ; un terrain identifié à Ouled Hamdane, d'une surface de <b>23 451 m²</b> (titre foncier 75/12954, prix annoncé de 700 000 MAD), <b>non acquis à ce jour</b> et dont la compatibilité avec l'activité devra être examinée ; un <b>hangar industriel d'environ 1 000 m²</b> envisagé à titre d'hypothèse de départ ; et un objectif de <b>20 à 30 emplois directs au démarrage</b>, à confirmer par l'étude technique. Aucun coût définitif, aucun contrat d'approvisionnement, aucun client et aucun financement ne sont à ce stade acquis ni présentés comme tels.", stLetter))
    st.append(Paragraph("Au regard de ces éléments, je souhaiterais discuter avec vos services de :", stLetter))
    st += Bullets([
        "l'<b>étude de faisabilité</b> à réaliser (technique, approvisionnements, commerciale, financière, juridique et environnementale) et les organismes ou bureaux d'études susceptibles d'être mobilisés ;",
        "l'<b>accompagnement du projet</b> par le CRI, notamment s'agissant du foncier envisagé, des procédures d'investissement et des autorisations applicables ;",
        "la <b>recherche d'investisseurs</b> et la <b>mise en relation</b> avec des partenaires financiers, industriels et techniques intéressés par l'économie circulaire et le tri des déchets ;",
        "les <b>dispositifs de financement et d'appui</b> pertinents (notamment Maroc PME et Tamwilcom), selon les conditions d'éligibilité en vigueur ;",
        "les <b>démarches administratives</b> à accomplir et les interlocuteurs compétents ;",
        "les <b>prochaines étapes</b> concrètes et, si possible, la désignation d'un interlocuteur de référence pour le suivi du dossier.",
    ])
    st.append(Paragraph("Au-delà de l'accompagnement relatif à l'étude de faisabilité, je souhaiterais également bénéficier de votre orientation et de votre appui dans <b>l'identification d'investisseurs potentiels</b>, la recherche de partenaires techniques et financiers ainsi que la <b>mise en relation</b> avec les organismes et acteurs susceptibles de contribuer à la concrétisation du projet TERAVION. Je sollicite également, dans la mesure de vos possibilités et de vos compétences, un accompagnement progressif permettant de faire évoluer cette initiative depuis son stade actuel de conception vers un projet industriel structuré, financé et réalisable.", stLetter))
    st.append(Paragraph("Le dossier joint présente le projet de manière détaillée, ainsi que les questions que je souhaiterais soumettre à vos services. Je me tiens à votre disposition pour tout complément d'information et pour convenir, selon vos disponibilités, de la date et du format de la rencontre. La présente demande peut également être introduite via votre plateforme d'accompagnement, si elle doit l'être par cette voie.", stLetter))
    st.append(Paragraph("Je vous remercie par avance de l'attention que vous porterez à cette demande et vous prie d'agréer, Monsieur le Directeur, l'expression de ma haute considération.", stLetter))
    st.append(Spacer(1, 22))
    sig = Paragraph(f"<font color=\"#43525C\" size=\"8\">SIGNATURE</font><br/><br/><br/><b>{PORTEUR}</b><br/>Porteur du projet TERAVION<br/>{EMAIL} — {TEL}", S("SigR", parent=stLetterAddr, alignment=TA_LEFT, fontSize=10.5, leading=15))
    stt = Table([["", sig]], colWidths=[W - 270, 270])
    stt.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
    st.append(stt)
    st.append(Spacer(1, 10))
    return st

def lettre_ormvad():
    st = []
    st += letterhead()
    dest = Paragraph("Monsieur le Directeur<br/>de l'Office Régional de Mise en Valeur<br/>Agricole des Doukkala (ORMVAD)<br/>16, avenue Mohammed VI<br/>El Jadida — Maroc", S("DestR2", parent=stLetterAddr, alignment=TA_LEFT))
    dt = Table([["", dest]], colWidths=[W - 270, 270])
    dt.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0), ("VALIGN", (0,0), (-1,-1), "TOP")]))
    st.append(dt)
    st.append(Spacer(1, 16))
    st.append(Paragraph("El Jadida, le 28 décembre 2026", S("DateR2", parent=stLetterAddr, alignment=TA_RIGHT)))
    st.append(Spacer(1, 10))
    st.append(Paragraph("<b>Objet :</b> Demande de rendez-vous et d'accompagnement technique et institutionnel — Projet TERAVION.", stLetterObj))
    st.append(Paragraph("<b>Pièce jointe :</b> Dossier institutionnel TERAVION destiné à l'Office Régional de Mise en Valeur Agricole des Doukkala.", stLetterObj))
    st.append(Paragraph("Monsieur le Directeur,", stLetter))
    st.append(Paragraph("J'ai l'honneur de solliciter un rendez-vous avec vos services afin de vous présenter le projet <b>TERAVION</b>, dont je suis le porteur, et de bénéficier de l'orientation technique et institutionnelle de l'Office Régional de Mise en Valeur Agricole des Doukkala pour étudier les possibilités de coopération entre ce projet industriel environnemental et le secteur agricole des Doukkala.", stLetter))
    st.append(Paragraph("TERAVION est un projet de création d'une unité industrielle de tri des déchets solides, envisagée à <b>Ouled Hamdane, dans la province d'El Jadida</b>. Sa première phase — la décision actuelle — consistera en la réception, la pesée, le tri, la séparation, la classification, la préparation et le stockage temporaire organisé de déchets solides recyclables, en vue de leur commercialisation auprès d'entreprises et de recycleurs spécialisés. À plus long terme, une <b>perspective de développement ultérieur</b> pourra être étudiée afin d'intégrer une filière de valorisation des déchets organiques : déchets organiques, résidus alimentaires et résidus agricoles compatibles, production de compost et de vermicompost, et autres procédés biologiques adaptés, si les études le justifient. Cette filière organique n'est ni lancée ni opérationnelle à ce jour, et aucune production de compost ou de vermicompost n'est revendiquée. J'insiste, en toute transparence, sur le stade actuel du projet : il s'agit d'une <b>idée en préparation</b>. TERAVION n'est ni une société déjà constituée ni une usine déjà opérationnelle.", stLetter))
    st.append(Paragraph("Les principales caractéristiques communiquées à ce stade — et à vérifier par l'étude de faisabilité — sont les suivantes : une capacité cible de <b>15 tonnes par heure (15 t/h)</b> pour l'unité de tri, hypothèse de dimensionnement à valider ; un terrain identifié à Ouled Hamdane, d'une surface de <b>23 451 m²</b> (titre foncier 75/12954, prix annoncé de 700 000 MAD), <b>non acquis à ce jour</b> ; un <b>hangar industriel d'environ 1 000 m²</b> envisagé à titre d'hypothèse de départ ; et un objectif de <b>20 à 30 emplois directs au démarrage</b>, à confirmer par l'étude technique. Aucun gisement organique n'est à ce jour documenté ni garanti pour le projet.", stLetter))
    st.append(Paragraph("C'est dans ce contexte que je souhaiterais discuter avec vos services :", stLetter))
    st += Bullets([
        "des possibilités d'<b>accompagnement technique</b> de l'ORMVAD pour l'étude des ressources agricoles et organiques du territoire ;",
        "des <b>ressources agricoles et organiques à étudier</b> : catégories de résidus, quantités et saisonnalité éventuelles, méthodes de caractérisation et analyses nécessaires ;",
        "des <b>besoins du secteur agricole</b>, notamment en matière d'amendements organiques, et des exigences de qualité et de conformité applicables à de futurs produits organiques ;",
        "des <b>partenaires potentiels</b> : agriculteurs, coopératives, organisations professionnelles agricoles, entreprises agricoles et agroalimentaires, organismes techniques et laboratoires compétents ;",
        "des possibilités d'<b>orientation et de mise en relation</b> avec ces acteurs, dans la limite des missions et des possibilités de l'Office ;",
        "des <b>programmes d'accompagnement pertinents</b> et des <b>étapes de préparation</b> de la future filière organique, le cas échéant.",
    ])
    st.append(Paragraph("Au-delà de l'accompagnement relatif à l'étude de la future filière organique, je souhaiterais également bénéficier de votre orientation et de votre appui, dans la limite de vos missions et de vos possibilités, dans <b>l'identification de partenaires agricoles, techniques et économiques</b> ainsi que dans la <b>mise en relation</b> avec les acteurs susceptibles de contribuer au développement du projet TERAVION. Je sollicite également un accompagnement progressif permettant de faire évoluer cette initiative depuis son stade actuel de conception vers un projet industriel structuré, étudié et réalisable.", stLetter))
    st.append(Paragraph("Le dossier joint présente le projet de manière détaillée, ainsi que les questions que je souhaiterais soumettre à vos services. Je me tiens à votre disposition pour tout complément d'information et pour convenir, selon vos disponibilités, de la date et du format de la rencontre.", stLetter))
    st.append(Paragraph("Je vous remercie par avance de l'attention que vous porterez à cette demande et vous prie d'agréer, Monsieur le Directeur, l'expression de ma haute considération.", stLetter))
    st.append(Spacer(1, 22))
    sig = Paragraph(f"<font color=\"#43525C\" size=\"8\">SIGNATURE</font><br/><br/><br/><b>{PORTEUR}</b><br/>Porteur du projet TERAVION<br/>{EMAIL} — {TEL}", S("SigR2", parent=stLetterAddr, alignment=TA_LEFT, fontSize=10.5, leading=15))
    stt = Table([["", sig]], colWidths=[W - 270, 270])
    stt.setStyle(TableStyle([("LEFTPADDING", (0,0), (-1,-1), 0), ("RIGHTPADDING", (0,0), (-1,-1), 0), ("TOPPADDING", (0,0), (-1,-1), 0), ("BOTTOMPADDING", (0,0), (-1,-1), 0)]))
    st.append(stt)
    st.append(Spacer(1, 10))
    return st

def annexe_letter_intro(titre):
    st = [H1(titre), Rule(),
          P("La lettre ci-après constitue une pièce indépendante du présent dossier, rédigée sur papier à en-tête du porteur. Elle est prête à être signée et déposée auprès de l'organisme destinataire, accompagnée du présent dossier.")]
    st.append(H3("Pièces composant le présent dossier"))
    rows = [
        ["1", "Couverture destinée à l'organisme destinataire"],
        ["2", "Sommaire"],
        ["3", "Résumé exécutif et présentation du projet TERAVION (fiche signalétique)"],
        ["4", "Concept et activités envisagées : première phase de tri des déchets solides et perspective ultérieure de valorisation organique"],
        ["5", "Données techniques et foncières connues à ce stade et état d'avancement (transparence)"],
        ["6", "Étude de faisabilité demandée (technique, approvisionnements, commerciale, financière, juridique et environnementale)"],
        ["7", "Demandes d'accompagnement, recherche d'investisseurs et de partenaires"],
        ["8", "Questions destinées à l'organisme destinataire et rendez-vous sollicité (feuille de route attendue)"],
        ["9", "Références institutionnelles vérifiées et coordonnées du porteur"],
        ["10", "Annexe : lettre officielle de demande de rendez-vous (pièce indépendante, prête à signer)"],
    ]
    st.append(DataTable(["N°", "Pièce"], rows, [36, W - 36]))
    st.append(Spacer(1, 4))
    st.append(P("<i>Aucune pièce justificative n'est jointe au présent dossier à ce stade</i> (notamment les documents relatifs au titre foncier envisagé, les devis ou les études) : ces éléments seront constitués au cours de l'étude de faisabilité sollicitée, à mesure de leur disponibilité."))
    return st

# ================= Assemblage =================
def build_cri():
    org_name = "Centre Régional d'Investissement de Casablanca-Settat (CRI)"
    story = []
    story += cover_story("CRI", "Centre Régional d'Investissement<br/>de Casablanca-Settat",
                         "Demande de rendez-vous et d'accompagnement pour l'étude de faisabilité,<br/>la recherche de partenaires et d'investisseurs")
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())
    story += sommaire()
    story.append(PageBreak())
    story += resume_exec_cri()
    # Ch.2 Presentation
    story.append(H1("2. Présentation du projet TERAVION"))
    story.append(Rule())
    story.append(P("TERAVION est un projet indépendant de création d'une unité industrielle destinée à organiser le tri et la valorisation des déchets dans la province d'El Jadida. Il est porté par <b>Mohamed Amine Boumaghdar</b>, domicilié dans la province d'El Jadida, qui conduit à ce jour la préparation du projet et la recherche de l'accompagnement nécessaire à son étude."))
    story.append(P("Le slogan du projet — « <i>Ensemble pour un Maroc plus durable</i> » — exprime sa finalité : contribuer, à l'échelle d'un territoire, à l'économie circulaire, à la réduction des déchets non valorisés et à la création d'emplois, en valorisant aujourd'hui des matières qui seraient autrement perdues. Le présent dossier, adressé au <b>Centre Régional d'Investissement de Casablanca-Settat</b>, vise à obtenir l'orientation et l'accompagnement du CRI pour faire passer TERAVION du stade de l'idée à celui d'un projet industriel étudié, dimensionné et finançable."))
    story += fiche_signaletique(org_name)
    story += section_concept("CRI")
    story += section_donnees("CRI")
    story += section_transparence()
    story += section_faisabilite("CRI")
    story += cri_ch7_demandes()
    story += cri_ch8_investisseurs()
    story += cri_ch9_questions()
    story += cri_ch10_rdv()
    story += cri_ch11_refs()
    # Coordonnees finales
    story.append(H2("Coordonnées du porteur du projet"))
    story.append(P(f"<b>{PORTEUR}</b> — Porteur du projet TERAVION<br/>El Jadida, Maroc<br/>Courriel : {EMAIL}<br/>Téléphone : {TEL}"))
    # Annexe lettre
    story += annexe_letter_intro("Annexe — Lettre officielle de demande de rendez-vous au CRI")
    story.append(NextPageTemplate("Letter"))
    story.append(PageBreak())
    story += lettre_cri()
    out = os.path.join(BASE, "TERAVION_Dossier_Institutionnel_CRI.pdf")
    build_doc(out, "Dossier institutionnel — CRI Casablanca-Settat", "CRI", story)
    print("OK", out)
    return out

def build_ormvad():
    org_name = "Office Régional de Mise en Valeur Agricole des Doukkala (ORMVAD)"
    story = []
    story += cover_story("ORMVAD", "Office Régional de Mise en Valeur<br/>Agricole des Doukkala",
                         "Demande de rendez-vous et d'accompagnement<br/>technique et institutionnel")
    story.append(NextPageTemplate("Body"))
    story.append(PageBreak())
    story += sommaire()
    story.append(PageBreak())
    story += resume_exec_ormvad()
    story.append(H1("2. Présentation du projet TERAVION"))
    story.append(Rule())
    story.append(P("TERAVION est un projet indépendant de création d'une unité industrielle destinée à organiser le tri et la valorisation des déchets dans la province d'El Jadida, au cœur du territoire des Doukkala. Il est porté par <b>Mohamed Amine Boumaghdar</b>, qui conduit à ce jour la préparation du projet et la recherche de l'accompagnement nécessaire à son étude."))
    story.append(P("Le slogan du projet — « <i>Ensemble pour un Maroc plus durable</i> » — exprime sa finalité : contribuer, à l'échelle d'un territoire agricole, à l'économie circulaire, à la réduction des déchets non valorisés et à la création d'emplois. Le présent dossier, adressé à <b>l'Office Régional de Mise en Valeur Agricole des Doukkala (ORMVAD)</b>, vise à obtenir l'orientation technique et institutionnelle de l'Office sur les interfaces entre le projet et le secteur agricole — en particulier s'agissant de la perspective future de valorisation des matières organiques — ainsi que sur les acteurs du territoire susceptibles d'y contribuer."))
    story += fiche_signaletique(org_name)
    story += section_concept("ORMVAD")
    story += section_donnees("ORMVAD")
    story += section_transparence()
    story += section_faisabilite("ORMVAD")
    story += ormvad_ch7_agricole()
    story += ormvad_ch8_demandes()
    story += ormvad_ch9_partenaires()
    story += ormvad_ch10_questions()
    story += ormvad_ch11_rdv()
    story += ormvad_ch12_refs()
    story.append(H2("Coordonnées du porteur du projet"))
    story.append(P(f"<b>{PORTEUR}</b> — Porteur du projet TERAVION<br/>El Jadida, Maroc<br/>Courriel : {EMAIL}<br/>Téléphone : {TEL}"))
    story += annexe_letter_intro("Annexe — Lettre officielle de demande de rendez-vous à l'ORMVAD")
    story.append(NextPageTemplate("Letter"))
    story.append(PageBreak())
    story += lettre_ormvad()
    out = os.path.join(BASE, "TERAVION_Dossier_Institutionnel_ORMVAD.pdf")
    build_doc(out, "Dossier institutionnel — ORMVAD Doukkala", "ORMVAD", story)
    print("OK", out)
    return out

if __name__ == "__main__":
    build_cri()
    build_ormvad()
