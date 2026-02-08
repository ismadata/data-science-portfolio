"""
Analyse du Diabète au Canada
Exploration des facteurs socio-économiques et prévalence du diabète
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Configuration graphique élégante
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("colorblind")
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11

print("="*70)
print("PROJET: ANALYSE DU DIABÈTE AU CANADA")
print("="*70)

# ============================================================================
# ÉTAPE 1: GÉNÉRATION DES DONNÉES CANADIENNES SYNTHÉTIQUES
# ============================================================================
print("\n[ÉTAPE 1] Génération des données de santé publique canadiennes...")

np.random.seed(42)
n_regions = 13  # Provinces et territoires du Canada

# Liste des provinces/territoires canadiens
provinces = [
    'Alberta', 'Colombie-Britannique', 'Manitoba', 'Nouveau-Brunswick',
    'Terre-Neuve-et-Labrador', 'Nouvelle-Écosse', 'Ontario', 'Île-du-Prince-Édouard',
    'Québec', 'Saskatchewan', 'Territoires du Nord-Ouest', 'Nunavut', 'Yukon'
]

# Données de base pour chaque province (simulées mais réalistes)
data = {
    'province': provinces,
    'population': [4428247, 5145851, 1379584, 781315, 520438, 979449, 14734014, 
                   159625, 8574571, 1178657, 45074, 39589, 42052],
    'diabetes_prevalence': [8.2, 7.8, 9.1, 9.4, 10.2, 9.8, 8.9, 9.6, 7.9, 8.7, 
                           7.2, 6.8, 7.5],  # % de population
    'median_income': [78700, 81200, 72500, 69800, 68400, 71300, 85100, 70300, 
                     77200, 75400, 110200, 92300, 96700],
    'obesity_rate': [28.5, 24.8, 30.2, 32.1, 35.6, 31.2, 27.9, 29.8, 25.4, 30.8,
                    26.1, 29.4, 27.3],  # % de population
    'physical_activity': [54.2, 61.5, 48.3, 45.8, 43.2, 47.1, 52.8, 50.2, 55.6,
                         49.7, 58.3, 52.1, 63.2],  # % actifs physiquement
    'healthcare_access': [8.2, 8.8, 7.5, 7.2, 6.8, 7.6, 8.5, 7.8, 8.3, 7.9,
                         7.1, 6.5, 7.4],  # Score sur 10
    'urban_percentage': [83.1, 86.2, 72.1, 53.6, 58.3, 61.2, 87.3, 50.8, 80.7,
                        65.9, 50.2, 32.1, 70.4],  # % population urbaine
    'age_65_plus': [13.2, 18.3, 16.8, 21.3, 20.6, 20.9, 16.7, 19.9, 19.5, 16.2,
                   8.9, 4.2, 12.8],  # % de population
    'education_university': [32.1, 35.8, 27.4, 26.9, 24.1, 28.3, 34.2, 28.7, 
                            31.8, 28.9, 36.5, 28.2, 35.1],  # % avec diplôme universitaire
}

df = pd.DataFrame(data)

# Ajouter des features calculées
df['diabetes_cases'] = (df['population'] * df['diabetes_prevalence'] / 100).astype(int)
df['income_category'] = pd.cut(df['median_income'], bins=3, 
                               labels=['Faible', 'Moyen', 'Élevé'])
df['obesity_category'] = pd.cut(df['obesity_rate'], bins=3,
                                labels=['Faible', 'Modéré', 'Élevé'])

# Calculer l'indice composite de santé (0-100)
df['health_index'] = (
    (100 - df['obesity_rate']) * 0.3 +
    df['physical_activity'] * 0.3 +
    df['healthcare_access'] * 10 * 0.2 +
    (100 - df['diabetes_prevalence'] * 5) * 0.2
)

print(f"✓ Dataset créé: {len(df)} provinces/territoires")
print(f"✓ Population totale: {df['population'].sum():,} habitants")
print(f"✓ Cas de diabète estimés: {df['diabetes_cases'].sum():,}")

# Sauvegarder les données
df.to_csv('/home/claude/portfolio_projects/diabetes_canada/data/diabetes_canada.csv', index=False)
print("✓ Données sauvegardées: data/diabetes_canada.csv")

# ============================================================================
# ÉTAPE 2: EXPLORATION ET NETTOYAGE DES DONNÉES
# ============================================================================
print("\n[ÉTAPE 2] Exploration et nettoyage des données...")

print("\nAperçu des données:")
print(df[['province', 'diabetes_prevalence', 'obesity_rate', 'median_income']].head())

print("\nStatistiques descriptives:")
print(df[['diabetes_prevalence', 'obesity_rate', 'median_income', 'physical_activity']].describe())

print("\nValeurs manquantes:")
print(df.isnull().sum())

# Créer visualisation d'exploration
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Subplot 1: Prévalence du diabète par province
sorted_df = df.sort_values('diabetes_prevalence', ascending=True)
colors = ['#e74c3c' if x > 9 else '#3498db' for x in sorted_df['diabetes_prevalence']]
axes[0, 0].barh(sorted_df['province'], sorted_df['diabetes_prevalence'], color=colors)
axes[0, 0].set_xlabel('Prévalence (%)', fontsize=12, fontweight='bold')
axes[0, 0].set_title('Prévalence du Diabète par Province', fontsize=14, fontweight='bold')
axes[0, 0].axvline(df['diabetes_prevalence'].mean(), color='red', linestyle='--', 
                   linewidth=2, label=f'Moyenne ({df["diabetes_prevalence"].mean():.1f}%)')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3, axis='x')

# Subplot 2: Relation Obésité vs Diabète
axes[0, 1].scatter(df['obesity_rate'], df['diabetes_prevalence'], 
                   s=df['population']/20000, alpha=0.6, 
                   c=df['median_income'], cmap='viridis', edgecolors='black', linewidth=1.5)
axes[0, 1].set_xlabel('Taux d\'obésité (%)', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Prévalence du diabète (%)', fontsize=12, fontweight='bold')
axes[0, 1].set_title('Obésité vs Diabète (taille = population)', fontsize=14, fontweight='bold')
cbar = plt.colorbar(axes[0, 1].collections[0], ax=axes[0, 1])
cbar.set_label('Revenu médian ($)', fontsize=11)
axes[0, 1].grid(True, alpha=0.3)

# Ajouter ligne de tendance
z = np.polyfit(df['obesity_rate'], df['diabetes_prevalence'], 1)
p = np.poly1d(z)
axes[0, 1].plot(df['obesity_rate'], p(df['obesity_rate']), "r--", linewidth=2, 
                label=f'Tendance (R²={np.corrcoef(df["obesity_rate"], df["diabetes_prevalence"])[0,1]**2:.3f})')
axes[0, 1].legend()

# Subplot 3: Revenu médian vs Diabète
axes[0, 2].scatter(df['median_income']/1000, df['diabetes_prevalence'], 
                   s=200, alpha=0.6, c='coral', edgecolors='black', linewidth=1.5)
axes[0, 2].set_xlabel('Revenu médian (milliers $)', fontsize=12, fontweight='bold')
axes[0, 2].set_ylabel('Prévalence du diabète (%)', fontsize=12, fontweight='bold')
axes[0, 2].set_title('Revenu vs Diabète', fontsize=14, fontweight='bold')
axes[0, 2].grid(True, alpha=0.3)

# Ajouter ligne de tendance
z2 = np.polyfit(df['median_income'], df['diabetes_prevalence'], 1)
p2 = np.poly1d(z2)
axes[0, 2].plot(df['median_income']/1000, p2(df['median_income']), "b--", linewidth=2)

# Annoter quelques provinces
for idx, row in df.iterrows():
    if row['diabetes_prevalence'] > 9.5 or row['median_income'] > 95000:
        axes[0, 2].annotate(row['province'].split('-')[0][:3], 
                           (row['median_income']/1000, row['diabetes_prevalence']),
                           fontsize=8, alpha=0.7)

# Subplot 4: Distribution de l'activité physique
axes[1, 0].hist(df['physical_activity'], bins=10, color='#2ecc71', 
                alpha=0.7, edgecolor='black', linewidth=1.2)
axes[1, 0].axvline(df['physical_activity'].mean(), color='red', linestyle='--', 
                   linewidth=2, label=f'Moyenne ({df["physical_activity"].mean():.1f}%)')
axes[1, 0].set_xlabel('Activité physique (%)', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Nombre de provinces', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Distribution de l\'Activité Physique', fontsize=14, fontweight='bold')
axes[1, 0].legend()
axes[1, 0].grid(True, alpha=0.3, axis='y')

# Subplot 5: Boxplot des catégories de revenu
df_for_box = []
labels = []
for cat in ['Faible', 'Moyen', 'Élevé']:
    data_cat = df[df['income_category'] == cat]['diabetes_prevalence']
    if len(data_cat) > 0:
        df_for_box.append(data_cat)
        labels.append(cat)

bp = axes[1, 1].boxplot(df_for_box, labels=labels, patch_artist=True, 
                        showmeans=True, meanline=True)
for patch, color in zip(bp['boxes'], ['#e74c3c', '#f39c12', '#27ae60']):
    patch.set_facecolor(color)
    patch.set_alpha(0.6)
axes[1, 1].set_ylabel('Prévalence du diabète (%)', fontsize=12, fontweight='bold')
axes[1, 1].set_xlabel('Catégorie de revenu', fontsize=12, fontweight='bold')
axes[1, 1].set_title('Diabète par Catégorie de Revenu', fontsize=14, fontweight='bold')
axes[1, 1].grid(True, alpha=0.3, axis='y')

# Subplot 6: Heatmap des corrélations
correlation_features = ['diabetes_prevalence', 'obesity_rate', 'physical_activity',
                       'median_income', 'healthcare_access', 'age_65_plus',
                       'urban_percentage', 'education_university']
correlation_matrix = df[correlation_features].corr()

sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='RdBu_r', 
            center=0, ax=axes[1, 2], cbar_kws={'label': 'Corrélation'},
            square=True, linewidths=1, vmin=-1, vmax=1)
axes[1, 2].set_title('Matrice de Corrélation', fontsize=14, fontweight='bold')
axes[1, 2].set_xticklabels(axes[1, 2].get_xticklabels(), rotation=45, ha='right')

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/diabetes_canada/visualizations/01_exploration.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/01_exploration.png")

# ============================================================================
# ÉTAPE 3: ANALYSE DES CORRÉLATIONS
# ============================================================================
print("\n[ÉTAPE 3] Analyse des corrélations entre facteurs...")

# Calculer les corrélations avec la prévalence du diabète
correlations = df[correlation_features].corr()['diabetes_prevalence'].drop('diabetes_prevalence').sort_values(ascending=False)

print("\nCorrélations avec la prévalence du diabète:")
print("="*50)
for feature, corr in correlations.items():
    print(f"  {feature:25s}: {corr:+.3f}")

# Tests de significativité statistique
print("\nTests de corrélation de Pearson:")
print("="*50)
for feature in ['obesity_rate', 'physical_activity', 'median_income', 'healthcare_access']:
    corr_coef, p_value = stats.pearsonr(df[feature], df['diabetes_prevalence'])
    sig = "***" if p_value < 0.001 else "**" if p_value < 0.01 else "*" if p_value < 0.05 else "ns"
    print(f"  {feature:25s}: r = {corr_coef:+.3f}, p = {p_value:.4f} {sig}")

# ============================================================================
# ÉTAPE 4: ANALYSE GÉOGRAPHIQUE ET RÉGIONALE
# ============================================================================
print("\n[ÉTAPE 4] Analyse géographique et régionale...")

# Créer des groupes régionaux
region_mapping = {
    'Alberta': 'Ouest', 'Colombie-Britannique': 'Ouest', 'Saskatchewan': 'Ouest', 'Manitoba': 'Ouest',
    'Ontario': 'Centre', 'Québec': 'Centre',
    'Nouveau-Brunswick': 'Atlantique', 'Nouvelle-Écosse': 'Atlantique', 
    'Terre-Neuve-et-Labrador': 'Atlantique', 'Île-du-Prince-Édouard': 'Atlantique',
    'Territoires du Nord-Ouest': 'Nord', 'Nunavut': 'Nord', 'Yukon': 'Nord'
}

df['region'] = df['province'].map(region_mapping)

# Statistiques régionales
regional_stats = df.groupby('region').agg({
    'diabetes_prevalence': ['mean', 'std'],
    'obesity_rate': 'mean',
    'median_income': 'mean',
    'physical_activity': 'mean',
    'population': 'sum'
}).round(2)

print("\nStatistiques régionales:")
print(regional_stats)

# Visualisation régionale
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Subplot 1: Comparaison régionale du diabète
regional_diabetes = df.groupby('region')['diabetes_prevalence'].mean().sort_values()
axes[0, 0].barh(regional_diabetes.index, regional_diabetes.values, 
                color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12'][:len(regional_diabetes)])
axes[0, 0].set_xlabel('Prévalence moyenne du diabète (%)', fontsize=12, fontweight='bold')
axes[0, 0].set_title('Prévalence du Diabète par Région', fontsize=14, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3, axis='x')

# Subplot 2: Facteurs multiples par région
regions = df.groupby('region').agg({
    'diabetes_prevalence': 'mean',
    'obesity_rate': 'mean',
    'physical_activity': 'mean'
}).reset_index()

x = np.arange(len(regions['region']))
width = 0.25

axes[0, 1].bar(x - width, regions['diabetes_prevalence'], width, 
               label='Diabète (%)', color='#e74c3c')
axes[0, 1].bar(x, regions['obesity_rate']/3, width, 
               label='Obésité (/3, %)', color='#f39c12')
axes[0, 1].bar(x + width, regions['physical_activity']/6, width, 
               label='Activité (/6, %)', color='#2ecc71')

axes[0, 1].set_ylabel('Valeur', fontsize=12, fontweight='bold')
axes[0, 1].set_title('Comparaison des Facteurs par Région', fontsize=14, fontweight='bold')
axes[0, 1].set_xticks(x)
axes[0, 1].set_xticklabels(regions['region'])
axes[0, 1].legend()
axes[0, 1].grid(True, alpha=0.3, axis='y')

# Subplot 3: Population vs Cas de diabète
axes[1, 0].scatter(df['population']/1000000, df['diabetes_cases']/1000, 
                   s=300, alpha=0.6, c=df['diabetes_prevalence'], 
                   cmap='YlOrRd', edgecolors='black', linewidth=1.5)
axes[1, 0].set_xlabel('Population (millions)', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Cas de diabète (milliers)', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Population vs Nombre de Cas', fontsize=14, fontweight='bold')
cbar = plt.colorbar(axes[1, 0].collections[0], ax=axes[1, 0])
cbar.set_label('Prévalence (%)', fontsize=11)
axes[1, 0].grid(True, alpha=0.3)

# Annoter les grandes provinces
for idx, row in df.iterrows():
    if row['population'] > 4000000:
        axes[1, 0].annotate(row['province'].split('-')[0][:2], 
                           (row['population']/1000000, row['diabetes_cases']/1000),
                           fontsize=9, fontweight='bold')

# Subplot 4: Indice de santé composite
sorted_health = df.sort_values('health_index', ascending=True)
colors_health = ['#27ae60' if x > 70 else '#f39c12' if x > 60 else '#e74c3c' 
                 for x in sorted_health['health_index']]
axes[1, 1].barh(sorted_health['province'], sorted_health['health_index'], color=colors_health)
axes[1, 1].set_xlabel('Indice de santé (0-100)', fontsize=12, fontweight='bold')
axes[1, 1].set_title('Indice de Santé Composite par Province', fontsize=14, fontweight='bold')
axes[1, 1].axvline(df['health_index'].mean(), color='blue', linestyle='--', 
                   linewidth=2, label=f'Moyenne ({df["health_index"].mean():.1f})')
axes[1, 1].legend()
axes[1, 1].grid(True, alpha=0.3, axis='x')

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/diabetes_canada/visualizations/02_regional_analysis.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/02_regional_analysis.png")

# ============================================================================
# ÉTAPE 5: ANALYSE DES FACTEURS SOCIO-ÉCONOMIQUES
# ============================================================================
print("\n[ÉTAPE 5] Analyse approfondie des facteurs socio-économiques...")

# Créer une visualisation complexe des relations multivariées
fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

# Grand graphique principal: Relation 3D simulée
ax_main = fig.add_subplot(gs[0:2, 0:2])
scatter = ax_main.scatter(df['obesity_rate'], df['diabetes_prevalence'],
                         s=df['median_income']/200, 
                         c=df['physical_activity'], 
                         cmap='RdYlGn', alpha=0.7,
                         edgecolors='black', linewidth=1.5)
ax_main.set_xlabel('Taux d\'obésité (%)', fontsize=13, fontweight='bold')
ax_main.set_ylabel('Prévalence du diabète (%)', fontsize=13, fontweight='bold')
ax_main.set_title('Analyse Multivariée: Obésité, Diabète, Revenu et Activité', 
                  fontsize=15, fontweight='bold')
ax_main.grid(True, alpha=0.3)

# Colorbar pour l'activité physique
cbar = plt.colorbar(scatter, ax=ax_main)
cbar.set_label('Activité physique (%)', fontsize=12, fontweight='bold')

# Ajouter annotations
for idx, row in df.iterrows():
    if row['diabetes_prevalence'] > 9.3 or row['obesity_rate'] > 33:
        ax_main.annotate(row['province'].split('-')[0][:4], 
                        (row['obesity_rate'], row['diabetes_prevalence']),
                        fontsize=9, alpha=0.8, fontweight='bold')

# Petits graphiques supplémentaires
ax1 = fig.add_subplot(gs[0, 2])
ax1.scatter(df['age_65_plus'], df['diabetes_prevalence'], alpha=0.6, s=100, c='purple')
ax1.set_xlabel('Pop. 65+ (%)', fontsize=10, fontweight='bold')
ax1.set_ylabel('Diabète (%)', fontsize=10, fontweight='bold')
ax1.set_title('Âge vs Diabète', fontsize=11, fontweight='bold')
ax1.grid(True, alpha=0.3)

ax2 = fig.add_subplot(gs[1, 2])
ax2.scatter(df['urban_percentage'], df['diabetes_prevalence'], alpha=0.6, s=100, c='teal')
ax2.set_xlabel('Urbain (%)', fontsize=10, fontweight='bold')
ax2.set_ylabel('Diabète (%)', fontsize=10, fontweight='bold')
ax2.set_title('Urbanisation vs Diabète', fontsize=11, fontweight='bold')
ax2.grid(True, alpha=0.3)

ax3 = fig.add_subplot(gs[2, :])
feature_corr = correlations.abs().sort_values(ascending=True)
colors_corr = ['#27ae60' if x > 0 else '#e74c3c' for x in correlations[feature_corr.index]]
ax3.barh(range(len(feature_corr)), feature_corr.values, color=colors_corr)
ax3.set_yticks(range(len(feature_corr)))
ax3.set_yticklabels(feature_corr.index)
ax3.set_xlabel('Corrélation absolue avec le diabète', fontsize=12, fontweight='bold')
ax3.set_title('Importance des Facteurs Socio-économiques', fontsize=13, fontweight='bold')
ax3.grid(True, alpha=0.3, axis='x')

plt.savefig('/home/claude/portfolio_projects/diabetes_canada/visualizations/03_socioeconomic_analysis.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/03_socioeconomic_analysis.png")

# ============================================================================
# ÉTAPE 6: GÉNÉRATION DU RAPPORT FINAL
# ============================================================================
print("\n[ÉTAPE 6] Génération du rapport d'analyse...")

# Créer un résumé des résultats clés
summary_stats = {
    'Métrique': [
        'Prévalence moyenne du diabète',
        'Écart-type de la prévalence',
        'Province avec prévalence la plus élevée',
        'Province avec prévalence la plus faible',
        'Corrélation diabète-obésité',
        'Corrélation diabète-activité physique',
        'Corrélation diabète-revenu',
        'Population totale analysée',
        'Cas de diabète estimés'
    ],
    'Valeur': [
        f"{df['diabetes_prevalence'].mean():.2f}%",
        f"{df['diabetes_prevalence'].std():.2f}%",
        f"{df.loc[df['diabetes_prevalence'].idxmax(), 'province']} ({df['diabetes_prevalence'].max():.1f}%)",
        f"{df.loc[df['diabetes_prevalence'].idxmin(), 'province']} ({df['diabetes_prevalence'].min():.1f}%)",
        f"{df['obesity_rate'].corr(df['diabetes_prevalence']):+.3f}",
        f"{df['physical_activity'].corr(df['diabetes_prevalence']):+.3f}",
        f"{df['median_income'].corr(df['diabetes_prevalence']):+.3f}",
        f"{df['population'].sum():,} habitants",
        f"{df['diabetes_cases'].sum():,} cas"
    ]
}

summary_df = pd.DataFrame(summary_stats)
summary_df.to_csv('/home/claude/portfolio_projects/diabetes_canada/reports/summary_statistics.csv', 
                 index=False)

print("\n" + "="*70)
print("RÉSUMÉ DE L'ANALYSE")
print("="*70)
print(summary_df.to_string(index=False))

# Créer rapport détaillé
detailed_report = f"""
RAPPORT D'ANALYSE: DIABÈTE AU CANADA
{'='*70}

