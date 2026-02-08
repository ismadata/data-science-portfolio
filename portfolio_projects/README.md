# Portfolio de Projets Data Science

## 📚 Vue d'Ensemble

Ce repository contient trois projets complets de data science, chacun démontrant des compétences clés en analyse de données, machine learning, et visualisation. Tous les projets incluent du code propre et bien documenté, des analyses approfondies, et des guides PDF détaillés en français.

## 🎯 Projets Inclus

### 1. 🫀 Prédiction des Maladies Cardiaques
**Domaine**: Santé / Médecine  
**Techniques**: Régression Logistique, Random Forest, GridSearchCV  
**Highlights**:
- 1000 patients analysés avec 11 variables médicales
- ROC-AUC de 0.814 (Random Forest)
- Identification des facteurs de risque cardiovasculaire
- Matrices de confusion et courbes ROC
- Feature importance pour interprétabilité

**Compétences démontrées**:
✓ Préparation de données médicales  
✓ Optimisation d'hyperparamètres  
✓ Métriques de classification  
✓ Interprétation clinique des résultats  

---

### 2. 💳 Détection de Fraudes Bancaires
**Domaine**: Finance / Sécurité  
**Techniques**: Isolation Forest, Régression Logistique, Gestion du déséquilibre  
**Highlights**:
- 5000 transactions (95% légitimes, 5% fraudes)
- Comparaison supervisé vs non supervisé
- Précision parfaite (100%) avec Logistic Regression
- Isolation Forest: 97% de rappel
- Analyse des patterns de fraude

**Compétences démontrées**:
✓ Détection d'anomalies  
✓ Datasets déséquilibrés  
✓ Métriques métier (coût des erreurs)  
✓ Feature engineering  

---

### 3. 🍁 Analyse du Diabète au Canada
**Domaine**: Santé Publique / Analyse Exploratoire  
**Techniques**: Analyse de corrélation, Tests statistiques, Visualisation géographique  
**Highlights**:
- 13 provinces/territoires analysés
- 38M d'habitants, 3.2M de cas de diabète
- Corrélations fortes identifiées (revenu: -0.818, obésité: +0.743)
- Analyse régionale approfondie
- Recommandations de santé publique

**Compétences démontrées**:
✓ Analyse exploratoire avancée  
✓ Tests statistiques (Pearson)  
✓ Visualisations multiples  
✓ Insights actionnables  

---

## 📂 Structure du Repository

```
portfolio_projects/
│
├── heart_disease/
│   ├── data/
│   │   └── heart_disease_data.csv
│   ├── visualizations/
│   │   ├── 01_exploration.png
│   │   └── 02_model_results.png
│   ├── reports/
│   │   └── model_comparison.csv
│   ├── heart_disease_analysis.py
│   ├── GUIDE_Prediction_Maladies_Cardiaques.pdf  ⭐
│   └── README.md
│
├── fraud_detection/
│   ├── data/
│   │   └── transactions.csv
│   ├── visualizations/
│   │   ├── 01_exploration.png
│   │   └── 02_model_results.png
│   ├── reports/
│   │   ├── model_comparison.csv
│   │   └── detailed_report.txt
│   ├── fraud_detection_analysis.py
│   ├── GUIDE_Detection_Fraudes.pdf  ⭐
│   └── README.md
│
├── diabetes_canada/
│   ├── data/
│   │   └── diabetes_canada.csv
│   ├── visualizations/
│   │   ├── 01_exploration.png
│   │   ├── 02_regional_analysis.png
│   │   └── 03_socioeconomic_analysis.png
│   ├── reports/
│   │   ├── summary_statistics.csv
│   │   ├── regional_summary.csv
│   │   └── detailed_analysis.txt
│   ├── diabetes_analysis.py
│   ├── GUIDE_Diabete_Canada.pdf  ⭐
│   └── README.md
│
└── README.md (ce fichier)
```

## 🚀 Démarrage Rapide

### Prérequis
```bash
# Python 3.12+
pip install pandas numpy scikit-learn matplotlib seaborn scipy
```

### Exécution des Projets

**Projet 1 - Maladies Cardiaques:**
```bash
cd heart_disease
python heart_disease_analysis.py
```

**Projet 2 - Fraudes Bancaires:**
```bash
cd fraud_detection
python fraud_detection_analysis.py
```

**Projet 3 - Diabète Canada:**
```bash
cd diabetes_canada
python diabetes_analysis.py
```

Chaque script:
- Génère les données nécessaires
- Effectue l'analyse complète
- Crée toutes les visualisations
- Produit les rapports de résultats

## 📊 Aperçu des Résultats

### Performance des Modèles

| Projet | Modèle | Métrique Clé | Performance |
|--------|--------|--------------|-------------|
| Maladies Cardiaques | Random Forest | ROC-AUC | 0.814 |
| Maladies Cardiaques | Régression Logistique | ROC-AUC | 0.794 |
| Fraudes Bancaires | Régression Logistique | Précision/Rappel | 100% / 100% |
| Fraudes Bancaires | Isolation Forest | Précision/Rappel | 87% / 97% |
| Diabète Canada | Corrélation Revenu | Pearson r | -0.818*** |
| Diabète Canada | Corrélation Obésité | Pearson r | +0.743** |

