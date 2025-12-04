# 📘 Guide d'Installation Complet

## 🎯 Objectif

Ce guide vous accompagne pas à pas pour installer et lancer l'application web de prédiction de puissance éolienne.

---

## ✅ Prérequis

Avant de commencer, assurez-vous d'avoir :

- **Python 3.10 ou supérieur** ([Télécharger Python](https://www.python.org/downloads/))
- **pip** (installé avec Python)
- **Un navigateur web moderne** (Chrome, Firefox, Edge)
- **Connexion Internet** (pour l'installation des dépendances)

### Vérifier l'installation de Python

Ouvrez un terminal et exécutez :

```bash
python --version
# ou
python3 --version
```

Vous devriez voir : `Python 3.10.x` ou supérieur

---

## 📥 Installation

### Étape 1 : Télécharger le Projet

**Option A : Avec Git**
```bash
git clone https://github.com/votre-username/ai-wind-project.git
cd ai-wind-project/streamlit_app
```

**Option B : Sans Git**
1. Téléchargez le ZIP du projet
2. Extrayez-le
3. Naviguez dans le dossier `streamlit_app`

### Étape 2 : Créer un Environnement Virtuel (Recommandé)

**Windows :**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac :**
```bash
python3 -m venv venv
source venv/bin/activate
```

Vous devriez voir `(venv)` apparaître dans votre terminal.

### Étape 3 : Installer les Dépendances

```bash
pip install -r requirements.txt
```

Cette commande installe :
- Streamlit (framework web)
- NumPy (calcul matriciel)
- Pandas (manipulation de données)
- Plotly (visualisations interactives)
- Scikit-learn (normalisation)
- Matplotlib (graphiques)
- Et autres...

⏳ **Temps d'installation** : 2-5 minutes selon votre connexion

---

## 🚀 Lancement de l'Application

### Méthode 1 : Script de Lancement (Recommandé)

**Windows :**
```bash
run.bat
```

**Linux/Mac :**
```bash
chmod +x run.sh
./run.sh
```

### Méthode 2 : Commande Directe

```bash
streamlit run app.py
```

### Ce qui se passe :

1. Streamlit démarre un serveur local
2. L'application s'ouvre automatiquement dans votre navigateur
3. Adresse par défaut : `http://localhost:8501`

---

## 🌐 Accéder à l'Application

### Navigation Locale

Une fois lancée, l'application est accessible à :
```
http://localhost:8501
```

### Navigation Réseau Local

Pour accéder depuis un autre appareil sur le même réseau :

1. Trouvez votre adresse IP locale :
   - **Windows** : `ipconfig`
   - **Linux/Mac** : `ifconfig` ou `ip addr`

2. Lancez avec :
   ```bash
   streamlit run app.py --server.address 0.0.0.0
   ```

3. Accédez depuis l'autre appareil :
   ```
   http://VOTRE_IP:8501
   ```

---

## 🎨 Utilisation de l'Application

### Page par Page

#### 🏠 Accueil
- Vue d'ensemble du projet
- Statistiques clés
- Navigation rapide

#### 📊 Méthodologie
- Problème à résoudre
- Courbe de puissance interactive
- Architecture du réseau de neurones
- Processus d'entraînement

#### 📈 Résultats
- Métriques de performance
- Courbe d'apprentissage
- Comparaison prédictions vs réel
- Analyse des erreurs

#### 🎯 Prédiction
**3 modes disponibles :**

1. **Prédiction Simple**
   - Ajustez le slider de vitesse du vent
   - Cliquez sur "Prédire"
   - Visualisez la puissance électrique

2. **Prédiction Temporelle**
   - Sélectionnez une date et une heure
   - Obtenez la prédiction pour cette période
   - Comparez avec les valeurs réelles

3. **Prédiction sur Période**
   - Définissez une plage de dates
   - Visualisez l'évolution
   - Téléchargez les résultats en CSV

#### ℹ️ À Propos
- Profil de l'auteur
- Détails du projet
- Technologies utilisées
- Formulaire de feedback

---

## 🔧 Configuration Avancée

### Changer le Port

```bash
streamlit run app.py --server.port 8080
```

### Mode Debug

```bash
streamlit run app.py --logger.level=debug
```

### Désactiver le Watching (Auto-reload)

```bash
streamlit run app.py --server.runOnSave=false
```

### Configuration Personnalisée

Éditez `.streamlit/config.toml` pour personnaliser :
- Thème (couleurs, police)
- Paramètres serveur
- Comportement de l'UI

---

## 🐛 Résolution de Problèmes

### Problème 1 : Module not found

**Erreur :**
```
ModuleNotFoundError: No module named 'streamlit'
```

**Solution :**
```bash
pip install -r requirements.txt --upgrade
```

### Problème 2 : Port déjà utilisé

**Erreur :**
```
Port 8501 is already in use
```

**Solution :**
```bash
streamlit run app.py --server.port 8502
```

### Problème 3 : Erreur d'encodage

**Erreur :**
```
UnicodeDecodeError: 'charmap' codec can't decode...
```

**Solution (Windows CMD) :**
```bash
chcp 65001
streamlit run app.py
```

**Solution (PowerShell) :**
```powershell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
streamlit run app.py
```

### Problème 4 : Streamlit ne s'ouvre pas automatiquement

**Solution :**
Ouvrez manuellement votre navigateur et allez à `http://localhost:8501`

### Problème 5 : Erreur de permission (Linux/Mac)

**Solution :**
```bash
chmod +x run.sh
./run.sh
```

### Problème 6 : Python non reconnu

**Solution :**
Assurez-vous que Python est dans votre PATH :
- **Windows** : Réinstaller Python en cochant "Add to PATH"
- **Linux/Mac** : Utiliser `python3` au lieu de `python`

---

## 📊 Données Requises

L'application nécessite les fichiers de données suivants dans le dossier `data/` :

- `train_data.xlsx` : Données d'entraînement
- `test_data.xlsx` : Données de test

**Format attendu :**
- Colonnes : Year, Day, Hour, Temperature, Wind Speed (various times), Air Density
- Format : Excel (.xlsx) ou CSV (.csv)

---

## 🔄 Mise à Jour de l'Application

### Mettre à jour les dépendances

```bash
pip install -r requirements.txt --upgrade
```

### Mettre à jour le code

**Avec Git :**
```bash
git pull origin main
```

**Sans Git :**
Téléchargez la nouvelle version et remplacez les fichiers

---

## 🌍 Déploiement en Ligne

### Option 1 : Streamlit Cloud (Gratuit)

1. Créez un compte sur [share.streamlit.io](https://share.streamlit.io)
2. Connectez votre repository GitHub
3. Sélectionnez `streamlit_app/app.py` comme point d'entrée
4. Déployez !

### Option 2 : Heroku

```bash
# Installer Heroku CLI
heroku login
heroku create votre-app-name
git push heroku main
```

### Option 3 : Docker

```bash
# Build
docker build -t wind-prediction-app .

# Run
docker run -p 8501:8501 wind-prediction-app
```

---

## 📚 Ressources Supplémentaires

### Documentation

- **README.md** : Documentation générale
- **QUICKSTART.md** : Démarrage rapide
- **ARCHITECTURE.md** : Architecture technique
- Ce fichier : Guide d'installation détaillé

### Liens Utiles

- [Documentation Streamlit](https://docs.streamlit.io/)
- [Documentation NumPy](https://numpy.org/doc/)
- [Documentation Plotly](https://plotly.com/python/)
- [Python Documentation](https://docs.python.org/3/)

### Support

- **Issues GitHub** : Signalez les bugs
- **Email** : votre.email@example.com
- **Documentation** : Consultez les fichiers MD

---

## ✅ Checklist d'Installation

- [ ] Python 3.10+ installé
- [ ] pip fonctionnel
- [ ] Projet téléchargé
- [ ] Environnement virtuel créé (optionnel)
- [ ] Dépendances installées
- [ ] Application lancée avec succès
- [ ] Navigateur ouvert sur localhost:8501
- [ ] Toutes les pages accessibles
- [ ] Prédiction fonctionnelle

---

## 🎉 Félicitations !

Si vous êtes arrivé jusqu'ici et que tout fonctionne, félicitations ! 🎊

Vous pouvez maintenant :
- ✅ Explorer l'application
- ✅ Tester des prédictions
- ✅ Analyser les performances du modèle
- ✅ Partager l'application avec d'autres

---

## 💡 Conseils d'Utilisation

1. **Commencez par l'Accueil** pour avoir une vue d'ensemble
2. **Explorez la Méthodologie** pour comprendre l'approche
3. **Visualisez les Résultats** pour voir les performances
4. **Testez les Prédictions** pour interagir avec le modèle
5. **Consultez À Propos** pour plus d'informations

---

## 🤝 Besoin d'Aide ?

Si vous rencontrez des difficultés :

1. **Consultez la section Résolution de Problèmes** ci-dessus
2. **Vérifiez les logs** dans le terminal
3. **Recherchez l'erreur** sur Google/Stack Overflow
4. **Ouvrez une issue** sur GitHub
5. **Contactez l'auteur** par email

---

Bon développement et bonne exploration ! 🚀🌬️⚡

---

**Dernière mise à jour** : Décembre 2024
**Version** : 1.0.0
