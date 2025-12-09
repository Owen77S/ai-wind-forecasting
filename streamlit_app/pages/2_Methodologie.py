"""
Page méthodologie - Explication de l'approche technique
"""

import streamlit as st
import numpy as np
import pandas as pd
import sys
from pathlib import Path

# Ajouter le répertoire parent au path
sys.path.append(str(Path(__file__).parent.parent))

from utils.visualization import plot_power_curve, plot_neural_network_architecture, plot_power_with_moving_averages
from utils.data_processing import wind_to_power

# Configuration de la page
st.set_page_config(
    page_title="Méthodologie",
    page_icon="",
    layout="wide"
)

# Titre
st.title("Méthodologie")
st.markdown("### Comprendre l'approche technique du projet")

st.markdown("---")

# Section 1 : Le problème
st.header("1. Le problème")

with st.expander("Pourquoi prédire la vitesse du vent et la puissance éolienne ?", expanded=True):
    st.markdown("""
    La prédiction de la vitesse du vent et de la puissance électrique produite par les éoliennes est cruciale pour :

    - **gestion du réseau électrique** : anticiper la production pour équilibrer l'offre et la demande
    - **planification opérationnelle** : optimiser la maintenance et les opérations
    - **efficacité énergétique** : maximiser l'utilisation de l'énergie renouvelable
    - **réduction des coûts** : minimiser le recours aux sources d'énergie de secours
    - **intégration au réseau** : faciliter l'intégration des énergies renouvelables dans le mix énergétique
    """)

# Schéma du processus
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="background-color: #e3f2fd; padding: 20px; border-radius: 10px; text-align: center;">
        <h3>Input</h3>
        <p>features météorologiques<br>(vitesse du vent, température, etc.)</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background-color: #f3e5f5; padding: 20px; border-radius: 10px; text-align: center;">
        <h3>Modèle</h3>
        <p>deep neural network<br>(réseau de neurones profond)</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background-color: #e8f5e9; padding: 20px; border-radius: 10px; text-align: center;">
        <h3>Output</h3>
        <p>- vitesse du vent => puissance électrique (kW)</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Courbe de puissance théorique
st.subheader("Courbe de puissance théorique de l'éolienne")

st.markdown("""
La conversion de la vitesse du vent en puissance électrique suit une **courbe caractéristique** propre à chaque éolienne :
""")

# Slider interactif pour explorer la courbe
col1, col2 = st.columns([2, 1])

with col2:
    st.markdown("### Explorer la courbe")
    wind_speed_test = st.slider(
        "Vitesse du vent (m/s)",
        min_value=0.0,
        max_value=25.0,
        value=10.0,
        step=0.5
    )

    power_test = wind_to_power(wind_speed_test)

    st.metric(
        label="Puissance produite",
        value=f"{power_test:.2f} kW",
        delta=f"{power_test - 47.35:.2f} kW" if wind_speed_test != 0 else None
    )

    # Informations sur les zones
    st.markdown("#### Zones de fonctionnement")
    if wind_speed_test < 3:
        st.error("Arrêt : Vitesse insuffisante")
    elif wind_speed_test < 12:
        st.warning("Montée en puissance : Production croissante")
    else:
        st.success("Puissance nominale : Production optimale")

with col1:
    fig_power = plot_power_curve(highlight_wind=wind_speed_test)
    st.plotly_chart(fig_power, use_container_width=True)

st.markdown("---")

# Section 2 : Les données
st.header("2. Les données")

