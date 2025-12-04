"""
Page d'accueil de l'application de prédiction de puissance éolienne
"""

import streamlit as st
import sys
from pathlib import Path

# Ajouter le répertoire parent au path
sys.path.append(str(Path(__file__).parent.parent))

# Configuration de la page
st.set_page_config(
    page_title="Accueil - Prédiction Éolienne",
    page_icon="🏠",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
<style>
.main-title {
    text-align: center;
    color: #1E88E5;
    font-size: 3em;
    font-weight: bold;
    margin-bottom: 20px;
}

.subtitle {
    text-align: center;
    color: #555;
    font-size: 1.3em;
    margin-bottom: 40px;
}

.feature-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 30px;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    height: 100%;
}

.feature-icon {
    font-size: 3em;
    margin-bottom: 15px;
}

.feature-title {
    font-size: 1.5em;
    font-weight: bold;
    margin-bottom: 10px;
}

.feature-text {
    font-size: 1em;
    line-height: 1.5;
}

.stats-card {
    background-color: #f8f9fa;
    padding: 20px;
    border-radius: 10px;
    border-left: 4px solid #1E88E5;
    margin: 10px 0;
}

.stats-number {
    font-size: 2.5em;
    font-weight: bold;
    color: #1E88E5;
}

.stats-label {
    font-size: 1em;
    color: #666;
}
</style>
""", unsafe_allow_html=True)

# En-tête
st.markdown('<h1 class="main-title">Prédiction de puissance éolienne</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Par Owen Sogbadji</p>', unsafe_allow_html=True)

# Image ou bannière (placeholder)
st.image("https://images.unsplash.com/photo-1532601224476-15c79f2f7a51?w=1200&h=400&fit=crop",
         use_container_width=True,
         caption="L'énergie éolienne : une source d'énergie renouvelable propre et durable")

st.markdown("---")

# Description du projet
st.markdown("""
## À propos du projet

Cette application web interactive présente un projet de **deep learning from scratch** qui prédit
la **vitesse du vent** (et donc la **puissance électrique** produite par une éolienne) en utilisant
un réseau de neurones profond développé entièrement avec NumPy.

### Objectifs
- Démontrer l'application du deep learning dans le domaine de l'énergie renouvelable
- Créer un outil interactif pour visualiser les performances du modèle
""")

st.markdown("---")

# Statistiques clés
st.markdown("## Statistiques clés du projet")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div class="stats-card">
        <div class="stats-number">87K+</div>
        <div class="stats-label">Heures de données</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stats-card">
        <div class="stats-number">1.64</div>
        <div class="stats-label">RMSE (m/s)</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stats-card">
        <div class="stats-number">7</div>
        <div class="stats-label">Couches cachées</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="stats-card">
        <div class="stats-number">8</div>
        <div class="stats-label">Features d'entrée</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Contexte technique
st.markdown("## Contexte technique")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Meachine learning

    - **Type de problème** : Régression (prédiction de valeur continue)
    - **Modèle** : deep neural network (DNN)
    - **Framework** : Développé from scratch avec NumPy
    - **Activation** : ReLU pour les couches cachées
    - **Optimisation** : Gradient descent
    - **Fonction de coût** : Mean squared error (MSE)
    """)

with col2:
    st.markdown("""
    ### Données

    - **Source** : Données météorologiques horaires
    - **Features** :
        - Vitesse du vent (heures précédentes)
        - Température de l'air
        - Densité de l'air
        - Heure, jour, année
    - **Période** : Plusieurs années de données
    - **Split** : 70% d'entraînement, 30% de test
    """)

st.markdown("---")

# Processus du projet
st.markdown("## Processus du projet")

st.markdown("""
1. **Collecte des données** : Récupération de données météorologiques historiques
2. **Analyse exploratoire** : Compréhension des patterns et distributions
3. **Prétraitement** : Normalisation et préparation des données
4. **Construction du modèle** : Développement du DNN from scratch
5. **Entraînement** : Optimisation des hyperparamètres
6. **Validation** : Évaluation des performances
7. **Déploiement** : Application web interactive avec Streamlit
""")

st.markdown("---")

# Appel à l'action
st.markdown("## Commencez l'exploration")

col1, col2 = st.columns(2)

with col1:
    if st.button("Voir la méthodologie", use_container_width=True):
        st.switch_page("pages/2_Methodologie.py")

with col2:
    if st.button("Voir les résultats", use_container_width=True):
        st.switch_page("pages/3_Resultats.py")

st.markdown("---")

# Information supplémentaire
st.info("""
**Conseil** : Commencez par la page Méthodologie pour comprendre l'approche technique,
Puis explorez les Résultats pour voir les performances du modèle.
""")

# Footer
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem 0; margin-top: 2rem; border-top: 1px solid #ddd;">
    <p>Projet de deep learning - Prédiction de puissance éolienne</p>
    <p>Développé avec Python, NumPy et Streamlit</p>
</div>
""", unsafe_allow_html=True)
