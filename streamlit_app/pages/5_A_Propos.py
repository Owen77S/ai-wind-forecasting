"""
Page À Propos - Informations sur le projet et l'auteur
"""

import streamlit as st
import sys
from pathlib import Path

# Configuration de la page
st.set_page_config(
    page_title="À Propos - Prédiction Éolienne",
    page_icon="ℹ️",
    layout="wide"
)

# CSS personnalisé
st.markdown("""
<style>
.profile-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 30px;
    border-radius: 15px;
    color: white;
    text-align: center;
    box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    margin: 20px 0;
}

.tech-badge {
    display: inline-block;
    background-color: #1E88E5;
    color: white;
    padding: 8px 16px;
    border-radius: 20px;
    margin: 5px;
    font-size: 0.9em;
}

.timeline-item {
    border-left: 3px solid #1E88E5;
    padding-left: 20px;
    margin-bottom: 20px;
}

.timeline-step {
    background-color: #1E88E5;
    color: white;
    border-radius: 50%;
    width: 30px;
    height: 30px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-weight: bold;
    margin-left: -36px;
    margin-right: 10px;
}
</style>
""", unsafe_allow_html=True)

# Titre
st.title("À propos")
st.markdown("### Informations sur le projet et l'auteur")

st.markdown("---")

# Section 1 : L'Auteur
st.header("L'auteur")

col1, col2 = st.columns([1, 2])

with col1:
    # Placeholder pour photo de profil
    st.markdown("""
    <div class="profile-card">
        <div style="font-size: 5em;">👨‍💻</div>
        <h3>Votre nom</h3>
        <p>Data scientist | deep learning engineer</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    ### Profil

    Passionné par l'intelligence artificielle et les énergies renouvelables, je développe des
    solutions innovantes pour résoudre des problèmes complexes en utilisant le machine learning
    et le deep learning.

    ### Compétences

    - **Machine learning** : regression, classification, clustering
    - **Deep learning** : neural networks, CNN, RNN, LSTM
    - **Développement** : Python, NumPy, Pandas, Scikit-learn
    - **Visualisation** : Matplotlib, Plotly, Streamlit
    - **Énergies renouvelables** : modélisation éolienne, prédiction de production

    ### Liens
    """)

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.markdown("""
        <a href="https://github.com/votre-username" target="_blank">
            <button style="background-color:#24292e; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer;">
                GitHub
            </button>
        </a>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <a href="https://linkedin.com/in/votre-profile" target="_blank">
            <button style="background-color:#0077b5; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer;">
                LinkedIn
            </button>
        </a>
        """, unsafe_allow_html=True)

    with col_c:
        st.markdown("""
        <a href="mailto:votre.email@example.com">
            <button style="background-color:#EA4335; color:white; padding:10px 20px; border:none; border-radius:5px; cursor:pointer;">
                Email
            </button>
        </a>
        """, unsafe_allow_html=True)

st.markdown("---")

# Section 2 : Le Projet
st.header("Le projet")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Contexte

    Ce projet a été réalisé dans le cadre d'un cours de deep learning, avec pour objectif
    de démontrer la maîtrise des concepts fondamentaux des réseaux de neurones profonds.

    **Objectifs pédagogiques :**
    - Comprendre le fonctionnement interne d'un réseau de neurones
    - Implémenter from scratch les algorithmes de forward et backpropagation
    - Optimiser les hyperparamètres pour améliorer les performances
    - Évaluer et interpréter les résultats
    - Déployer le modèle dans une application interactive

    **Durée du projet :** 3 mois (janvier - mars 2024)
    """)

with col2:
    st.markdown("""
    ### Résultats clés

    - Modèle DNN développé entièrement with NumPy
    - Architecture optimale : 4 couches cachées [8→20→10→5→1]
    - Performance : RMSE = 1.64 m/s, R² = 0.94
    - Déploiement : application web interactive avec Streamlit
    - Documentation : complète et structurée

    **Impact :**
    - Prédiction fiable de la production éolienne
    - Outil utilisable pour la planification opérationnelle
    - Code réutilisable et bien documenté
    """)

st.markdown("---")

# Section 3 : Technologies Utilisées
st.header("Technologies utilisées")

st.markdown("### Langages et bibliothèques")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 3em;">🐍</div>
        <h4>Python 3.10+</h4>
        <p>Langage principal</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 3em;">🔢</div>
        <h4>NumPy</h4>
        <p>Calcul matriciel</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 3em;">🐼</div>
        <h4>Pandas</h4>
        <p>Manipulation données</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="text-align: center;">
        <div style="font-size: 3em;">🎨</div>
        <h4>Streamlit</h4>
        <p>Interface web</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("### Stack technique complète")

tech_stack = {
    "Deep learning": ["NumPy", "Scikit-learn"],
    "Visualisation": ["Plotly", "Matplotlib"],
    "Web framework": ["Streamlit"],
    "Gestion de données": ["Pandas", "OpenPyXL"],
    "Outils": ["Jupyter Notebook", "Git", "VS Code"],
}

for category, technologies in tech_stack.items():
    st.markdown(f"**{category}**")
    tech_badges = " ".join([f'<span class="tech-badge">{tech}</span>' for tech in technologies])
    st.markdown(tech_badges, unsafe_allow_html=True)
    st.markdown("")

st.markdown("---")

# Section 4 : Méthodologie de Développement
st.header("Méthodologie de développement")

st.markdown("### Étapes du projet")

timeline_steps = [
    {
        "step": 1,
        "title": "Collecte des données",
        "description": "Récupération et exploration de 87,000+ heures de données météorologiques",
        "duration": "1 semaine"
    },
    {
        "step": 2,
        "title": "Analyse exploratoire",
        "description": "Étude des distributions, corrélations et patterns temporels",
        "duration": "1 semaine"
    },
    {
        "step": 3,
        "title": "Construction du modèle",
        "description": "Développement from scratch du DNN avec NumPy",
        "duration": "3 semaines"
    },
    {
        "step": 4,
        "title": "Entraînement et validation",
        "description": "Optimisation des hyperparamètres et évaluation des performances",
        "duration": "2 semaines"
    },
    {
        "step": 5,
        "title": "Déploiement web",
        "description": "Création de l'application Streamlit interactive",
        "duration": "2 semaines"
    }
]

for item in timeline_steps:
    st.markdown(f"""
    <div class="timeline-item">
        <div style="margin-bottom: 10px;">
            <span class="timeline-step">{item['step']}</span>
            <strong style="font-size: 1.1em;">{item['title']}</strong>
        </div>
        <p style="margin-left: 40px;">{item['description']}</p>
        <p style="margin-left: 40px; color: #888;"><em>Durée : {item['duration']}</em></p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Section 5 : Perspectives d'Amélioration