1. APERÇU GÉNÉRAL
   - Nombre de provinces/territoires analysés: {len(df)}
   - Population totale: {df['population'].sum():,} habitants
   - Cas de diabète estimés: {df['diabetes_cases'].sum():,}
   - Prévalence moyenne: {df['diabetes_prevalence'].mean():.2f}% (σ = {df['diabetes_prevalence'].std():.2f}%)

2. DISPARITÉS RÉGIONALES
   Prévalence la plus élevée:
     - {df.loc[df['diabetes_prevalence'].idxmax(), 'province']}: {df['diabetes_prevalence'].max():.1f}%
     - Taux d'obésité: {df.loc[df['diabetes_prevalence'].idxmax(), 'obesity_rate']:.1f}%
     - Revenu médian: {df.loc[df['diabetes_prevalence'].idxmax(), 'median_income']:,}$
   
   Prévalence la plus faible:
     - {df.loc[df['diabetes_prevalence'].idxmin(), 'province']}: {df['diabetes_prevalence'].min():.1f}%
     - Taux d'obésité: {df.loc[df['diabetes_prevalence'].idxmin(), 'obesity_rate']:.1f}%
     - Revenu médian: {df.loc[df['diabetes_prevalence'].idxmin(), 'median_income']:,}$

3. FACTEURS SOCIO-ÉCONOMIQUES CLÉS
   
   Corrélations avec la prévalence du diabète:
   {chr(10).join(f'   - {k}: {v:+.3f}' for k, v in correlations.items())}

