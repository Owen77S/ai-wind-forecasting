# 🌬️ Prédiction de Puissance Éolienne par Deep Learning

Application web interactive pour prédire la puissance électrique produite par une éolienne en utilisant un réseau de neurones profond développé from scratch.

## 📋 Description

Ce projet présente un modèle de Deep Learning capable de prédire la vitesse du vent (et donc la puissance électrique) en utilisant des données météorologiques historiques. Le modèle est un **Deep Neural Network (DNN)** développé entièrement avec NumPy, sans frameworks de deep learning.

### 🎯 Fonctionnalités

- **Page d'Accueil** : Présentation du projet et statistiques clés
- **Méthodologie** : Explication détaillée de l'approche technique
- **Résultats** : Visualisation des performances avec métriques et graphiques
- **Prédiction Interactive** : Interface pour tester le modèle en temps réel
- **À Propos** : Informations sur le projet et l'auteur

## 🚀 Installation

### Prérequis

- Python 3.10 ou supérieur
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/ai-wind-project.git
cd ai-wind-project/streamlit_app
```

2. **Créer un environnement virtuel** (recommandé)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

## 🏃 Lancement de l'Application

### En local

```bash
streamlit run app.py
```

L'application sera accessible à l'adresse : `http://localhost:8501`

### Avec options

```bash
# Spécifier un port différent
streamlit run app.py --server.port 8080

# Mode headless (pour serveur)
streamlit run app.py --server.headless true
```

## 📁 Structure du Projet

```
streamlit_app/
│
├── app.py                      # Point d'entrée principal
├── requirements.txt            # Dépendances Python
├── README.md                   # Documentation
│
├── pages/                      # Pages Streamlit
│   ├── 1_🏠_Accueil.py
│   ├── 2_📊_Methodologie.py
│   ├── 3_📈_Resultats.py
│   ├── 4_🎯_Prediction.py
│   └── 5_ℹ️_A_Propos.py
│
├── utils/                      # Modules utilitaires
│   ├── __init__.py
│   ├── dnn_app_utils_v3.py    # Fonctions DNN
│   ├── model_loader.py        # Chargement modèle
│   ├── data_processing.py     # Traitement données
│   └── visualization.py       # Visualisations
│
├── models/                     # Modèles entraînés
│   ├── trained_model.pkl      # Paramètres du modèle
│   ├── model_config.json      # Configuration
│   └── scalers.pkl            # Scalers de normalisation
│
├── data/                      # Données
│   ├── train_data.xlsx        # Données d'entraînement
│   └── test_data.xlsx         # Données de test
│
├── assets/                    # Ressources
│   ├── images/
│   └── styles/
│
└── .streamlit/                # Configuration Streamlit
    └── config.toml
```

## 🛠️ Technologies Utilisées

- **Python 3.10+** : Langage principal
- **NumPy** : Calcul matriciel et implémentation du DNN
- **Pandas** : Manipulation et analyse de données
- **Streamlit** : Framework pour l'interface web
- **Plotly** : Visualisations interactives
- **Scikit-learn** : Normalisation des données
- **Matplotlib** : Graphiques complémentaires

## 📊 Données

Le modèle est entraîné sur des données météorologiques horaires comprenant :

- **87,672 heures** de données d'entraînement
- **8,758 heures** de données de test
- **8 features** d'entrée :
  - Year, Day, Hour
  - Air Temperature (°C)
  - Wind Speed 3h ago, 2h ago, 1h ago (m/s)
  - Air Density

## 🧠 Modèle

### Architecture

- **Type** : Deep Neural Network (DNN)
- **Structure** : [8 → 20 → 10 → 5 → 1]
- **Activations** : ReLU (couches cachées), Linear (sortie)
- **Optimizer** : Gradient Descent
- **Learning Rate** : 2.0
- **Iterations** : 1,000

### Performances

- **RMSE** : 1.64 m/s
- **R² Score** : 0.94
- **MAE** : 1.21 m/s

## 🌐 Déploiement

### Streamlit Cloud

1. Pousser le code sur GitHub
2. Connectez-vous à [share.streamlit.io](https://share.streamlit.io)
3. Créer une nouvelle app en sélectionnant le repository
4. L'application sera déployée automatiquement

### Heroku

```bash
# Créer l'application
heroku create nom-de-votre-app

# Déployer
git push heroku main

# Ouvrir l'application
heroku open
```

### Docker

```bash
# Build l'image
docker build -t wind-prediction-app .

# Lancer le conteneur
docker run -p 8501:8501 wind-prediction-app
```

## 📝 Utilisation

### Prédiction Simple

1. Accédez à la page "🎯 Prédiction"
2. Sélectionnez "Prédiction Simple"
3. Ajustez le slider de vitesse du vent
4. Cliquez sur "Prédire"
5. Consultez la puissance prédite

### Prédiction Temporelle

1. Sélectionnez "Prédiction Temporelle"
2. Choisissez une date et une heure
3. Obtenez la prédiction pour cette période spécifique

### Prédiction sur Période

1. Sélectionnez "Prédiction sur Période"
2. Définissez une plage de dates
3. Visualisez l'évolution des prédictions
4. Téléchargez les résultats en CSV

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créez une branche pour votre feature (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👤 Auteur

**Votre Nom**

- GitHub: [@votre-username](https://github.com/votre-username)
- LinkedIn: [Votre Profile](https://linkedin.com/in/votre-profile)
- Email: votre.email@example.com

## 🙏 Remerciements

- Mon professeur de Deep Learning
- La communauté Streamlit
- Tous les contributeurs de NumPy et Pandas
- Vous, pour avoir exploré ce projet !

## 📞 Support

Pour toute question ou problème :

- Ouvrir une [issue](https://github.com/votre-username/ai-wind-project/issues)
- Contacter l'auteur par email
- Consulter la documentation dans l'application

---

Développé avec ❤️ en utilisant Python, NumPy et Streamlit