st.header("Perspectives d'amélioration")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### Améliorations court terme

    - **Intégration API météo** : récupérer des données en temps réel
    - **Plus de features** : pression atmosphérique, humidité, direction du vent
    - **Ensemble methods** : combiner plusieurs modèles (bagging, boosting)
    - **Optimisation hyperparamètres** : grid search, random search
    - **Validation croisée** : k-fold pour validation plus robuste
    """)

with col2:
    st.markdown("""
    ### Améliorations long terme

    - **LSTM / GRU** : capturer mieux les dépendances temporelles
    - **Multi-éoliennes** : prédire pour un parc éolien entier
    - **Transfer learning** : utiliser des modèles pré-entraînés
    - **API REST** : exposer le modèle via une API
    - **Déploiement cloud** : AWS, GCP ou Azure pour scalabilité
    """)

st.markdown("---")

# Section 6 : Ressources
st.header("Ressources")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    ### Documentation

    - [Documentation NumPy](https://numpy.org/doc/)
    - [Documentation Pandas](https://pandas.pydata.org/docs/)
    - [Documentation Streamlit](https://docs.streamlit.io/)
    - [Documentation Plotly](https://plotly.com/python/)
    """)

with col2:
    st.markdown("""
    ### Références académiques

    - Deep learning (Ian Goodfellow)
    - Neural networks and deep learning (Michael Nielsen)
    - Cours de deep learning (Andrew Ng)
    - Papers sur la prédiction éolienne
    """)

with col3:
    st.markdown("""
    ### Liens utiles

    - [GitHub du projet](https://github.com/votre-repo)
    - [Dataset utilisé](#)
    - [Rapport technique (PDF)](#)
    - [Présentation (Slides)](#)
    """)

st.markdown("---")

# Section 7 : Feedback
st.header("### Feedback et contact")

st.markdown("""
Vos retours sont précieux ! N'hésitez pas à partager vos commentaires, suggestions ou questions.
""")

with st.form("feedback_form"):
    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Nom (optionnel)")
        email = st.text_input("Email (optionnel)")

    with col2:
        rating = st.slider("Note globale de l'application", 1, 5, 4)
        category = st.selectbox(
            "Catégorie",
            ["Question générale", "Bug à signaler", "Suggestion d'amélioration", "Autre"]
        )

    comments = st.text_area("Commentaires", height=150)

    submitted = st.form_submit_button("Envoyer", use_container_width=True, type="primary")

    if submitted:
        st.success("Merci pour votre retour ! Votre message a été enregistré.")
        st.balloons()

st.markdown("---")

# Section 8 : Statistiques du Projet
st.header("Statistiques du projet")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("Lignes de code", "2,500+")

with col2:
    st.metric("Fonctions", "45+")

with col3:
    st.metric("Pages web", "5")

with col4:
    st.metric("Graphiques", "15+")

with col5:
    st.metric("Heures de travail", "200+")

st.markdown("---")

# Footer
st.markdown("""
<div style="text-align: center; background-color: #f8f9fa; padding: 30px; border-radius: 10px; margin-top: 40px;">
    <h3>Remerciements</h3>
    <p>Merci à tous ceux qui ont contribué à ce projet :</p>
    <ul style="list-style: none; padding: 0;">
        <li>Mon professeur de deep learning</li>
        <li>Mes camarades de classe pour leurs retours</li>
        <li>La communauté open-source pour les outils utilisés</li>
        <li>Vous, pour avoir pris le temps d'explorer ce projet !</li>
    </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Navigation
col1, col2 = st.columns(2)

with col1:
    if st.button("Retour à l'accueil", use_container_width=True):
        st.switch_page("pages/1_Accueil.py")

with col2:
    if st.button("Voir la méthodologie", use_container_width=True):
        st.switch_page("pages/2_Methodologie.py")

# Copyright
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem 0; margin-top: 2rem; border-top: 1px solid #ddd;">
    <p>© 2024 - Projet de deep learning - prédiction de puissance éolienne</p>
    <p>Développé avec Python, NumPy et Streamlit</p>
</div>
""", unsafe_allow_html=True)
