# 🏗️ Architecture de l'Application

## Vue d'Ensemble

Cette application Streamlit est structurée en **architecture multi-pages** avec séparation claire des responsabilités.

## 📁 Structure des Dossiers

```
streamlit_app/
│
├── 📄 app.py                       # Point d'entrée principal
├── 📋 requirements.txt             # Dépendances Python
├── 📖 README.md                    # Documentation principale
├── 🚀 QUICKSTART.md               # Guide de démarrage rapide
├── 🏗️ ARCHITECTURE.md            # Ce fichier
├── 🚫 .gitignore                  # Fichiers à ignorer par Git
│
├── 📱 pages/                       # Pages de l'application
│   ├── 1_🏠_Accueil.py            # Page d'accueil
│   ├── 2_📊_Methodologie.py       # Explication technique
│   ├── 3_📈_Resultats.py          # Visualisation performances
│   ├── 4_🎯_Prediction.py         # Interface de prédiction
│   └── 5_ℹ️_A_Propos.py          # Informations projet
│
├── 🔧 utils/                       # Modules utilitaires
│   ├── __init__.py                # Initialisation du package
│   ├── dnn_app_utils_v3.py        # Fonctions DNN (forward, backward)
│   ├── model_loader.py            # Chargement/sauvegarde modèle
│   ├── data_processing.py         # Traitement des données
│   └── visualization.py           # Fonctions de visualisation
│
├── 🧠 models/                      # Modèles entraînés
│   ├── trained_model.pkl          # Paramètres du réseau
│   ├── model_config.json          # Configuration architecture
│   └── scalers.pkl                # Scalers de normalisation
│
├── 📊 data/                        # Données
│   ├── train_data.xlsx            # Données d'entraînement
│   └── test_data.xlsx             # Données de test
│
├── 🎨 assets/                      # Ressources
│   ├── images/                    # Images (logos, bannières)
│   └── styles/                    # Feuilles de style CSS
│
├── ⚙️ config/                      # Configuration
│   └── config.yaml                # Paramètres application
│
└── 🔧 .streamlit/                  # Configuration Streamlit
    └── config.toml                # Thème et paramètres serveur
```

## 🔄 Flux de Données

### 1. Chargement des Données
```
data/train_data.xlsx
    ↓
data_processing.load_and_preprocess_data()
    ↓
Normalisation (MinMaxScaler)
    ↓
train_x_normalized, train_y_normalized
```

### 2. Chargement du Modèle
```
models/trained_model.pkl
    ↓
model_loader.load_trained_model()
    ↓
parameters (dict avec W1, b1, W2, b2, ...)
```

### 3. Prédiction
```
User Input (vitesse du vent)
    ↓
data_processing.predict_wind_speed()
    ↓
dnn_app_utils_v3.L_model_forward()
    ↓
Vitesse prédite
    ↓
wind_to_power()
    ↓
Puissance électrique (kW)
```

### 4. Visualisation
```
Données prédites + réelles
    ↓
visualization.plot_*()
    ↓
Graphiques Plotly interactifs
    ↓
Affichage dans Streamlit
```

## 🧩 Composants Principaux

### A. Pages (Frontend)

#### 1. app.py
- Point d'entrée de l'application
- Configuration globale de la page
- Styles CSS personnalisés
- Navigation vers les sous-pages

#### 2. 1_🏠_Accueil.py
- Présentation du projet
- Statistiques clés
- Fonctionnalités principales
- Navigation rapide

#### 3. 2_📊_Methodologie.py
- Explication du problème
- Courbe de puissance interactive
- Description des données
- Architecture du réseau
- Processus d'entraînement

#### 4. 3_📈_Resultats.py
- Métriques de performance (MSE, RMSE, MAE, R²)
- Courbe d'apprentissage
- Comparaison prédictions vs réel
- Analyse des erreurs
- Prédiction de puissance

#### 5. 4_🎯_Prediction.py
- 3 modes de prédiction :
  - Simple : Slider pour vitesse du vent
  - Temporelle : Sélection date/heure
  - Période : Plage de dates
- Visualisations en temps réel
- Export CSV

#### 6. 5_ℹ️_A_Propos.py
- Profil de l'auteur
- Détails du projet
- Technologies utilisées
- Timeline du développement
- Formulaire de feedback

### B. Modules Utilitaires (Backend)

#### 1. dnn_app_utils_v3.py
**Fonctions principales :**
- `initialize_parameters_deep()` : Initialisation des poids
- `L_model_forward()` : Propagation avant
- `L_model_backward()` : Rétropropagation
- `update_parameters()` : Mise à jour des paramètres
- `predict()` : Prédiction
- `compute_cost()` : Calcul du coût

