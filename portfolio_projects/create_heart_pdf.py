"""
Générateur de Guides PDF pour les Projets Data Science
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Image, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
import os

def create_heart_disease_pdf():
    """Crée le guide PDF pour le projet de prédiction des maladies cardiaques"""
    
    pdf_path = '/home/claude/portfolio_projects/heart_disease/GUIDE_Prediction_Maladies_Cardiaques.pdf'
    doc = SimpleDocTemplate(pdf_path, pagesize=A4,
                           leftMargin=0.75*inch, rightMargin=0.75*inch,
                           topMargin=inch, bottomMargin=inch)
    
    story = []
    styles = getSampleStyleSheet()
    
    # Styles personnalisés
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#3498db'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    subheading_style = ParagraphStyle(
        'CustomSubHeading',
        parent=styles['Heading3'],
        fontSize=13,
        textColor=colors.HexColor('#e74c3c'),
        spaceAfter=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=16
    )
    
    code_style = ParagraphStyle(
        'CodeBlock',
        parent=styles['Code'],
        fontSize=9,
        fontName='Courier',
        textColor=colors.HexColor('#2c3e50'),
        backColor=colors.HexColor('#ecf0f1'),
        leftIndent=20,
        spaceAfter=12,
        spaceBefore=6
    )
    
    # Page de titre
    story.append(Spacer(1, 1.5*inch))
    story.append(Paragraph("Guide Complet", title_style))
    story.append(Paragraph("Prédiction des Maladies Cardiaques", title_style))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("Modèles de Machine Learning pour l'Estimation des Risques Cardiovasculaires", 
                          ParagraphStyle('subtitle', parent=styles['Normal'], fontSize=14, 
                                       alignment=TA_CENTER, textColor=colors.HexColor('#7f8c8d'))))
    story.append(Spacer(1, 1*inch))
    story.append(Paragraph("Un projet de Data Science", 
                          ParagraphStyle('author', parent=styles['Normal'], fontSize=12, 
                                       alignment=TA_CENTER, textColor=colors.HexColor('#95a5a6'))))
    story.append(PageBreak())
    
    # Table des matières
    story.append(Paragraph("Table des Matières", heading_style))
    story.append(Spacer(1, 0.2*inch))
    
    toc_data = [
        ["1.", "Introduction et Objectifs", "3"],
        ["2.", "Comprendre les Données", "4"],
        ["3.", "Exploration Visuelle des Données", "5"],
        ["4.", "Préparation des Données", "6"],
        ["5.", "Modèle 1: Régression Logistique", "7"],
        ["6.", "Modèle 2: Forêt Aléatoire (Random Forest)", "8"],
        ["7.", "Évaluation et Comparaison", "9"],
        ["8.", "Interprétation des Résultats", "10"],
        ["9.", "Conclusion et Recommandations", "11"],
    ]
    
    toc_table = Table(toc_data, colWidths=[0.5*inch, 4.5*inch, 0.8*inch])
    toc_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#3498db')),
        ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
        ('ALIGN', (-1, 0), (-1, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(toc_table)
    story.append(PageBreak())
    
    # Section 1: Introduction
    story.append(Paragraph("1. Introduction et Objectifs", heading_style))
    story.append(Paragraph(
        """Les maladies cardiovasculaires représentent la première cause de mortalité dans le monde. 
        Ce projet développe des modèles prédictifs pour identifier les personnes à risque élevé de 
        développer une maladie cardiaque, permettant une intervention précoce et une meilleure 
        prévention.""",
        body_style
    ))
    
    story.append(Paragraph("Objectifs du Projet", subheading_style))
    objectives = [
        "Analyser les facteurs de risque cardiovasculaire dans une population de 1000 patients",
        "Développer deux modèles prédictifs: Régression Logistique et Random Forest",
        "Comparer les performances des modèles avec des métriques appropriées",
        "Identifier les variables les plus importantes pour la prédiction",
        "Fournir des insights actionnables pour les professionnels de santé"
    ]
    for obj in objectives:
        story.append(Paragraph(f"• {obj}", body_style))
    
    story.append(Paragraph("Technologies Utilisées", subheading_style))
    story.append(Paragraph(
        """<b>Python</b> avec les bibliothèques: <b>Pandas</b> (manipulation de données), 
        <b>NumPy</b> (calculs numériques), <b>Scikit-learn</b> (modèles ML), 
        <b>Matplotlib & Seaborn</b> (visualisations).""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 2: Données
    story.append(Paragraph("2. Comprendre les Données", heading_style))
    story.append(Paragraph(
        """Notre dataset comprend 1000 patients avec 11 variables prédictives et une variable cible. 
        Chaque variable représente un indicateur médical important pour évaluer le risque cardiovasculaire.""",
        body_style
    ))
    
    story.append(Paragraph("Variables du Dataset", subheading_style))
    
    data_description = [
        ["Variable", "Description", "Type"],
        ["age", "Âge du patient (29-77 ans)", "Numérique"],
        ["sex", "Sexe (0: Femme, 1: Homme)", "Catégoriel"],
        ["chest_pain", "Type de douleur thoracique (0-3)", "Catégoriel"],
        ["resting_bp", "Pression artérielle au repos (mmHg)", "Numérique"],
        ["cholesterol", "Cholestérol sérique (mg/dL)", "Numérique"],
        ["fasting_bs", "Glycémie à jeun > 120 (0/1)", "Binaire"],
        ["resting_ecg", "Résultats ECG au repos (0-2)", "Catégoriel"],
        ["max_hr", "Fréquence cardiaque max", "Numérique"],
        ["exercise_angina", "Angine induite par l'exercice", "Binaire"],
        ["oldpeak", "Dépression du segment ST", "Numérique"],
        ["st_slope", "Pente du segment ST (0-2)", "Catégoriel"],
        ["heart_disease", "Maladie cardiaque (CIBLE)", "Binaire"],
    ]
    
    data_table = Table(data_description, colWidths=[1.3*inch, 2.7*inch, 1*inch])
    data_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#ecf0f1')]),
    ]))
    story.append(data_table)
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph("Répartition des Classes", subheading_style))
    story.append(Paragraph(
        """Le dataset contient <b>59% de patients sains</b> et <b>41% de patients avec maladie cardiaque</b>. 
        Cette distribution relativement équilibrée facilite l'entraînement de modèles performants.""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 3: Exploration
    story.append(Paragraph("3. Exploration Visuelle des Données", heading_style))
    story.append(Paragraph(
        """Avant de construire nos modèles, nous explorons les données pour comprendre les relations 
        entre les variables et identifier les patterns importants.""",
        body_style
    ))
    
    story.append(Paragraph("Étape 1: Génération des Données", subheading_style))
    story.append(Paragraph(
        """Le code commence par créer un dataset synthétique mais réaliste de 1000 patients avec des 
        corrélations médicalement plausibles entre les variables:""",
        body_style
    ))
    story.append(Paragraph(
        """<font face="Courier" size="9">
        # Création des variables avec distributions réalistes<br/>
        data = {<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'age': np.random.normal(54, 10, n_samples),<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'cholesterol': np.random.normal(245, 52, n_samples),<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;...<br/>
        }
        </font>""",
        code_style
    ))
    
    story.append(Paragraph("Étape 2: Visualisations Exploratoires", subheading_style))
    story.append(Paragraph(
        """Quatre visualisations clés nous aident à comprendre les données:""",
        body_style
    ))
    
    viz_list = [
        "<b>Distribution de l'âge:</b> Les patients avec maladie cardiaque sont en moyenne plus âgés (pic vers 60 ans)",
        "<b>Cholestérol vs Âge:</b> Montre une corrélation positive et aide à identifier les groupes à risque",
        "<b>Douleur thoracique:</b> Certains types de douleur sont plus associés aux maladies cardiaques",
        "<b>Matrice de corrélation:</b> Révèle les relations entre toutes les variables numériques"
    ]
    for item in viz_list:
        story.append(Paragraph(f"• {item}", body_style))
    
    story.append(Paragraph("Insights Clés de l'Exploration", subheading_style))
    story.append(Paragraph(
        """✓ L'âge est fortement corrélé au risque de maladie cardiaque<br/>
        ✓ Le cholestérol élevé est un facteur de risque important<br/>
        ✓ La dépression du segment ST (oldpeak) montre une forte association<br/>
        ✓ Certaines combinaisons de variables sont particulièrement prédictives""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 4: Préparation
    story.append(Paragraph("4. Préparation des Données", heading_style))
    story.append(Paragraph(
        """Avant l'entraînement, nous préparons soigneusement les données pour optimiser les performances 
        des modèles.""",
        body_style
    ))
    
    story.append(Paragraph("Étape 1: Séparation Train/Test", subheading_style))
    story.append(Paragraph(
        """Nous divisons les données en deux ensembles:""",
        body_style
    ))
    story.append(Paragraph(
        """• <b>Ensemble d'entraînement (80%)</b>: 800 patients pour entraîner les modèles<br/>
        • <b>Ensemble de test (20%)</b>: 200 patients pour évaluer les performances""",
        body_style
    ))
    story.append(Paragraph(
        """<font face="Courier" size="9">
        X_train, X_test, y_train, y_test = train_test_split(<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;X, y, test_size=0.2, random_state=42, stratify=y<br/>
        )
        </font>""",
        code_style
    ))
    
    story.append(Paragraph(
        """Le paramètre <b>stratify=y</b> garantit que les proportions de malades/sains sont 
        identiques dans train et test.""",
        body_style
    ))
    
    story.append(Paragraph("Étape 2: Standardisation des Variables", subheading_style))
    story.append(Paragraph(
        """Les variables ont des échelles différentes (âge: 29-77, cholestérol: 120-400). 
        La standardisation met toutes les variables sur une échelle comparable:""",
        body_style
    ))
    story.append(Paragraph(
        """<font face="Courier" size="9">
        scaler = StandardScaler()<br/>
        X_train_scaled = scaler.fit_transform(X_train)<br/>
        X_test_scaled = scaler.transform(X_test)
        </font>""",
        code_style
    ))
    
    story.append(Paragraph(
        """<b>Important:</b> Le scaler est ajusté (fit) uniquement sur le train pour éviter le data leakage. 
        Le test est seulement transformé avec les paramètres du train.""",
        body_style
    ))
    
    story.append(Paragraph("Pourquoi Standardiser?", subheading_style))
    story.append(Paragraph(
        """• Améliore la convergence des algorithmes d'optimisation<br/>
        • Évite que les variables à grande échelle dominent le modèle<br/>
        • Nécessaire pour la régression logistique<br/>
        • Améliore l'interprétation des coefficients""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 5: Régression Logistique
    story.append(Paragraph("5. Modèle 1: Régression Logistique", heading_style))
    story.append(Paragraph(
        """La régression logistique est un modèle linéaire qui prédit la probabilité d'appartenir à 
        une classe (ici, avoir une maladie cardiaque).""",
        body_style
    ))
    
    story.append(Paragraph("Comment Fonctionne la Régression Logistique?", subheading_style))
    story.append(Paragraph(
        """Le modèle calcule une <b>combinaison linéaire</b> des variables d'entrée, puis applique 
        une <b>fonction sigmoïde</b> pour obtenir une probabilité entre 0 et 1:""",
        body_style
    ))
    story.append(Paragraph(
        """<b>Probabilité = 1 / (1 + e^-(w₁x₁ + w₂x₂ + ... + b))</b>""",
        body_style
    ))
    story.append(Paragraph(
        """où w₁, w₂, ... sont les poids appris et b est le biais.""",
        body_style
    ))
    
    story.append(Paragraph("Optimisation des Hyperparamètres", subheading_style))
    story.append(Paragraph(
        """Nous utilisons GridSearchCV pour trouver le meilleur paramètre de régularisation C:""",
        body_style
    ))
    story.append(Paragraph(
        """<font face="Courier" size="9">
        param_grid = {'C': [0.01, 0.1, 1, 10]}<br/>
        lr_grid = GridSearchCV(LogisticRegression(), param_grid, <br/>
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;cv=5, scoring='roc_auc')
        </font>""",
        code_style
    ))
    
    story.append(Paragraph("Interprétation du Paramètre C", subheading_style))
    story.append(Paragraph(
        """• <b>C petit (0.01)</b>: Forte régularisation, modèle simple, peut sous-ajuster<br/>
        • <b>C grand (10)</b>: Faible régularisation, modèle complexe, peut sur-ajuster<br/>
        • Le GridSearch trouve: <b>C=1</b> (équilibre optimal)""",
        body_style
    ))
    
    story.append(Paragraph("Résultats de la Régression Logistique", subheading_style))
    
    results_lr = [
        ["Métrique", "Valeur", "Interprétation"],
        ["ROC-AUC", "0.794", "Bonne capacité de discrimination"],
        ["Précision (malades)", "69.0%", "69% des prédictions 'malade' sont correctes"],
        ["Rappel (malades)", "59.8%", "Détecte 60% des vrais malades"],
        ["Accuracy globale", "72%", "72% de prédictions correctes au total"],
    ]
    
    results_table_lr = Table(results_lr, colWidths=[1.5*inch, 1*inch, 2.5*inch])
    results_table_lr.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fadbd8')]),
    ]))
    story.append(results_table_lr)
    story.append(PageBreak())
    
    # Section 6: Random Forest
    story.append(Paragraph("6. Modèle 2: Forêt Aléatoire (Random Forest)", heading_style))
    story.append(Paragraph(
        """Le Random Forest est un ensemble d'arbres de décision qui vote pour faire des prédictions. 
        C'est un modèle plus complexe et non-linéaire.""",
        body_style
    ))
    
    story.append(Paragraph("Comment Fonctionne le Random Forest?", subheading_style))
    story.append(Paragraph(
        """1. <b>Construction de multiples arbres</b>: Le modèle crée 100-200 arbres de décision<br/>
        2. <b>Bootstrap sampling</b>: Chaque arbre est entraîné sur un échantillon aléatoire<br/>
        3. <b>Random features</b>: À chaque split, seul un sous-ensemble de features est considéré<br/>
        4. <b>Vote majoritaire</b>: La prédiction finale est la moyenne des prédictions de tous les arbres""",
        body_style
    ))
    
    story.append(Paragraph("Optimisation des Hyperparamètres", subheading_style))
    story.append(Paragraph(
        """Nous optimisons plusieurs paramètres simultanément:""",
        body_style
    ))
    story.append(Paragraph(
        """<font face="Courier" size="9">
        param_grid = {<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'n_estimators': [100, 200],  # Nombre d'arbres<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'max_depth': [10, 15, 20],   # Profondeur max<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'min_samples_split': [2, 5], # Min pour split<br/>
        &nbsp;&nbsp;&nbsp;&nbsp;'min_samples_leaf': [1, 2]   # Min dans feuille<br/>
        }
        </font>""",
        code_style
    ))
    
    story.append(Paragraph("Meilleurs Paramètres Trouvés", subheading_style))
    story.append(Paragraph(
        """• <b>n_estimators=100</b>: 100 arbres suffisent pour une bonne performance<br/>
        • <b>max_depth=10</b>: Profondeur limitée pour éviter le sur-apprentissage<br/>
        • <b>min_samples_split=5</b>: Nécessite au moins 5 échantillons pour créer un split<br/>
        • <b>min_samples_leaf=1</b>: Autorise des feuilles avec 1 seul échantillon""",
        body_style
    ))
    
    story.append(Paragraph("Résultats du Random Forest", subheading_style))
    
    results_rf = [
        ["Métrique", "Valeur", "Interprétation"],
        ["ROC-AUC", "0.814", "Meilleure discrimination que LR"],
        ["Précision (malades)", "75.8%", "Moins de faux positifs"],
        ["Rappel (malades)", "57.3%", "Légèrement moins sensible que LR"],
        ["Accuracy globale", "75%", "Meilleure performance globale"],
    ]
    
    results_table_rf = Table(results_rf, colWidths=[1.5*inch, 1*inch, 2.5*inch])
    results_table_rf.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#d5f4e6')]),
    ]))
    story.append(results_table_rf)
    
    story.append(Paragraph("Importance des Variables", subheading_style))
    story.append(Paragraph(
        """Le Random Forest nous indique quelles variables sont les plus importantes pour la prédiction:""",
        body_style
    ))
    story.append(Paragraph(
        """1. <b>oldpeak</b> (dépression ST): Le facteur le plus prédictif<br/>
        2. <b>max_hr</b> (fréquence cardiaque): Très important<br/>
        3. <b>age</b>: Le vieillissement augmente le risque<br/>
        4. <b>cholesterol</b>: Niveau élevé = risque accru<br/>
        5. <b>chest_pain</b>: Type de douleur thoracique""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 7: Évaluation
    story.append(Paragraph("7. Évaluation et Comparaison des Modèles", heading_style))
    story.append(Paragraph(
        """Nous comparons les deux modèles selon plusieurs critères pour déterminer lequel est 
        le plus approprié pour ce problème médical.""",
        body_style
    ))
    
    story.append(Paragraph("Comprendre les Métriques", subheading_style))
    story.append(Paragraph(
        """<b>ROC-AUC (Area Under the Curve)</b>: Mesure la capacité du modèle à distinguer les classes. 
        Plus proche de 1.0, mieux c'est. Valeur > 0.8 = très bonne performance.""",
        body_style
    ))
    story.append(Paragraph(
        """<b>Précision</b>: Parmi les patients prédits 'malades', combien le sont vraiment? 
        Important pour éviter les fausses alarmes.""",
        body_style
    ))
    story.append(Paragraph(
        """<b>Rappel</b>: Parmi les vrais malades, combien sont détectés? 
        Crucial en médecine pour ne pas manquer des patients à risque.""",
        body_style
    ))
    
    story.append(Paragraph("Matrice de Confusion", subheading_style))
    story.append(Paragraph(
        """La matrice de confusion montre les 4 types de prédictions possibles:""",
        body_style
    ))
    
    confusion_example = [
        ["", "Prédit: Sain", "Prédit: Malade"],
        ["Vrai: Sain", "Vrais Négatifs (VN)", "Faux Positifs (FP)"],
        ["Vrai: Malade", "Faux Négatifs (FN)", "Vrais Positifs (VP)"],
    ]
    
    confusion_table = Table(confusion_example, colWidths=[1.5*inch, 1.75*inch, 1.75*inch])
    confusion_table.setStyle(TableStyle([
        ('BACKGROUND', (1, 0), (-1, 0), colors.HexColor('#34495e')),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (1, 1), (1, 1), colors.HexColor('#2ecc71')),
        ('BACKGROUND', (2, 2), (2, 2), colors.HexColor('#2ecc71')),
        ('BACKGROUND', (2, 1), (2, 1), colors.HexColor('#e74c3c')),
        ('BACKGROUND', (1, 2), (1, 2), colors.HexColor('#e74c3c')),
    ]))
    story.append(confusion_table)
    
    story.append(Spacer(1, 0.2*inch))
    story.append(Paragraph(
        """• <b>VN et VP</b>: Prédictions correctes (sur la diagonale)<br/>
        • <b>FP</b>: Fausse alarme (personne saine diagnostiquée malade)<br/>
        • <b>FN</b>: Cas manqué (personne malade non détectée) ⚠️ Très problématique en médecine!""",
        body_style
    ))
    
    story.append(Paragraph("Comparaison Finale", subheading_style))
    
    final_comparison = [
        ["Critère", "Régression Logistique", "Random Forest", "Gagnant"],
        ["ROC-AUC", "0.794", "0.814 ✓", "RF"],
        ["Précision", "69.0%", "75.8% ✓", "RF"],
        ["Rappel", "59.8% ✓", "57.3%", "LR"],
        ["Interprétabilité", "Élevée ✓", "Faible", "LR"],
        ["Temps d'entraînement", "Rapide ✓", "Plus lent", "LR"],
    ]
    
    final_table = Table(final_comparison, colWidths=[1.5*inch, 1.3*inch, 1.3*inch, 0.9*inch])
    final_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#34495e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#ecf0f1')]),
    ]))
    story.append(final_table)
    story.append(PageBreak())
    
    # Section 8: Interprétation
    story.append(Paragraph("8. Interprétation des Résultats", heading_style))
    story.append(Paragraph(
        """Au-delà des chiffres, que nous disent ces modèles sur les maladies cardiaques?""",
        body_style
    ))
    
    story.append(Paragraph("Points Clés de l'Analyse", subheading_style))
    story.append(Paragraph(
        """<b>1. Le Random Forest est globalement meilleur</b><br/>
        Avec un ROC-AUC de 0.814 contre 0.794, le RF montre une capacité supérieure à discriminer 
        les patients malades des patients sains. Sa précision plus élevée (75.8%) signifie moins de 
        fausses alarmes.""",
        body_style
    ))
    
    story.append(Paragraph(
        """<b>2. Trade-off Précision vs Rappel</b><br/>
        Le RF a une meilleure précision mais un rappel légèrement inférieur. En contexte médical, 
        on pourrait préférer le rappel plus élevé de la Régression Logistique (59.8%) pour ne pas 
        manquer de patients malades, quitte à avoir plus de faux positifs.""",
        body_style
    ))
    
    story.append(Paragraph(
        """<b>3. Facteurs de Risque Identifiés</b><br/>
        L'analyse d'importance des variables révèle que:""",
        body_style
    ))
    story.append(Paragraph(
        """• La <b>dépression du segment ST (oldpeak)</b> est le prédicteur #1<br/>
        • La <b>fréquence cardiaque maximale</b> est critique<br/>
        • L'<b>âge</b> joue un rôle important mais pas déterminant seul<br/>
        • Le <b>type de douleur thoracique</b> est un indicateur fiable<br/>
        • Le <b>cholestérol</b> contribue mais moins que prévu""",
        body_style
    ))
    
    story.append(Paragraph("Limitations et Précautions", subheading_style))
    story.append(Paragraph(
        """⚠️ <b>Dataset synthétique</b>: Les données sont simulées, les performances en conditions 
        réelles pourraient différer.<br/>
        ⚠️ <b>Taille limitée</b>: 1000 patients est un échantillon relativement petit en médecine.<br/>
        ⚠️ <b>Pas de validation externe</b>: Les modèles n'ont pas été testés sur un hôpital différent.<br/>
        ⚠️ <b>Variables manquantes</b>: Des facteurs comme l'historique familial ne sont pas inclus.""",
        body_style
    ))
    
    story.append(Paragraph("Recommandations pour l'Utilisation", subheading_style))
    story.append(Paragraph(
        """✓ Utiliser le modèle comme <b>outil d'aide à la décision</b>, pas de diagnostic automatique<br/>
        ✓ Toujours faire vérifier les prédictions par un professionnel de santé<br/>
        ✓ Ajuster le seuil de décision selon le contexte (screening vs diagnostic)<br/>
        ✓ Mettre à jour régulièrement les modèles avec de nouvelles données<br/>
        ✓ Surveiller les performances en production (drift des données)""",
        body_style
    ))
    story.append(PageBreak())
    
    # Section 9: Conclusion
    story.append(Paragraph("9. Conclusion et Recommandations", heading_style))
    story.append(Paragraph(
        """Ce projet a démontré comment le machine learning peut aider à identifier les personnes 
        à risque de maladies cardiovasculaires avec une précision encourageante.""",
        body_style
    ))
    
    story.append(Paragraph("Résumé des Résultats", subheading_style))
    story.append(Paragraph(
        """✅ <b>Deux modèles performants développés</b>: Régression Logistique et Random Forest<br/>
        ✅ <b>Random Forest légèrement supérieur</b>: ROC-AUC de 0.814<br/>
        ✅ <b>Facteurs de risque identifiés</b>: oldpeak, max_hr, age, cholestérol<br/>
        ✅ <b>75% de précision globale</b>: Performance cliniquement utile<br/>
        ✅ <b>Méthodologie rigoureuse</b>: Train/test split, standardisation, validation croisée""",
        body_style
    ))
    
    story.append(Paragraph("Prochaines Étapes", subheading_style))
    story.append(Paragraph(
        """<b>1. Amélioration des Modèles</b><br/>
        • Tester d'autres algorithmes (XGBoost, Réseaux de Neurones)<br/>
        • Optimiser le seuil de décision pour un meilleur rappel<br/>
        • Implémenter du stacking ou ensemble learning<br/>
        • Ajouter plus de features (historique familial, lifestyle)""",
        body_style
    ))
    
    story.append(Paragraph(
        """<b>2. Validation Clinique</b><br/>
        • Collecter des données réelles d'hôpitaux<br/>
        • Validation croisée sur plusieurs institutions<br/>
        • Étude de l'impact sur les décisions médicales<br/>
        • Analyse coût-bénéfice du déploiement""",
        body_style
    ))
    
    story.append(Paragraph(
        """<b>3. Déploiement</b><br/>
        • Développer une interface web pour les cliniciens<br/>
        • API REST pour intégration dans dossiers médicaux électroniques<br/>
        • Dashboard de monitoring des performances<br/>
        • Système d'alertes pour cas à haut risque""",
        body_style
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("Impact Potentiel", subheading_style))
    story.append(Paragraph(
        """Un système comme celui-ci, déployé à grande échelle, pourrait:""",
        body_style
    ))
    story.append(Paragraph(
        """• <b>Sauver des vies</b> en détectant les patients à risque plus tôt<br/>
        • <b>Réduire les coûts</b> de santé par la prévention<br/>
        • <b>Optimiser les ressources</b> médicales en priorisant les cas urgents<br/>
        • <b>Améliorer les parcours</b> de soins des patients<br/>
        • <b>Guider les politiques</b> de santé publique""",
        body_style
    ))
    
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph("Message Final", subheading_style))
    story.append(Paragraph(
        """Ce projet illustre la puissance du machine learning en santé. Avec des données de qualité, 
        une méthodologie rigoureuse et une collaboration étroite avec les professionnels de santé, 
        l'IA peut devenir un outil précieux pour améliorer les soins et sauver des vies.""",
        body_style
    ))
    
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        """<b>Merci d'avoir lu ce guide!</b> Pour toute question ou suggestion, n'hésitez pas à me contacter.""",
        ParagraphStyle('final', parent=body_style, alignment=TA_CENTER, fontSize=12, 
                      textColor=colors.HexColor('#3498db'))
    ))
    
    # Build PDF
    doc.build(story)
    print(f"✅ PDF généré: {pdf_path}")


if __name__ == "__main__":
    create_heart_disease_pdf()
    print("\n✅ Guide PDF créé avec succès pour le projet Maladies Cardiaques!")