st.markdown("""
### Description du dataset

Le modèle est entraîné sur des **données météorologiques horaires** couvrant plusieurs années.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="background-color: #f8f9fa; padding: 20px; border-radius: 10px;">
        <h4>période</h4>
        <p><b>entraînement :</b> 87,672 heures</p>
        <p><b>test :</b> 8,758 heures</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background-color: #f8f9fa; padding: 20px; border-radius: 10px;">
        <h4>fréquence</h4>
        <p><b>données horaires</b></p>
        <p>une mesure par heure</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background-color: #f8f9fa; padding: 20px; border-radius: 10px;">
        <h4>features</h4>
        <p><b>8 variables</b> d'entrée</p>
        <p>1 variable de sortie</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("#### Variables utilisées")


features_df = {
    "feature": [
        "year",
        "day",
        "hour",
        "air temperature (°C)",
        "wind speed 3h ago (m/s)",
        "wind speed 2h ago (m/s)",
        "wind speed 1h ago (m/s)",
        "air density"
    ],
    "type": ["temporal", "temporal", "temporal", "environmental", "historical", "historical", "historical", "environmental"],
    "importance": ["faible", "moyenne", "élevée", "moyenne", "très élevée", "très élevée", "très élevée", "moyenne"]
}

st.dataframe(pd.DataFrame(features_df), use_container_width=True, hide_index=True)

st.info("**Note** : Les vitesses de vent aux heures précédentes sont particulièrement importantes car elles capturent la tendance temporelle.")

# Chargement des données réelles
st.markdown("#### Matrices de corrélation")

st.markdown("""
Les matrices de corrélation permettent de visualiser les relations entre les différentes variables.
Une corrélation proche de 1 indique une forte relation positive, proche de -1 une forte relation négative.
""")

try:
    # Chemins des fichiers
    train_data_path = Path(__file__).parent.parent / "data" / "train_data.xlsx"
    test_data_path = Path(__file__).parent.parent.parent / "ai-wind" / "test_data.xlsx"

    # Chargement des données
    train_data = pd.read_excel(train_data_path)
    test_data = pd.read_excel(test_data_path)

    # Affichage des matrices de corrélation
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("##### Données d'entraînement")
        train_corr = train_data.corr()

        import plotly.express as px
        fig_train = px.imshow(
            train_corr,
            text_auto='.2f',
            aspect="auto",
            color_continuous_scale='RdBu_r',
            zmin=-1,
            zmax=1,
            title="Matrice de corrélation - Train"
        )
        fig_train.update_layout(height=500)
        st.plotly_chart(fig_train, use_container_width=True)

        st.caption(f"Dimensions : {train_data.shape[0]} lignes × {train_data.shape[1]} colonnes")

    with col2:
        st.markdown("##### Données de test")
        test_corr = test_data.corr()

        fig_test = px.imshow(
            test_corr,
            text_auto='.2f',
            aspect="auto",
            color_continuous_scale='RdBu_r',
            zmin=-1,
            zmax=1,
            title="Matrice de corrélation - Test"
        )
        fig_test.update_layout(height=500)
        st.plotly_chart(fig_test, use_container_width=True)

        st.caption(f"Dimensions : {test_data.shape[0]} lignes × {test_data.shape[1]} colonnes")

    # Affichage des statistiques descriptives
    with st.expander("Statistiques descriptives des données", expanded=False):
        tab1, tab2 = st.tabs(["Données d'entraînement", "Données de test"])

        with tab1:
            st.dataframe(train_data.describe(), use_container_width=True)

        with tab2:
            st.dataframe(test_data.describe(), use_container_width=True)

except Exception as e:
    st.error(f"Erreur lors du chargement des données : {e}")
    st.info("Vérifiez que les fichiers train_data.xlsx et test_data.xlsx sont présents dans les répertoires appropriés.")

st.markdown("#### Prétraitement des données")

st.markdown("""
1. **Sélection des features** : Choix des 8 variables les plus pertinentes
2. **Normalisation** : Application de MinMaxScaler (0-1) sur toutes les variables
3. **Split train/test** : Séparation chronologique (important pour les séries temporelles)
4. **Transposition** : Adaptation au format du réseau (features en lignes, samples en colonnes)
""")

st.code("""
# Normalisation avec MinMaxScaler
from sklearn.preprocessing import MinMaxScaler

scaler_x = MinMaxScaler(feature_range=(0, 1))
scaler_y = MinMaxScaler(feature_range=(0, 1))

train_x_normalized = scaler_x.fit_transform(train_x_orig)
test_x_normalized = scaler_x.transform(test_x_orig)

train_y_normalized = scaler_y.fit_transform(train_y_orig)
test_y_normalized = scaler_y.transform(test_y_orig)

# Transposition pour le modèle
train_x = train_x_normalized.T
train_y = train_y_normalized.T
""", language="python")

st.markdown("---")

# Section 3 : L'architecture du modèle
st.header("3. L'architecture du modèle")

st.markdown("""
### Réseau de neurones profond (deep neural network)

Le modèle est un **DNN développé from scratch** avec NumPy, sans utiliser de frameworks
de deep learning comme TensorFlow ou PyTorch.
""")

# Configuration optimale trouvée
layer_dims_opt = [8, 20, 10, 5, 1]

# Visualisation de l'architecture
st.subheader("Schéma du réseau de neurones")
fig_arch = plot_neural_network_architecture(layer_dims_opt)
st.plotly_chart(fig_arch, use_container_width=True)

# Tableau récapitulatif
st.subheader("Configuration des couches")

architecture_df = {
    "couche": ["input layer", "hidden layer 1", "hidden layer 2", "hidden layer 3", "output layer"],
    "nombre de neurones": [8, 20, 10, 5, 1],
    "activation": ["-", "ReLU", "ReLU", "ReLU", "linear"],
    "rôle": [
        "réception des features",
        "extraction de patterns de haut niveau",
        "raffinement des patterns",
        "synthèse finale",
        "prédiction de la vitesse du vent"
    ]
}

st.dataframe(pd.DataFrame(architecture_df), use_container_width=True, hide_index=True)

# Explication des fonctions d'activation
with st.expander("Fonctions d'activation", expanded=False):
    st.markdown("""
    ### ReLU (rectified linear unit)

    **formule** : `f(x) = max(0, x)`

    **avantages** :
    - simple et rapide à calculer
    - résout le problème du gradient qui disparaît
    - introduit de la non-linéarité

    **utilisation** : couches cachées

    ---

    ### linear (identité)

    **formule** : `f(x) = x`

    **utilisation** : couche de sortie (pour la régression)

    Permet de prédire des valeurs continues sans limitation.
    """)

    # Visualisation des fonctions d'activation
    col1, col2 = st.columns(2)

    with col1:
        x = np.linspace(-5, 5, 100)
        y_relu = np.maximum(0, x)

        import plotly.graph_objects as go
        fig_relu = go.Figure()
        fig_relu.add_trace(go.Scatter(x=x, y=y_relu, mode='lines', name='ReLU'))
        fig_relu.update_layout(title='fonction ReLU', xaxis_title='x', yaxis_title='ReLU(x)')
        st.plotly_chart(fig_relu, use_container_width=True)

    with col2:
        y_linear = x
        fig_linear = go.Figure()
        fig_linear.add_trace(go.Scatter(x=x, y=y_linear, mode='lines', name='linear'))
        fig_linear.update_layout(title='fonction linear', xaxis_title='x', yaxis_title='f(x)=x')
        st.plotly_chart(fig_linear, use_container_width=True)

# Calcul du nombre de paramètres
total_params = 0
for i in range(len(layer_dims_opt) - 1):
    W_params = layer_dims_opt[i] * layer_dims_opt[i + 1]
    b_params = layer_dims_opt[i + 1]
    total_params += W_params + b_params

st.info(f"**nombre total de paramètres** : {total_params:,}")

st.markdown("---")

# Section 4 : L'entraînement
st.header("4. L'entraînement")

st.markdown("""
### Processus d'entraînement

Le modèle est entraîné en utilisant la **descente de gradient** pour minimiser l'erreur quadratique moyenne (MSE).
""")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    #### Hyperparamètres optimaux

    Après une recherche exhaustive :

    - **learning rate** : 2.0
    - **nombre d'itérations** : 1,000
    - **optimizer** : gradient descent
    - **fonction de coût** : MSE (mean squared error)
    - **batch** : full batch (toutes les données)
    """)

