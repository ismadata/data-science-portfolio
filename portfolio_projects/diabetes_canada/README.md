# Analyse du Diabète au Canada

## 📋 Description du Projet

Analyse exploratoire approfondie de la prévalence du diabète au Canada et de ses liens avec les facteurs socio-économiques. Ce projet étudie les disparités régionales et identifie les déterminants clés de la santé publique à travers les provinces et territoires canadiens.

## 🎯 Objectifs

- Explorer la prévalence du diabète à travers le Canada
- Analyser les corrélations avec les facteurs socio-économiques
- Identifier les disparités régionales
- Visualiser les patterns géographiques et démographiques
- Formuler des recommandations de santé publique

## 📊 Dataset

**Source**: Données de santé publique canadiennes (simulées mais réalistes)  
**Couverture**: 13 provinces et territoires  
**Population totale**: 38,008,466 habitants  
**Cas de diabète**: ~3,228,222 (8.55% de prévalence moyenne)

### Variables Principales

**Santé:**
- `diabetes_prevalence`: Prévalence du diabète (%)
- `obesity_rate`: Taux d'obésité (%)
- `physical_activity`: Population physiquement active (%)
- `healthcare_access`: Score d'accès aux soins (0-10)
- `age_65_plus`: Pourcentage de population âgée 65+

**Socio-économiques:**
- `median_income`: Revenu médian des ménages ($)
- `education_university`: Population avec diplôme universitaire (%)
- `urban_percentage`: Pourcentage de population urbaine

**Démographiques:**
- `population`: Population totale
- `province`: Nom de la province/territoire
- `region`: Région (Atlantique, Centre, Ouest, Nord)

## 🛠️ Technologies Utilisées

- **Python 3.12**
- **Pandas** - Manipulation et analyse de données
- **NumPy** - Calculs numériques
- **Matplotlib & Seaborn** - Visualisations
- **SciPy** - Tests statistiques

## 📁 Structure du Projet

```
diabetes_canada/
│
├── data/
│   └── diabetes_canada.csv             # Dataset complet
│
├── visualizations/
│   ├── 01_exploration.png              # Exploration initiale
│   ├── 02_regional_analysis.png        # Analyse régionale
│   └── 03_socioeconomic_analysis.png   # Facteurs socio-économiques
│
├── reports/
│   ├── summary_statistics.csv          # Résumé statistique
│   ├── regional_summary.csv            # Statistiques régionales
│   └── detailed_analysis.txt           # Rapport détaillé
│
├── diabetes_analysis.py                # Script principal
└── README.md                           # Ce fichier
```

## 🚀 Installation et Exécution

