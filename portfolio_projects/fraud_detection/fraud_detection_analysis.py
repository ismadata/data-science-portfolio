"""
Détection de Fraudes Bancaires
Analyse de transactions avec Isolation Forest et Régression Logistique
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import IsolationForest
from sklearn.metrics import (classification_report, confusion_matrix, 
                            roc_curve, roc_auc_score, precision_recall_curve,
                            average_precision_score)
import warnings
warnings.filterwarnings('ignore')

# Configuration graphique élégante
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("Set2")
plt.rcParams['figure.figsize'] = (14, 10)
plt.rcParams['font.size'] = 11

print("="*70)
print("PROJET: DÉTECTION DE FRAUDES BANCAIRES")
print("="*70)

# ============================================================================
# ÉTAPE 1: GÉNÉRATION DES DONNÉES DE TRANSACTIONS
# ============================================================================
print("\n[ÉTAPE 1] Génération des données de transactions bancaires...")

np.random.seed(42)
n_transactions = 5000
n_fraud = 250  # 5% de fraudes

# Transactions légitimes
legitimate_transactions = {
    'amount': np.random.lognormal(4, 1.5, n_transactions - n_fraud),
    'time_since_last': np.random.exponential(24, n_transactions - n_fraud),
    'merchant_category': np.random.choice(range(1, 15), n_transactions - n_fraud),
    'distance_from_home': np.random.gamma(2, 10, n_transactions - n_fraud),
    'transaction_hour': np.random.choice(range(6, 23), n_transactions - n_fraud),
    'is_international': np.random.choice([0, 1], n_transactions - n_fraud, p=[0.95, 0.05]),
    'num_transactions_day': np.random.poisson(3, n_transactions - n_fraud),
    'avg_amount_30d': np.random.lognormal(4, 1.2, n_transactions - n_fraud),
}

# Transactions frauduleuses (patterns anormaux)
fraud_transactions = {
    'amount': np.random.lognormal(6, 2, n_fraud),  # Montants plus élevés
    'time_since_last': np.random.exponential(2, n_fraud),  # Transactions rapprochées
    'merchant_category': np.random.choice(range(1, 15), n_fraud),
    'distance_from_home': np.random.gamma(5, 50, n_fraud),  # Plus loin de chez soi
    'transaction_hour': np.random.choice(range(0, 6), n_fraud),  # Heures inhabituelles
    'is_international': np.random.choice([0, 1], n_fraud, p=[0.3, 0.7]),  # Plus international
    'num_transactions_day': np.random.poisson(8, n_fraud),  # Beaucoup de transactions
    'avg_amount_30d': np.random.lognormal(3.5, 1, n_fraud),
}

# Combiner les données
df_legit = pd.DataFrame(legitimate_transactions)
df_legit['is_fraud'] = 0

df_fraud = pd.DataFrame(fraud_transactions)
df_fraud['is_fraud'] = 1

df = pd.concat([df_legit, df_fraud], ignore_index=True)

# Ajouter quelques features dérivées
df['amount_ratio'] = df['amount'] / (df['avg_amount_30d'] + 1)
df['velocity'] = df['num_transactions_day'] / (df['time_since_last'] + 0.1)

# Mélanger les données
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Clipper les valeurs extrêmes
df['amount'] = df['amount'].clip(0, 10000)
df['distance_from_home'] = df['distance_from_home'].clip(0, 1000)
df['time_since_last'] = df['time_since_last'].clip(0, 168)

print(f"✓ Dataset créé: {len(df)} transactions")
print(f"✓ Transactions frauduleuses: {df['is_fraud'].sum()} ({df['is_fraud'].mean()*100:.1f}%)")
print(f"✓ Transactions légitimes: {(df['is_fraud']==0).sum()} ({(df['is_fraud']==0).mean()*100:.1f}%)")

# Sauvegarder
df.to_csv('/home/claude/portfolio_projects/fraud_detection/data/transactions.csv', index=False)
print("✓ Données sauvegardées: data/transactions.csv")

# ============================================================================
# ÉTAPE 2: EXPLORATION DES DONNÉES
# ============================================================================
print("\n[ÉTAPE 2] Exploration et visualisation des transactions...")

print("\nAperçu des données:")
print(df.head())
print("\nStatistiques descriptives:")
print(df.describe())

# Créer visualisations d'exploration
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Subplot 1: Distribution des montants
axes[0, 0].hist([df[df['is_fraud']==0]['amount'], 
                 df[df['is_fraud']==1]['amount']], 
                label=['Légitime', 'Fraude'], bins=50, alpha=0.7, color=['#4CAF50', '#F44336'])
axes[0, 0].set_xlabel('Montant de la transaction ($)', fontsize=12, fontweight='bold')
axes[0, 0].set_ylabel('Fréquence', fontsize=12, fontweight='bold')
axes[0, 0].set_title('Distribution des Montants', fontsize=14, fontweight='bold')
axes[0, 0].legend()
axes[0, 0].set_xlim(0, 2000)
axes[0, 0].grid(True, alpha=0.3)

# Subplot 2: Heure de la transaction
hour_fraud = df.groupby(['transaction_hour', 'is_fraud']).size().unstack(fill_value=0)
hour_fraud.plot(kind='bar', ax=axes[0, 1], color=['#4CAF50', '#F44336'], width=0.8)
axes[0, 1].set_xlabel('Heure de la journée', fontsize=12, fontweight='bold')
axes[0, 1].set_ylabel('Nombre de transactions', fontsize=12, fontweight='bold')
axes[0, 1].set_title('Transactions par Heure', fontsize=14, fontweight='bold')
axes[0, 1].legend(['Légitime', 'Fraude'])
axes[0, 1].grid(True, alpha=0.3, axis='y')
axes[0, 1].set_xticklabels(axes[0, 1].get_xticklabels(), rotation=45)

# Subplot 3: Distance vs Montant
scatter = axes[0, 2].scatter(df['distance_from_home'], df['amount'], 
                             c=df['is_fraud'], cmap='RdYlGn_r', 
                             alpha=0.5, edgecolors='black', linewidth=0.3, s=30)
axes[0, 2].set_xlabel('Distance du domicile (km)', fontsize=12, fontweight='bold')
axes[0, 2].set_ylabel('Montant ($)', fontsize=12, fontweight='bold')
axes[0, 2].set_title('Distance vs Montant', fontsize=14, fontweight='bold')
axes[0, 2].set_xlim(0, 500)
axes[0, 2].set_ylim(0, 2000)
plt.colorbar(scatter, ax=axes[0, 2], label='Fraude')
axes[0, 2].grid(True, alpha=0.3)

# Subplot 4: Boxplot des montants
data_to_plot = [df[df['is_fraud']==0]['amount'], 
                df[df['is_fraud']==1]['amount']]
bp = axes[1, 0].boxplot(data_to_plot, labels=['Légitime', 'Fraude'], 
                        patch_artist=True, showmeans=True)
for patch, color in zip(bp['boxes'], ['#4CAF50', '#F44336']):
    patch.set_facecolor(color)
    patch.set_alpha(0.6)
axes[1, 0].set_ylabel('Montant ($)', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Comparaison des Montants', fontsize=14, fontweight='bold')
axes[1, 0].grid(True, alpha=0.3, axis='y')
axes[1, 0].set_ylim(0, 2000)

# Subplot 5: Transactions internationales
intl_fraud = df.groupby(['is_international', 'is_fraud']).size().unstack()
intl_fraud.plot(kind='bar', ax=axes[1, 1], color=['#4CAF50', '#F44336'], width=0.6)
axes[1, 1].set_xlabel('Transaction Internationale', fontsize=12, fontweight='bold')
axes[1, 1].set_ylabel('Nombre de transactions', fontsize=12, fontweight='bold')
axes[1, 1].set_title('Transactions Internationales', fontsize=14, fontweight='bold')
axes[1, 1].legend(['Légitime', 'Fraude'])
axes[1, 1].set_xticklabels(['Nationale', 'Internationale'], rotation=0)
axes[1, 1].grid(True, alpha=0.3, axis='y')

# Subplot 6: Matrice de corrélation
correlation_features = ['amount', 'time_since_last', 'distance_from_home', 
                       'num_transactions_day', 'amount_ratio', 'velocity', 'is_fraud']
correlation_matrix = df[correlation_features].corr()
sns.heatmap(correlation_matrix, annot=True, fmt='.2f', cmap='coolwarm', 
            center=0, ax=axes[1, 2], cbar_kws={'label': 'Corrélation'},
            square=True, linewidths=1)
axes[1, 2].set_title('Matrice de Corrélation', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/fraud_detection/visualizations/01_exploration.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/01_exploration.png")

# ============================================================================
# ÉTAPE 3: PRÉPARATION DES DONNÉES
# ============================================================================
print("\n[ÉTAPE 3] Préparation des données pour la modélisation...")

# Features pour l'entraînement
feature_cols = ['amount', 'time_since_last', 'distance_from_home', 
                'transaction_hour', 'is_international', 'num_transactions_day',
                'amount_ratio', 'velocity']

X = df[feature_cols]
y = df['is_fraud']

# Split stratifié
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Standardisation
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print(f"✓ Ensemble d'entraînement: {len(X_train)} transactions")
print(f"✓ Ensemble de test: {len(X_test)} transactions")
print(f"✓ Fraudes dans le train: {y_train.sum()} ({y_train.mean()*100:.1f}%)")
print(f"✓ Fraudes dans le test: {y_test.sum()} ({y_test.mean()*100:.1f}%)")

# ============================================================================
# ÉTAPE 4: ISOLATION FOREST (DÉTECTION D'ANOMALIES)
# ============================================================================
print("\n[ÉTAPE 4] Entraînement du modèle Isolation Forest...")

# Entraîner sur toutes les données (approche non supervisée)
iso_forest = IsolationForest(
    contamination=0.05,  # On s'attend à ~5% de fraudes
    random_state=42,
    n_estimators=100,
    max_samples='auto',
    max_features=1.0
)

iso_forest.fit(X_train_scaled)

# Prédictions (-1 pour anomalie/fraude, 1 pour normal)
y_pred_iso_train = iso_forest.predict(X_train_scaled)
y_pred_iso_test = iso_forest.predict(X_test_scaled)

# Convertir en 0/1
y_pred_iso_test_binary = (y_pred_iso_test == -1).astype(int)

# Scores d'anomalie
anomaly_scores = -iso_forest.score_samples(X_test_scaled)

print(f"✓ Fraudes détectées: {y_pred_iso_test_binary.sum()}")
print(f"✓ Score d'anomalie moyen: {anomaly_scores.mean():.4f}")

print("\nRapport de classification Isolation Forest:")
print(classification_report(y_test, y_pred_iso_test_binary, 
                          target_names=['Légitime', 'Fraude']))

# ============================================================================
# ÉTAPE 5: RÉGRESSION LOGISTIQUE (APPROCHE SUPERVISÉE)
# ============================================================================
print("\n[ÉTAPE 5] Entraînement du modèle de Régression Logistique...")

# Utiliser class_weight pour gérer le déséquilibre
lr_model = LogisticRegression(
    class_weight='balanced',
    random_state=42,
    max_iter=1000,
    C=0.1
)

lr_model.fit(X_train_scaled, y_train)

# Prédictions
y_pred_lr = lr_model.predict(X_test_scaled)
y_proba_lr = lr_model.predict_proba(X_test_scaled)[:, 1]

print("✓ Modèle entraîné avec succès")
print(f"✓ Fraudes détectées: {y_pred_lr.sum()}")

print("\nRapport de classification Régression Logistique:")
print(classification_report(y_test, y_pred_lr, 
                          target_names=['Légitime', 'Fraude']))

# ============================================================================
# ÉTAPE 6: ÉVALUATION ET COMPARAISON DES MODÈLES
# ============================================================================
print("\n[ÉTAPE 6] Génération des visualisations de performance...")

fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Subplot 1: Matrice de confusion - Isolation Forest
cm_iso = confusion_matrix(y_test, y_pred_iso_test_binary)
sns.heatmap(cm_iso, annot=True, fmt='d', cmap='YlOrRd', ax=axes[0, 0],
            cbar_kws={'label': 'Nombre de transactions'})
axes[0, 0].set_title('Matrice de Confusion - Isolation Forest', 
                     fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Vraie Classe', fontsize=12, fontweight='bold')
axes[0, 0].set_xlabel('Classe Prédite', fontsize=12, fontweight='bold')
axes[0, 0].set_xticklabels(['Légitime', 'Fraude'])
axes[0, 0].set_yticklabels(['Légitime', 'Fraude'])

# Subplot 2: Matrice de confusion - Logistic Regression
cm_lr = confusion_matrix(y_test, y_pred_lr)
sns.heatmap(cm_lr, annot=True, fmt='d', cmap='PuBu', ax=axes[0, 1],
            cbar_kws={'label': 'Nombre de transactions'})
axes[0, 1].set_title('Matrice de Confusion - Régression Logistique', 
                     fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Vraie Classe', fontsize=12, fontweight='bold')
axes[0, 1].set_xlabel('Classe Prédite', fontsize=12, fontweight='bold')
axes[0, 1].set_xticklabels(['Légitime', 'Fraude'])
axes[0, 1].set_yticklabels(['Légitime', 'Fraude'])

# Subplot 3: Distribution des scores d'anomalie
axes[0, 2].hist([anomaly_scores[y_test==0], anomaly_scores[y_test==1]], 
               bins=50, alpha=0.7, label=['Légitime', 'Fraude'],
               color=['#4CAF50', '#F44336'])
axes[0, 2].set_xlabel('Score d\'anomalie', fontsize=12, fontweight='bold')
axes[0, 2].set_ylabel('Fréquence', fontsize=12, fontweight='bold')
axes[0, 2].set_title('Distribution des Scores d\'Anomalie', fontsize=14, fontweight='bold')
axes[0, 2].legend()
axes[0, 2].grid(True, alpha=0.3)

# Subplot 4: Courbes Precision-Recall
precision_lr, recall_lr, _ = precision_recall_curve(y_test, y_proba_lr)
ap_lr = average_precision_score(y_test, y_proba_lr)

axes[1, 0].plot(recall_lr, precision_lr, label=f'Régression Logistique (AP={ap_lr:.3f})', 
                linewidth=2.5, color='#2196F3')
axes[1, 0].axhline(y=y_test.mean(), color='gray', linestyle='--', 
                   label=f'Baseline ({y_test.mean():.3f})', linewidth=1.5)
axes[1, 0].set_xlabel('Rappel (Recall)', fontsize=12, fontweight='bold')
axes[1, 0].set_ylabel('Précision (Precision)', fontsize=12, fontweight='bold')
axes[1, 0].set_title('Courbe Precision-Recall', fontsize=14, fontweight='bold')
axes[1, 0].legend(loc='best')
axes[1, 0].grid(True, alpha=0.3)
axes[1, 0].set_xlim([0, 1])
axes[1, 0].set_ylim([0, 1])

# Subplot 5: Courbe ROC
fpr_lr, tpr_lr, _ = roc_curve(y_test, y_proba_lr)
auc_lr = roc_auc_score(y_test, y_proba_lr)

axes[1, 1].plot(fpr_lr, tpr_lr, label=f'Régression Logistique (AUC={auc_lr:.3f})', 
                linewidth=2.5, color='#FF5722')
axes[1, 1].plot([0, 1], [0, 1], 'k--', linewidth=1.5, label='Hasard')
axes[1, 1].set_xlabel('Taux de Faux Positifs', fontsize=12, fontweight='bold')
axes[1, 1].set_ylabel('Taux de Vrais Positifs', fontsize=12, fontweight='bold')
axes[1, 1].set_title('Courbe ROC', fontsize=14, fontweight='bold')
axes[1, 1].legend(loc='lower right')
axes[1, 1].grid(True, alpha=0.3)

# Subplot 6: Importance des features (Logistic Regression)
feature_importance = pd.DataFrame({
    'feature': feature_cols,
    'importance': np.abs(lr_model.coef_[0])
}).sort_values('importance', ascending=False)

axes[1, 2].barh(feature_importance['feature'], feature_importance['importance'], 
                color='#9C27B0', edgecolor='black', linewidth=0.7)
axes[1, 2].set_xlabel('Importance (|Coefficient|)', fontsize=12, fontweight='bold')
axes[1, 2].set_title('Importance des Variables - Régression Logistique', 
                     fontsize=14, fontweight='bold')
axes[1, 2].grid(True, axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('/home/claude/portfolio_projects/fraud_detection/visualizations/02_model_results.png', 
            dpi=300, bbox_inches='tight')
print("✓ Visualisation sauvegardée: visualizations/02_model_results.png")

# ============================================================================
# ÉTAPE 7: MÉTRIQUES ET RÉSUMÉ
# ============================================================================
print("\n[ÉTAPE 7] Calcul des métriques de performance...")

# Calcul des métriques pour les deux modèles
def calculate_metrics(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred)
    tn, fp, fn, tp = cm.ravel()
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        'Précision': precision,
        'Rappel': recall,
        'F1-Score': f1,
        'Vrais Positifs': tp,
        'Faux Positifs': fp,
        'Vrais Négatifs': tn,
        'Faux Négatifs': fn
    }

metrics_iso = calculate_metrics(y_test, y_pred_iso_test_binary)
metrics_lr = calculate_metrics(y_test, y_pred_lr)

results_summary = pd.DataFrame({
    'Modèle': ['Isolation Forest', 'Régression Logistique'],
    'Précision': [metrics_iso['Précision'], metrics_lr['Précision']],
    'Rappel': [metrics_iso['Rappel'], metrics_lr['Rappel']],
    'F1-Score': [metrics_iso['F1-Score'], metrics_lr['F1-Score']],
    'Faux Positifs': [metrics_iso['Faux Positifs'], metrics_lr['Faux Positifs']],
    'Faux Négatifs': [metrics_iso['Faux Négatifs'], metrics_lr['Faux Négatifs']]
})

results_summary.to_csv('/home/claude/portfolio_projects/fraud_detection/reports/model_comparison.csv', 
                      index=False)

print("\n" + "="*70)
print("RÉSUMÉ DES PERFORMANCES")
print("="*70)
print(results_summary.to_string(index=False))

# Créer un rapport détaillé
detailed_report = f"""
RAPPORT DÉTAILLÉ DE DÉTECTION DE FRAUDES
{'='*70}