### Visualisations Clés

Chaque projet inclut plusieurs visualisations professionnelles:
- 📈 Distributions et histogrammes
- 🎯 Scatter plots avec encodage de couleur
- 🔥 Heatmaps de corrélation
- 📊 Bar charts et box plots
- 🎭 Matrices de confusion
- 📉 Courbes ROC et Precision-Recall
- 🌳 Feature importance

## 💡 Compétences Techniques Démontrées

### Machine Learning
- ✅ Classification binaire (Logistic Regression, Random Forest)
- ✅ Détection d'anomalies (Isolation Forest)
- ✅ Optimisation d'hyperparamètres (GridSearchCV)
- ✅ Validation croisée
- ✅ Gestion du déséquilibre de classes

### Data Processing
- ✅ Nettoyage et préparation de données
- ✅ Feature engineering
- ✅ Standardisation et normalisation
- ✅ Train/test split stratifié
- ✅ Gestion des valeurs aberrantes

### Analyse Statistique
- ✅ Tests de corrélation (Pearson)
- ✅ Statistiques descriptives
- ✅ Tests de significativité
- ✅ Analyse multivariée

### Visualisation
- ✅ Matplotlib et Seaborn
- ✅ Visualisations multiples et complexes
- ✅ Palettes de couleurs professionnelles
- ✅ Annotations et labels informatifs
- ✅ Exports haute résolution (300 DPI)

### Bonnes Pratiques
- ✅ Code propre et commenté
- ✅ Structure de projet organisée
- ✅ Documentation complète (README + PDF)
- ✅ Reproductibilité (random_state, requirements)
- ✅ Gestion des erreurs et warnings

## 📖 Documentation

### Guides PDF Inclus

Chaque projet inclut un **guide PDF détaillé en français** qui explique:

1. **Introduction et objectifs** - Contexte et buts du projet
2. **Compréhension des données** - Description détaillée de chaque variable
3. **Exploration visuelle** - Analyse des patterns et relations
4. **Préparation des données** - Étapes de preprocessing expliquées
5. **Modélisation** - Fonctionnement des algorithmes en termes simples
6. **Évaluation** - Interprétation des métriques et résultats
7. **Insights** - Conclusions actionnables
8. **Recommandations** - Prochaines étapes et améliorations

**Format**: Les guides sont conçus pour être accessibles à quelqu'un **sans background technique**, avec des explications claires et des exemples concrets.

### READMEs Individuels

Chaque projet a un README.md détaillé avec:
- Description du projet et objectifs
- Structure du dataset
- Technologies utilisées
- Instructions d'installation et d'exécution
- Résultats et métriques
- Visualisations
- Améliorations possibles

## 🎓 Contexte d'Apprentissage

Ces projets ont été développés pour démontrer:
- Capacité à mener un projet de data science de A à Z
- Compréhension approfondie des algorithmes ML
- Rigueur méthodologique (train/test, validation)
- Communication des résultats (visualisations, rapports)
- Adaptation aux différents domaines (santé, finance, public)

## 🔄 Améliorations Futures Possibles

### Techniques Avancées
- [ ] Réseaux de neurones (TensorFlow/PyTorch)
- [ ] XGBoost et LightGBM
- [ ] Ensemble learning et stacking
- [ ] AutoML (H2O, Auto-sklearn)
- [ ] Interprétabilité (SHAP, LIME)

### Déploiement
- [ ] API REST (FastAPI, Flask)
- [ ] Dashboards interactifs (Streamlit, Dash)
- [ ] Containerisation (Docker)
- [ ] CI/CD pipelines
- [ ] Monitoring en production

### Données
- [ ] Intégration de données réelles
- [ ] Pipelines ETL
- [ ] Données temporelles (séries chronologiques)
- [ ] Big Data (Spark, Dask)

## 📧 Contact

Pour toute question sur ces projets ou opportunités de collaboration, n'hésitez pas à me contacter.

## 📄 Licence

Ces projets sont développés à des fins éducatives et de portfolio. Les données sont synthétiques et ne doivent pas être utilisées pour des applications réelles sans validation appropriée.

---

**Note Importante**: Les trois projets utilisent des données synthétiques générées pour des raisons pédagogiques. Les performances et patterns observés sont réalistes mais basés sur des simulations. Pour une utilisation en production, des données réelles et une validation clinique/métier seraient nécessaires.

## ⭐ Points Forts du Portfolio

1. **Diversité des domaines**: Santé, Finance, Santé Publique
2. **Approches variées**: Classification, Détection d'anomalies, Analyse exploratoire
3. **Documentation complète**: Code + README + PDF guides
4. **Visualisations professionnelles**: Haute qualité, informatives, esthétiques
5. **Méthodologie rigoureuse**: Best practices ML respectées
6. **Insights actionnables**: Pas juste des chiffres, mais des recommandations
7. **Reproductibilité**: Code exécutable, seeds fixés, dépendances listées
8. **Pédagogie**: Guides accessibles pour non-experts

---

**Développé avec ❤️ et rigueur scientifique**