#### 2. model_loader.py
**Fonctions principales :**
- `save_trained_model()` : Sauvegarde du modèle
- `load_trained_model()` : Chargement du modèle
- `save_model_config()` : Sauvegarde config
- `load_model_config()` : Chargement config
- `save_scalers()` : Sauvegarde des scalers
- `load_scalers()` : Chargement des scalers
- `get_model_info()` : Infos architecture

#### 3. data_processing.py
**Fonctions principales :**
- `wind_to_power()` : Conversion vent → puissance
- `predict_power_from_wind()` : Prédiction puissance
- `predict_wind_speed()` : Prédiction vitesse vent
- `load_and_preprocess_data()` : Chargement et preprocessing
- `compute_metrics()` : Calcul métriques performance
- `validate_wind_speed()` : Validation des inputs
- `get_wind_speed_statistics()` : Statistiques descriptives

#### 4. visualization.py
**Fonctions principales :**
- `plot_prediction_vs_real()` : Comparaison prédictions/réel
- `plot_power_curve()` : Courbe de puissance théorique
- `plot_power_comparison()` : Comparaison puissances
- `plot_error_distribution()` : Distribution des erreurs
- `plot_scatter_pred_vs_real()` : Scatter plot
- `plot_training_cost()` : Courbe d'apprentissage
- `plot_wind_distribution()` : Distribution vitesses
- `plot_neural_network_architecture()` : Schéma réseau
- `create_gauge_chart()` : Jauge de puissance

## 🔐 Sécurité et Bonnes Pratiques

### Validation des Inputs
- Vérification des plages de valeurs
- Messages d'erreur clairs
- Protection contre les injections

### Gestion des Erreurs
- Try-except pour toutes les opérations critiques
- Messages d'erreur informatifs
- Fallbacks gracieux

### Performance
- Utilisation de `@st.cache_data` pour les données
- Utilisation de `@st.cache_resource` pour les modèles
- Chargement paresseux des visualisations lourdes

## 🎨 Design et UX

### Principes de Design
- **Cohérence** : Palette de couleurs uniforme (bleu #1E88E5)
- **Clarté** : Hiérarchie visuelle claire
- **Interactivité** : Graphiques Plotly interactifs
- **Responsive** : Adaptation mobile/tablette/desktop

### Couleurs
- **Primaire** : #1E88E5 (bleu)
- **Secondaire** : #43A047 (vert)
- **Accent** : #E53935 (rouge)
- **Gradient** : #667eea → #764ba2 (violet)

### Typographie
- **Police** : Sans-serif (système)
- **Titres** : 2-3em, bold
- **Corps** : 1em, regular
- **Code** : Monospace

## 🚀 Déploiement

### Environnements

#### Local Development
```bash
streamlit run app.py
```

#### Streamlit Cloud
- Push sur GitHub
- Connexion à share.streamlit.io
- Configuration automatique

#### Docker
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

## 📊 Métriques et Analytics

### Performances Techniques
- Temps de chargement initial : < 3s
- Temps de prédiction : < 0.5s
- Utilisation mémoire : < 500 MB

### Métriques du Modèle
- RMSE : 1.64 m/s
- R² : 0.94
- MAE : 1.21 m/s
- Précision ±1m/s : 72%

## 🔮 Évolutions Futures

### Court Terme
- [ ] Ajouter plus de tests unitaires
- [ ] Améliorer la documentation
- [ ] Optimiser les performances
- [ ] Ajouter plus de graphiques

### Moyen Terme
- [ ] Intégration API météo en temps réel
- [ ] Support multi-éoliennes
- [ ] Export PDF des rapports
- [ ] Mode hors ligne

### Long Terme
- [ ] Architecture LSTM pour temporalité
- [ ] API REST pour intégrations
- [ ] Dashboard admin
- [ ] Support multilingue

## 🤝 Contribution

Pour contribuer au projet :

1. Fork le repository
2. Créer une branche feature
3. Suivre les conventions de code
4. Tester localement
5. Soumettre une Pull Request

## 📝 Conventions de Code

### Python (PEP 8)
- Indentation : 4 espaces
- Longueur ligne : 100 caractères
- Docstrings : Google style
- Type hints : Encouragés

### Commits (Conventional Commits)
- `feat:` Nouvelle fonctionnalité
- `fix:` Correction de bug
- `docs:` Documentation
- `style:` Formatage
- `refactor:` Refactoring
- `test:` Tests
- `chore:` Maintenance

## 📞 Support

- **Issues** : GitHub Issues
- **Email** : votre.email@example.com
- **Documentation** : README.md, QUICKSTART.md

---

Développé avec ❤️ en utilisant Python, NumPy et Streamlit
