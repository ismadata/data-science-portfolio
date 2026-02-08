"""
Prédiction des Maladies Cardiaques
Analyse complète avec régression logistique et forêts aléatoires
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (classification_report, confusion_matrix, 
                            roc_curve, roc_auc_score, precision_recall_curve)
import warnings
warnings.filterwarnings('ignore')

# Configuration pour des graphiques élégants
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 11

print("="*70)
print("PROJET: PRÉDICTION DES MALADIES CARDIAQUES")
print("="*70)

# ============================================================================
# ÉTAPE 1: GÉNÉRATION DES DONNÉES SYNTHÉTIQUES
# ============================================================================
print("\n[ÉTAPE 1] Génération des données médicales synthétiques...")

np.random.seed(42)
n_samples = 1000

# Création d'un dataset réaliste de maladies cardiaques
data = {
    'age': np.random.normal(54, 10, n_samples).astype(int),
    'sex': np.random.choice([0, 1], n_samples),  # 0: F, 1: M
    'chest_pain': np.random.choice([0, 1, 2, 3], n_samples),
    'resting_bp': np.random.normal(130, 18, n_samples),
    'cholesterol': np.random.normal(245, 52, n_samples),
    'fasting_bs': np.random.choice([0, 1], n_samples, p=[0.85, 0.15]),
    'resting_ecg': np.random.choice([0, 1, 2], n_samples),
    'max_hr': np.random.normal(150, 25, n_samples),
    'exercise_angina': np.random.choice([0, 1], n_samples),
    'oldpeak': np.random.exponential(1, n_samples),
    'st_slope': np.random.choice([0, 1, 2], n_samples)
}

df = pd.DataFrame(data)

# Clipping des valeurs aux plages réalistes
df['age'] = df['age'].clip(29, 77)
df['resting_bp'] = df['resting_bp'].clip(90, 200)
df['cholesterol'] = df['cholesterol'].clip(120, 400)
df['max_hr'] = df['max_hr'].clip(70, 200)
df['oldpeak'] = df['oldpeak'].clip(0, 6.2)

# Création de la variable cible avec des corrélations réalistes
risk_score = (
    0.3 * (df['age'] > 55).astype(int) +
    0.2 * df['sex'] +
    0.25 * (df['chest_pain'] >= 2).astype(int) +
    0.15 * (df['cholesterol'] > 240).astype(int) +
    0.2 * df['exercise_angina'] +
    0.15 * (df['oldpeak'] > 2).astype(int) +
    0.1 * (df['max_hr'] < 120).astype(int) +
    np.random.normal(0, 0.3, n_samples)
)

df['heart_disease'] = (risk_score > 0.65).astype(int)

print(f"✓ Dataset créé: {len(df)} patients")
print(f"✓ Taux de maladies cardiaques: {df['heart_disease'].mean()*100:.1f}%")

# Sauvegarder les données
df.to_csv('/home/claude/portfolio_projects/heart_disease/data/heart_disease_data.csv', index=False)
print("✓ Données sauvegardées: data/heart_disease_data.csv")

# ============================================================================
# ÉTAPE 2: EXPLORATION ET VISUALISATION DES DONNÉES
# ============================================================================
print("\n[ÉTAPE 2] Exploration des données...")

print("\nAperçu des données:")
print(df.head())
print("\nStatistiques descriptives:")
print(df.describe())
print("\nValeurs manquantes:")
print(df.isnull().sum())

# Visualisation 1: Distribution de l'âge par diagnostic
fig, axes = plt.subplots(2, 2, figsize=(15, 12))

# Subplot 1: Distribution de l'âge
axes[0, 0].hist([df[df['heart_disease']==0]['age'], 
                 df[df['heart_disease']==1]['age']], 
                label=['Sain', 'Maladie cardiaque'], bins=20, alpha=0.7)
axes[0, 0].set_xlabel('Âge', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Fréquence', fontsize=12, fontweight='bold')
axes[0, 0].set_title('Distribution de l\'âge selon le diagnostic', fontsize=14, fontweight='bold')
axes[0, 0].legend()
axes[0, 0].grid(True, alpha=0.3)

# Subplot 2: Cholestérol vs Âge
scatter = axes[0, 1].scatter(df['age'], df['cholesterol'], 
                             c=df['heart_disease'], cmap='coolwarm', 
                             alpha=0.6, edgecolors='black', linewidth=0.5)
axes[0, 1].set_xlabel('Âge', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Cholestérol (mg/dL)', fontsize=12, fontweight='bold')
axes[0, 1].set_title('Cholestérol vs Âge', fontsize=14, fontweight='bold')
plt.colorbar(scatter, ax=axes[0, 1], label='Maladie cardiaque')
axes[0, 1].grid(True, alpha=0.3)

# Subplot 3: Distribution des types de douleur thoracique
chest_pain_counts = df.groupby(['chest_pain', 'heart_disease']).size().unstack()
chest_pain_counts.plot(kind='bar', ax=axes[1, 0], color=['#66c2a5', '#fc8d62'])
axes[1, 0].set_xlabel('Type de douleur thoracique', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Nombre de patients', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Douleur thoracique et diagnostic', fontsize=14, fontweight='bold')
axes[1, 0].legend(['Sain', 'Maladie cardiaque'])
axes[1, 0].set_xticklabels(axes[1, 0].get_xticklabels(), rotation=0)
axes[1, 0].grid(True, alpha=0.3)

# Subplot 4: Matrice de corrélation
correlation_matrix = df.corr()
sns.heatmap(correlation_matrix, annot=False, cmap='RdYlBu_r', 
            center=0, ax=axes[1, 1], cbar_kws={'label': 'Corrélation'})
axes[1, 1].set_title('Matrice de corrélation des variables', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/heart_disease/visualizations/01_exploration.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/01_exploration.png")

# ============================================================================
# ÉTAPE 3: PRÉPARATION DES DONNÉES
# ============================================================================
print("\n[ÉTAPE 3] Préparation des données pour la modélisation...")

# Séparation features et target
X = df.drop('heart_disease', axis=1)
y = df['heart_disease']

# Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Standardisation
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✓ Ensemble d'entraînement: {len(X_train)} patients")
print(f"✓ Ensemble de test: {len(X_test)} patients")
print(f"✓ Distribution dans le train - Sains: {(y_train==0).sum()}, Malades: {(y_train==1).sum()}")

# ============================================================================
# ÉTAPE 4: RÉGRESSION LOGISTIQUE
# ============================================================================
print("\n[ÉTAPE 4] Entraînement du modèle de régression logistique...")

# Grid search pour trouver les meilleurs hyperparamètres
param_grid_lr = {
    'C': [0.01, 0.1, 1, 10],
    'penalty': ['l2'],
    'solver': ['lbfgs']
}

lr_grid = GridSearchCV(
    LogisticRegression(random_state=42, max_iter=1000),
    param_grid_lr, cv=5, scoring='roc_auc', n_jobs=-1
)

lr_grid.fit(X_train_scaled, y_train)
lr_model = lr_grid.best_estimator_

# Prédictions
y_pred_lr = lr_model.predict(X_test_scaled)
y_proba_lr = lr_model.predict_proba(X_test_scaled)[:, 1]

# Évaluation
print(f"\n✓ Meilleurs paramètres: {lr_grid.best_params_}")
print(f"✓ Score ROC-AUC: {roc_auc_score(y_test, y_proba_lr):.4f}")
print("\nRapport de classification:")
print(classification_report(y_test, y_pred_lr, target_names=['Sain', 'Maladie cardiaque']))

# ============================================================================
# ÉTAPE 5: FORÊT ALÉATOIRE
# ============================================================================
print("\n[ÉTAPE 5] Entraînement du modèle Random Forest...")

# Grid search
param_grid_rf = {
    'n_estimators': [100, 200],
    'max_depth': [10, 15, 20],
    'min_samples_split': [2, 5],
    'min_samples_leaf': [1, 2]
}

rf_grid = GridSearchCV(
    RandomForestClassifier(random_state=42),
    param_grid_rf, cv=5, scoring='roc_auc', n_jobs=-1
)

rf_grid.fit(X_train_scaled, y_train)
rf_model = rf_grid.best_estimator_

# Prédictions
y_pred_rf = rf_model.predict(X_test_scaled)
y_proba_rf = rf_model.predict_proba(X_test_scaled)[:, 1]

# Évaluation
print(f"\n✓ Meilleurs paramètres: {rf_grid.best_params_}")
print(f"✓ Score ROC-AUC: {roc_auc_score(y_test, y_proba_rf):.4f}")
print("\nRapport de classification:")
print(classification_report(y_test, y_pred_rf, target_names=['Sain', 'Maladie cardiaque']))

# ============================================================================
# ÉTAPE 6: VISUALISATION DES RÉSULTATS
# ============================================================================
print("\n[ÉTAPE 6] Génération des visualisations de performance...")

fig, axes = plt.subplots(2, 2, figsize=(16, 14))

# Subplot 1: Matrices de confusion
cm_lr = confusion_matrix(y_test, y_pred_lr)
cm_rf = confusion_matrix(y_test, y_pred_rf)

sns.heatmap(cm_lr, annot=True, fmt='d', cmap='Blues', ax=axes[0, 0], 
            cbar_kws={'label': 'Nombre de patients'})
axes[0, 0].set_title('Matrice de Confusion - Régression Logistique', 
                     fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Vraie Classe', fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel('Classe Prédite', fontsize=12, fontweight='bold')
axes[0, 0].set_xticklabels(['Sain', 'Malade'])
axes[0, 0].set_yticklabels(['Sain', 'Malade'])

sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Greens', ax=axes[0, 1],
            cbar_kws={'label': 'Nombre de patients'})
axes[0, 1].set_title('Matrice de Confusion - Random Forest', 
                     fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Vraie Classe', fontsize=12, fontweight='bold')
axes[0, 1].set_xlabel('Classe Prédite', fontsize=12, fontweight='bold')
axes[0, 1].set_xticklabels(['Sain', 'Malade'])
axes[0, 1].set_yticklabels(['Sain', 'Malade'])

# Subplot 2: Courbes ROC
fpr_lr, tpr_lr, _ = roc_curve(y_test, y_proba_lr)
fpr_rf, tpr_rf, _ = roc_curve(y_test, y_proba_rf)

axes[1, 0].plot(fpr_lr, tpr_lr, label=f'Régression Logistique (AUC = {roc_auc_score(y_test, y_proba_lr):.3f})', 
                linewidth=2.5, color='#e74c3c')
axes[1, 0].plot(fpr_rf, tpr_rf, label=f'Random Forest (AUC = {roc_auc_score(y_test, y_proba_rf):.3f})', 
                linewidth=2.5, color='#27ae60')
axes[1, 0].plot([0, 1], [0, 1], 'k--', linewidth=1.5, label='Hasard')
axes[1, 0].set_xlabel('Taux de Faux Positifs', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Taux de Vrais Positifs', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Courbes ROC - Comparaison des Modèles', fontsize=14, fontweight='bold')
axes[1, 0].legend(loc='lower right', fontsize=10)
axes[1, 0].grid(True, alpha=0.3)

# Subplot 3: Feature Importance (Random Forest)
feature_importance = pd.DataFrame({
    'feature': X.columns,
    'importance': rf_model.feature_importances_
}).sort_values('importance', ascending=False)

axes[1, 1].barh(feature_importance['feature'], feature_importance['importance'], 
                color='teal', edgecolor='black', linewidth=0.7)
axes[1, 1].set_xlabel('Importance', fontsize=12, fontweight='bold')
axes[1, 1].set_title('Importance des Variables - Random Forest', fontsize=14, fontweight='bold')
axes[1, 1].grid(True, axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/heart_disease/visualizations/02_model_results.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/02_model_results.png")

# ============================================================================
# ÉTAPE 7: RÉSUMÉ ET SAUVEGARDE DES RÉSULTATS
# ============================================================================
print("\n[ÉTAPE 7] Génération du résumé des résultats...")

results_summary = {
    'Modèle': ['Régression Logistique', 'Random Forest'],
    'ROC-AUC Score': [roc_auc_score(y_test, y_proba_lr), roc_auc_score(y_test, y_proba_rf)],
    'Précision': [
        confusion_matrix(y_test, y_pred_lr)[1, 1] / (confusion_matrix(y_test, y_pred_lr)[0, 1] + confusion_matrix(y_test, y_pred_lr)[1, 1]),
        confusion_matrix(y_test, y_pred_rf)[1, 1] / (confusion_matrix(y_test, y_pred_rf)[0, 1] + confusion_matrix(y_test, y_pred_rf)[1, 1])
    ],
    'Rappel': [
        confusion_matrix(y_test, y_pred_lr)[1, 1] / (confusion_matrix(y_test, y_pred_lr)[1, 0] + confusion_matrix(y_test, y_pred_lr)[1, 1]),
        confusion_matrix(y_test, y_pred_rf)[1, 1] / (confusion_matrix(y_test, y_pred_rf)[1, 0] + confusion_matrix(y_test, y_pred_rf)[1, 1])
    ]
}

results_df = pd.DataFrame(results_summary)
results_df.to_csv('/home/claude/portfolio_projects/heart_disease/reports/model_comparison.csv', index=False)
print("\n" + "="*70)
print("RÉSUMÉ DES PERFORMANCES")
print("="*70)
print(results_df.to_string(index=False))
print("\n✓ Résultats sauvegardés: reports/model_comparison.csv")

print("\n" + "="*70)
print("PROJET TERMINÉ AVEC SUCCÈS!")
print("="*70)
print("\nFichiers générés:")
print("  - data/heart_disease_data.csv")
print("  - visualizations/01_exploration.png")
print("  - visualizations/02_model_results.png")
print("  - reports/model_comparison.csv")