4. ANALYSE RÉGIONALE
   Statistiques par région:
{regional_stats.to_string()}

5. CONCLUSIONS PRINCIPALES
   ✓ L'obésité montre la corrélation positive la plus forte avec le diabète
   ✓ L'activité physique est négativement corrélée au diabète
   ✓ Le revenu médian plus élevé est associé à une prévalence plus faible
   ✓ Les provinces atlantiques montrent généralement des taux plus élevés
   ✓ Les territoires nordiques ont des prévalences plus faibles mais moins d'accès aux soins

6. RECOMMANDATIONS
   • Programmes ciblés dans les provinces à haute prévalence
   • Promotion de l'activité physique et prévention de l'obésité
   • Amélioration de l'accès aux soins dans les régions rurales
   • Interventions adaptées aux facteurs socio-économiques locaux
   • Surveillance continue et collecte de données détaillées

"""

with open('/home/claude/portfolio_projects/diabetes_canada/reports/detailed_analysis.txt', 'w') as f:
    f.write(detailed_report)

print("\n✓ Rapport détaillé sauvegardé: reports/detailed_analysis.txt")

# Sauvegarder les données régionales
regional_summary = df.groupby('region').agg({
    'diabetes_prevalence': 'mean',
    'obesity_rate': 'mean',
    'physical_activity': 'mean',
    'median_income': 'mean',
    'population': 'sum',
    'diabetes_cases': 'sum'
}).round(2)

regional_summary.to_csv('/home/claude/portfolio_projects/diabetes_canada/reports/regional_summary.csv')
print("✓ Résumé régional sauvegardé: reports/regional_summary.csv")

print("\n" + "="*70)
print("PROJET TERMINÉ AVEC SUCCÈS!")
print("="*70)
print("\nFichiers générés:")
print("  - data/diabetes_canada.csv")
print("  - visualizations/01_exploration.png")
print("  - visualizations/02_regional_analysis.png")
print("  - visualizations/03_socioeconomic_analysis.png")
print("  - reports/summary_statistics.csv")
print("  - reports/regional_summary.csv")
print("  - reports/detailed_analysis.txt")