with col2:
    st.markdown("""
    #### Optimisation

    Les hyperparamètres ont été optimisés en testant :

    - **learning rates** : [2, 5, 10, 20, 50]
    - **itérations** : [1, 10, 100, 200, 500, 1000, 2000, 3000, 5000]
    - **architectures** : différentes configurations de couches

    **métrique d'optimisation** : RMSE sur le jeu de test
    """)

st.markdown("#### Etapes de l'entraînement")

st.markdown("""
1. **initialisation** : initialisation He pour les poids, zéros pour les biais
2. **forward propagation** : calcul des activations couche par couche
3. **calcul du coût** : évaluation de l'erreur avec MSE
4. **backpropagation** : calcul des gradients par rapport aux paramètres
5. **mise à jour** : actualisation des paramètres avec le learning rate
6. **itération** : répétition jusqu'à convergence
""")

# Code exemple
with st.expander("code de l'entraînement", expanded=False):
    st.code("""
def L_layer_model(X, Y, layers_dims, learning_rate, num_iterations, print_cost=False):
    \"\"\"
    Implémente un réseau de neurones profond
    \"\"\"
    np.random.seed(1)
    costs = []

    # Initialisation des paramètres
    parameters = initialize_parameters_deep(layers_dims)

    # Boucle d'entraînement (gradient descent)
    for i in range(num_iterations):
        # Forward propagation
        AL, caches = L_model_forward(X, parameters)

        # Calcul du coût
        cost = compute_cost(AL, Y)

        # Backpropagation
        grads = L_model_backward(AL, Y, caches)

        # Mise à jour des paramètres
        parameters = update_parameters(parameters, grads, learning_rate)

        # Enregistrement du coût
        if i % 100 == 0:
            costs.append(cost)
            if print_cost:
                print(f"cost after iteration {i}: {cost}")

    return parameters, costs
""", language="python")

st.markdown("---")

# Résumé
st.success("""
### Résumé de la méthodologie

- **problème** : prédiction de vitesse du vent et conversion en puissance électrique
- **données** : 87K+ heures de données météorologiques avec 8 features
- **modèle** : DNN with 4 couches [8→20→10→5→1], développé from scratch
- **entraînement** : gradient descent avec learning rate = 2.0, 1000 itérations
- **performance** : RMSE = 1.64 m/s sur le jeu de test
""")

# Navigation
st.markdown("---")
col1, col2 = st.columns(2)

with col1:
    if st.button("retour à l'accueil", use_container_width=True):
        st.switch_page("pages/1_Accueil.py")

with col2:
    if st.button("voir les résultats", use_container_width=True):
        st.switch_page("pages/3_Resultats.py")
