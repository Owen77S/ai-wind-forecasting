"""
Application Streamlit pour la prédiction de puissance éolienne
Point d'entrée principal de l'application
"""

import streamlit as st
import sys
from pathlib import Path

# Configuration de la page
st.set_page_config(
    page_title="prédiction de puissance éolienne",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé
def load_custom_css():
    """Charge les styles CSS personnalisés"""
    css = """
    <style>
    /* Style général */
    .main {
        padding-top: 2rem;
    }

    /* Titres */
    .main-title {
        text-align: center;
        color: #1E88E5;
        font-size: 3em;
        font-weight: bold;
        margin-bottom: 20px;
    }

    /* Cards de métriques */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    /* Boutons */
    .stButton > button {
        background-color: #1E88E5;
        color: white;
        border-radius: 5px;
        padding: 10px 24px;
        font-size: 16px;
        border: none;
        cursor: pointer;
        transition: all 0.3s;
    }

    .stButton > button:hover {
        background-color: #1565C0;
        transform: scale(1.05);
    }

    /* Sidebar */
    .css-1d391kg {
        background-color: #f0f2f6;
    }

    /* Info boxes */
    .info-box {
        padding: 1rem;
        border-radius: 0.5rem;
        background-color: #e3f2fd;
        border-left: 4px solid #1E88E5;
        margin: 1rem 0;
    }
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)

# Charger les styles
load_custom_css()

# Page d'accueil
st.markdown('<h1 class="main-title">Prédiction de puissance éolienne par deep learning</h1>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center; margin: 2rem 0;">
    <p style="font-size: 1.2em; color: #555;">
        Bienvenue dans cette application interactive de prédiction de puissance éolienne
        utilisant un réseau de neurones profond développé from scratch.
    </p>
</div>
""", unsafe_allow_html=True)

# Section principale
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="info-box">
        <h3>Objectif</h3>
        <p>Prédire la puissance électrique produite par une éolienne en fonction de la vitesse du vent</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="info-box">
        <h3>Technologie</h3>
        <p>Deep neural network développé from scratch avec NumPy</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="info-box">
        <h3>Données</h3>
        <p>Plus de 87 000 heures de données météorologiques</p>
    </div>
    """, unsafe_allow_html=True)

# Navigation
st.markdown("---")
st.markdown("### Navigation")

col1, col2, col3 = st.columns(3)

with col1:
    st.page_link("pages/1_Accueil.py", label="Accueil", use_container_width=True)

with col2:
    st.page_link("pages/2_Methodologie.py", label="Méthodologie", use_container_width=True)

with col3:
    st.page_link("pages/3_Resultats.py", label="Résultats", use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem 0;">
    <p>Développé avec Python, NumPy et Streamlit</p>
</div>
""", unsafe_allow_html=True)
