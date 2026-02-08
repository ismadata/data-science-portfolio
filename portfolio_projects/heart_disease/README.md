# Prédiction des Maladies Cardiaques

## 📋 Description du Projet

Ce projet développe et compare des modèles de machine learning pour prédire les risques de maladies cardiovasculaires. Utilisant des données médicales synthétiques mais réalistes, nous entraînons et évaluons des modèles de régression logistique et de forêts aléatoires.

## 🎯 Objectifs

- Nettoyer et préparer des données médicales pour l'analyse
- Développer des modèles prédictifs performants
- Comparer différentes approches de modélisation
- Visualiser clairement les résultats et les performances
- Identifier les facteurs de risque cardiovasculaire les plus importants

## 📊 Dataset

**Source**: Données synthétiques générées (1000 patients)  
**Variables**:
- `age`: Âge du patient (29-77 ans)
- `sex`: Sexe (0: Femme, 1: Homme)
- `chest_pain`: Type de douleur thoracique (0-3)
- `resting_bp`: Pression artérielle au repos (mmHg)
- `cholesterol`: Cholestérol sérique (mg/dL)
- `fasting_bs`: Glycémie à jeun > 120 mg/dL (0: Non, 1: Oui)
- `resting_ecg`: Résultats ECG au repos (0-2)
- `max_hr`: Fréquence cardiaque maximale atteinte
- `exercise_angina`: Angine induite par l'exercice (0: Non, 1: Oui)
- `oldpeak`: Dépression du segment ST
- `st_slope`: Pente du segment ST (0-2)
- `heart_disease`: Présence de maladie cardiaque (0: Non, 1: Oui) **[CIBLE]**

**Répartition**: 59% sains, 41% avec maladie cardiaque

## 🛠️ Technologies Utilisées

- **Python 3.12**
- **Pandas** - Manipulation de données
- **NumPy** - Calculs numériques
- **Scikit-learn** - Modèles de machine learning
- **Matplotlib & Seaborn** - Visualisations

## 📁 Structure du Projet

```
heart_disease/
│
├── data/
│   └── heart_disease_data.csv          # Dataset complet
│
├── visualizations/
│   ├── 01_exploration.png              # Analyse exploratoire
│   └── 02_model_results.png            # Résultats des modèles
│
├── reports/
│   └── model_comparison.csv            # Comparaison des performances
│
├── heart_disease_analysis.py           # Script principal
└── README.md                           # Ce fichier
```

## 🚀 Installation et Exécution

### Prérequis
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

### Exécution
```bash
python heart_disease_analysis.py
```

## 📈 Résultats

### Performance des Modèles

| Modèle | ROC-AUC | Précision | Rappel |
|--------|---------|-----------|--------|
| **Régression Logistique** | 0.794 | 0.690 | 0.598 |
| **Random Forest** | 0.814 | 0.758 | 0.573 |

### Facteurs de Risque Identifiés

Les variables les plus importantes pour la prédiction (Random Forest):
1. **oldpeak** - Dépression du segment ST
2. **max_hr** - Fréquence cardiaque maximale
3. **age** - Âge du patient
4. **chest_pain** - Type de douleur thoracique
5. **cholesterol** - Niveau de cholestérol

### Insights Clés

✅ Random Forest offre la meilleure performance globale (AUC = 0.814)  
✅ Les deux modèles identifient correctement ~70-75% des cas  
✅ La dépression du segment ST est le prédicteur le plus fort  
✅ L'âge et la fréquence cardiaque maximale sont des indicateurs critiques  

## 📊 Visualisations

### 1. Exploration des Données
- Distribution de l'âge par diagnostic
- Relation cholestérol vs âge
- Distribution des types de douleur thoracique
- Matrice de corrélation des variables

### 2. Performance des Modèles
- Matrices de confusion pour chaque modèle
- Courbes ROC comparatives
- Importance des variables (Random Forest)

## 🔍 Méthodologie

1. **Génération des données** - Création d'un dataset réaliste avec corrélations médicales
2. **Exploration** - Analyse statistique et visualisation des patterns
3. **Préparation** - Split train/test (80/20) et standardisation
4. **Modélisation** - Entraînement avec GridSearchCV pour l'optimisation
5. **Évaluation** - Métriques multiples (ROC-AUC, précision, rappel, F1)
6. **Interprétation** - Analyse de l'importance des variables

## 💡 Améliorations Possibles

- [ ] Tester d'autres algorithmes (XGBoost, SVM, Neural Networks)
- [ ] Implémenter un système de seuil optimisé pour minimiser les faux négatifs
- [ ] Ajouter des techniques d'ensemble learning
- [ ] Créer une interface web pour les prédictions en temps réel
- [ ] Intégrer des données longitudinales pour le suivi des patients

## 📧 Contact

Pour toute question sur ce projet, n'hésitez pas à me contacter.

## 📄 Licence

Ce projet est développé à des fins éducatives et de portfolio.

---

**Note**: Les données utilisées sont synthétiques et ne doivent pas être utilisées pour des diagnostics médicaux réels.