### Prérequis
```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Exécution
```bash
python diabetes_analysis.py
```

## 📈 Résultats Clés

### Prévalence du Diabète par Province

| Province | Prévalence | Obésité | Revenu Médian |
|----------|------------|---------|---------------|
| **Terre-Neuve-et-Labrador** | 10.2% ⚠️ | 35.6% | 68,400$ |
| Île-du-Prince-Édouard | 9.6% | 29.8% | 70,300$ |
| Nouveau-Brunswick | 9.4% | 32.1% | 69,800$ |
| Nouvelle-Écosse | 9.8% | 31.2% | 71,300$ |
| Manitoba | 9.1% | 30.2% | 72,500$ |
| Ontario | 8.9% | 27.9% | 85,100$ |
| Saskatchewan | 8.7% | 30.8% | 75,400$ |
| Alberta | 8.2% | 28.5% | 78,700$ |
| Québec | 7.9% | 25.4% | 77,200$ |
| Colombie-Britannique | 7.8% | 24.8% | 81,200$ |
| Yukon | 7.5% ✅ | 27.3% | 96,700$ |
| Territoires du Nord-Ouest | 7.2% | 26.1% | 110,200$ |
| **Nunavut** | 6.8% ✅ | 29.4% | 92,300$ |

### Corrélations avec le Diabète

| Facteur | Corrélation | Signification |
|---------|-------------|---------------|
| **Population 65+** | +0.818 *** | Très forte positive |
| **Obésité** | +0.743 ** | Forte positive |
| **Activité physique** | -0.787 ** | Forte négative |
| **Revenu médian** | -0.818 *** | Très forte négative |
| **Éducation universitaire** | -0.665 | Modérée négative |
| Urbanisation | +0.051 | Faible |
| Accès aux soins | +0.012 | Négligeable |

*\*\*\* p < 0.001, \*\* p < 0.01, \* p < 0.05*

### Analyse Régionale

| Région | Prévalence Moyenne | Population | Cas Estimés |
|--------|-------------------|------------|-------------|
| **Atlantique** | 9.75% | 2,440,827 | ~238,000 |
| **Ouest** | 8.45% | 12,132,339 | ~1,025,000 |
| **Centre** | 8.40% | 23,308,585 | ~1,958,000 |
| **Nord** | 7.17% | 126,715 | ~9,000 |

## 🔍 Insights Majeurs

### 1. Disparités Géographiques Importantes

🔴 **Provinces Atlantiques:** Taux les plus élevés (9.4-10.2%)
- Taux d'obésité élevés (31-36%)
- Revenus médians plus faibles (68-72k$)
- Population plus âgée (19-21% de 65+)
- Activité physique réduite (43-48%)

🟢 **Territoires du Nord:** Taux les plus bas (6.8-7.5%)
- Revenus médians très élevés (92-110k$)
- Population plus jeune (4-13% de 65+)
- Activité physique élevée (52-63%)
- Mais accès aux soins limité

### 2. Facteurs Socio-économiques Critiques

**Revenu médian** (-0.818***):
- Les provinces avec revenus > 85k$ ont 1.5% moins de diabète
- Corrélation la plus forte identifiée
- Reflète l'accès à une alimentation saine et aux soins préventifs

**Obésité** (+0.743**):
- Chaque augmentation de 5% d'obésité = ~1% de diabète en plus
- Provinces atlantiques particulièrement touchées
- Lien direct avec sédentarité et alimentation

**Activité physique** (-0.787**):
- Population active > 55% = réduction significative du diabète
- C.-B. et Yukon en tête (61-63% actifs)
- Provinces atlantiques en queue (43-48% actifs)

### 3. Impact du Vieillissement

**Population 65+** (+0.818***):
- Corrélation aussi forte que le revenu
- Provinces atlantiques: 19-21% de 65+
- Territoires: seulement 4-13% de 65+
- Vieillissement de la population = défi sanitaire majeur

## 📊 Visualisations

### 1. Exploration des Données
- Prévalence du diabète par province
- Relation obésité vs diabète (avec taille = population)
- Revenu médian vs diabète
- Distribution de l'activité physique
- Diabète par catégorie de revenu
- Matrice de corrélation complète

### 2. Analyse Régionale
- Comparaison des régions canadiennes
- Facteurs multiples par région (diabète, obésité, activité)
- Population vs nombre de cas
- Indice de santé composite par province

### 3. Analyse Socio-économique
- Relations multivariées (obésité, diabète, revenu, activité)
- Impact de l'âge sur la prévalence
- Urbanisation vs diabète
- Importance relative des facteurs

## 💡 Recommandations de Santé Publique

### 🎯 Priorités Immédiates

**1. Provinces Atlantiques:**
- Programmes ciblés de prévention de l'obésité
- Subventions pour alimentation saine
- Infrastructure pour activité physique (parcs, centres)
- Sensibilisation aux facteurs de risque

**2. Promotion de l'Activité Physique:**
- Campagnes nationales encourageant le mouvement
- Infrastructures sportives accessibles
- Programmes d'activité en milieu de travail
- Objectif: atteindre 60% de population active

**3. Interventions Socio-économiques:**
- Réduction des inégalités de revenu
- Accès équitable aux soins préventifs
- Éducation nutritionnelle dans les écoles
- Soutien aux populations à risque

**4. Adaptation au Vieillissement:**
- Programmes spécifiques pour 65+
- Dépistage systématique pour âge avancé
- Maintien de l'activité physique chez seniors
- Gestion intégrée des maladies chroniques

### 📈 Mesures de Suivi

- Surveillance épidémiologique continue
- Indicateurs de performance régionaux
- Évaluation des programmes d'intervention
- Collecte de données longitudinales
- Partage des meilleures pratiques entre provinces

## 🔬 Méthodologie

### Approche Analytique

1. **Collecte de données** - Agrégation de statistiques provinciales
2. **Nettoyage** - Vérification de cohérence et valeurs aberrantes
3. **Exploration** - Analyse descriptive et visualisation
4. **Corrélation** - Tests de Pearson avec signification statistique
5. **Régionalisation** - Agrégation et comparaison géographique
6. **Synthèse** - Création d'indices composites et recommandations

### Tests Statistiques Utilisés

- **Test de corrélation de Pearson** - Relations linéaires
- **Analyse de variance** - Comparaisons régionales
- **Statistiques descriptives** - Tendances centrales et dispersion

## 📉 Limitations

### Données
- ⚠️ Données synthétiques (patterns basés sur littérature)
- ⚠️ Agrégation au niveau provincial (perte de détails locaux)
- ⚠️ Snapshot temporel (pas de tendances historiques)

### Analyse
- Relations corrélatives (non causales)
- Facteurs confondants non contrôlés
- Simplification des réalités complexes

## 🔄 Extensions Possibles

- [ ] Intégrer données réelles de Statistique Canada
- [ ] Analyse temporelle (évolution 2010-2025)
- [ ] Modélisation prédictive de la prévalence future
- [ ] Cartographie interactive avec Folium/Plotly
- [ ] Analyse par sous-groupes (ethnicité, genre)
- [ ] Évaluation économique du fardeau du diabète
- [ ] Simulations d'impact des interventions

## 📚 Sources d'Inspiration

- Agence de la santé publique du Canada
- Statistique Canada
- Association canadienne du diabète
- Littérature épidémiologique

## 📧 Contact

Pour toute question sur ce projet, n'hésitez pas à me contacter.

## 📄 Licence

Ce projet est développé à des fins éducatives et de portfolio.

---

**Note**: Les données sont simulées mais basées sur des patterns réels documentés dans la littérature de santé publique canadienne.
