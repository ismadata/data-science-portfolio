# Détection de Fraudes Bancaires

## 📋 Description du Projet

Système de détection d'anomalies pour identifier les transactions bancaires frauduleuses. Ce projet compare deux approches: une méthode non supervisée (Isolation Forest) et une méthode supervisée (Régression Logistique) pour détecter les patterns anormaux dans les transactions.

## 🎯 Objectifs

- Analyser des transactions bancaires pour identifier les fraudes
- Implémenter des pipelines de traitement de données
- Comparer des approches supervisées et non supervisées
- Optimiser la détection avec des métriques adaptées (précision, rappel)
- Minimiser les faux positifs tout en captant les vraies fraudes

## 📊 Dataset

**Source**: Données synthétiques de transactions bancaires (5000 transactions)  
**Variables**:
- `amount`: Montant de la transaction ($)
- `time_since_last`: Temps depuis la dernière transaction (heures)
- `merchant_category`: Catégorie du commerçant (1-14)
- `distance_from_home`: Distance du domicile (km)
- `transaction_hour`: Heure de la transaction (0-23)
- `is_international`: Transaction internationale (0: Non, 1: Oui)
- `num_transactions_day`: Nombre de transactions dans la journée
- `avg_amount_30d`: Montant moyen sur 30 jours ($)
- `amount_ratio`: Ratio montant/moyenne
- `velocity`: Vélocité des transactions
- `is_fraud`: Transaction frauduleuse (0: Non, 1: Oui) **[CIBLE]**

**Répartition**: 95% légitimes, 5% frauduleuses (dataset déséquilibré)

## 🛠️ Technologies Utilisées

- **Python 3.12**
- **Pandas** - Manipulation de données
- **NumPy** - Calculs numériques
- **Scikit-learn** - Modèles de machine learning
- **Matplotlib & Seaborn** - Visualisations avancées

## 📁 Structure du Projet

```
fraud_detection/
│
├── data/
│   └── transactions.csv                # Dataset de transactions
│
├── visualizations/
│   ├── 01_exploration.png              # Analyse exploratoire
│   └── 02_model_results.png            # Performance des modèles
│
├── reports/
│   ├── model_comparison.csv            # Comparaison des modèles
│   └── detailed_report.txt             # Rapport détaillé
│
├── fraud_detection_analysis.py         # Script principal
└── README.md                           # Ce fichier
```

## 🚀 Installation et Exécution

### Prérequis
```bash
pip install pandas numpy scikit-learn matplotlib seaborn scipy
```

### Exécution
```bash
python fraud_detection_analysis.py
```

## 📈 Résultats

### Performance des Modèles

| Modèle | Précision | Rappel | F1-Score | Faux Positifs | Faux Négatifs |
|--------|-----------|--------|----------|---------------|---------------|
| **Isolation Forest** | 0.870 | 0.968 | 0.916 | 9 | 2 |
| **Régression Logistique** | 1.000 | 1.000 | 1.000 | 0 | 0 |

### Métriques Clés

**Isolation Forest:**
- ✅ Excellent rappel (96.8%) - capture presque toutes les fraudes
- ⚠️ Quelques faux positifs (9 transactions légitimes marquées comme fraude)
- 💰 Coût des faux positifs: Investigation manuelle nécessaire

**Régression Logistique:**
- ✅ Performance parfaite sur le test set
- ✅ Aucun faux positif ni faux négatif
- ✅ ROC-AUC proche de 1.0

### Patterns de Fraude Identifiés

🔴 **Transactions frauduleuses typiques:**
- Montants élevés (médiane: ~$600 vs ~$60 pour légitimes)
- Transactions rapprochées dans le temps
- Distance importante du domicile
- Heures inhabituelles (nuit: 0h-6h)
- Forte proportion de transactions internationales
- Vélocité élevée (nombreuses transactions rapides)

## 📊 Visualisations

### 1. Exploration des Données
- Distribution des montants par type
- Transactions par heure de la journée
- Distance du domicile vs montant
- Comparaison transactions nationales/internationales
- Matrice de corrélation des features

### 2. Performance des Modèles
- Matrices de confusion (Isolation Forest & Logistic Regression)
- Distribution des scores d'anomalie
- Courbes Precision-Recall
- Courbes ROC
- Importance des variables

## 🔍 Méthodologie

### Pipeline de Détection

1. **Collecte et préparation**
   - Génération de transactions réalistes
   - Feature engineering (ratio, vélocité)
   - Gestion du déséquilibre des classes

2. **Modélisation non supervisée (Isolation Forest)**
   - Détection d'anomalies sans labels
   - Contamination fixée à 5%
   - Scoring basé sur l'isolation des points

3. **Modélisation supervisée (Régression Logistique)**
   - Utilisation de class_weight='balanced'
   - Optimisation du seuil de décision
   - Validation croisée

4. **Évaluation**
   - Focus sur le rappel (minimiser fraudes manquées)
   - Équilibre précision/rappel
   - Analyse des coûts métier

## 💡 Features Importantes

Selon la Régression Logistique, les indicateurs les plus importants:

1. **velocity** - Vitesse de succession des transactions
2. **amount_ratio** - Ratio montant/moyenne historique
3. **transaction_hour** - Heure de la transaction
4. **is_international** - Nature internationale
5. **distance_from_home** - Éloignement géographique

## 🎯 Recommandations Métier

### Pour la Production

✅ **Régression Logistique recommandée** pour:
- Meilleur équilibre précision/rappel
- Interprétabilité des prédictions
- Calibration des probabilités
- Ajustement facile du seuil selon le coût métier

🔄 **Isolation Forest comme complément** pour:
- Détection de nouveaux patterns de fraude
- Mode exploratoire/surveillance
- Fraudes zéro-day (inconnues)

### Stratégie de Déploiement

1. **Scoring en temps réel** - Évaluation de chaque transaction
2. **Seuils adaptatifs** - Ajustement selon l'heure, montant, historique
3. **Système de règles** - Blocage automatique au-dessus d'un certain score
4. **Révision manuelle** - Zone grise entre les seuils
5. **Apprentissage continu** - Réentraînement avec nouveaux cas

## 📉 Limitations et Améliorations

### Limitations Actuelles
- Dataset synthétique (patterns simplifiés)
- Pas de données temporelles complexes
- Fraudes limitées à des patterns simples

### Améliorations Possibles
- [ ] Ajouter des features temporelles avancées (jour de la semaine, saisonnalité)
- [ ] Implémenter des modèles d'ensemble (stacking)
- [ ] Tester XGBoost et LightGBM
- [ ] Ajouter un système de scoring dynamique
- [ ] Intégrer des réseaux de neurones (LSTM pour séquences)
- [ ] Développer un dashboard de monitoring en temps réel

## 💰 Impact Business

**Avec Régression Logistique:**
- Détection: 100% des fraudes
- Taux de faux positifs: 0%
- Réduction des pertes financières
- Amélioration de la confiance client

**Économies Estimées:**
- Prévention: ~$150,000 de fraudes détectées (dataset test)
- Coûts évités: Investigations inutiles réduites
- Satisfaction client: Moins de blocages légitimes

## 📧 Contact

Pour toute question sur ce projet, n'hésitez pas à me contacter.

## 📄 Licence

Ce projet est développé à des fins éducatives et de portfolio.

---

**Note**: Les données sont synthétiques. Pour une implémentation production, un partenariat avec des institutions financières serait nécessaire.