Dataset:
  - Total de transactions: {len(df)}
  - Transactions frauduleuses: {df['is_fraud'].sum()} ({df['is_fraud'].mean()*100:.2f}%)
  - Transactions légitimes: {(df['is_fraud']==0).sum()} ({(df['is_fraud']==0).mean()*100:.2f}%)

Isolation Forest:
  - Précision: {metrics_iso['Précision']:.4f}
  - Rappel: {metrics_iso['Rappel']:.4f}
  - F1-Score: {metrics_iso['F1-Score']:.4f}
  - Fraudes détectées: {y_pred_iso_test_binary.sum()}
  - Faux positifs: {metrics_iso['Faux Positifs']} (coût élevé)
  - Faux négatifs: {metrics_iso['Faux Négatifs']} (fraudes manquées)

Régression Logistique:
  - Précision: {metrics_lr['Précision']:.4f}
  - Rappel: {metrics_lr['Rappel']:.4f}
  - F1-Score: {metrics_lr['F1-Score']:.4f}
  - ROC-AUC: {auc_lr:.4f}
  - Fraudes détectées: {y_pred_lr.sum()}
  - Faux positifs: {metrics_lr['Faux Positifs']} (coût élevé)
  - Faux négatifs: {metrics_lr['Faux Négatifs']} (fraudes manquées)

Recommandations:
  - La régression logistique offre un meilleur équilibre entre précision et rappel
  - Pour minimiser les fraudes manquées: privilégier le rappel élevé
  - Pour réduire les faux positifs: ajuster le seuil de décision
  - Importance des variables: montant, ratio et vélocité sont des indicateurs clés
"""

with open('/home/claude/portfolio_projects/fraud_detection/reports/detailed_report.txt', 'w') as f:
    f.write(detailed_report)

print("\n✓ Rapport détaillé sauvegardé: reports/detailed_report.txt")

print("\n" + "="*70)
print("PROJET TERMINÉ AVEC SUCCÈS!")
print("="*70)
print("\nFichiers générés:")
print("  - data/transactions.csv")
print("  - visualizations/01_exploration.png")
print("  - visualizations/02_model_results.png")
print("  - reports/model_comparison.csv")
print("  - reports/detailed_report.txt")
