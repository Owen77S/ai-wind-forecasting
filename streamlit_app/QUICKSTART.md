# 🚀 Guide de Démarrage Rapide

## Installation en 3 Étapes

### 1. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2. Lancer l'application

**Windows :**
```bash
run.bat
```

**Linux/Mac :**
```bash
chmod +x run.sh
./run.sh
```

**Ou directement :**
```bash
streamlit run app.py
```

### 3. Ouvrir dans le navigateur

L'application s'ouvrira automatiquement à l'adresse :
```
http://localhost:8501
```

---

## 🎯 Premiers Pas

### Explorer l'Application

1. **Page d'Accueil (🏠)** : Découvrez le projet et ses statistiques clés
2. **Méthodologie (📊)** : Comprenez l'approche technique et l'architecture du modèle
3. **Résultats (📈)** : Visualisez les performances avec graphiques interactifs
4. **Prédiction (🎯)** : Testez le modèle avec vos propres valeurs
5. **À Propos (ℹ️)** : En savoir plus sur le projet et l'auteur

### Faire une Prédiction Rapide

1. Allez dans **🎯 Prédiction**
2. Sélectionnez **"Prédiction Simple"**
3. Ajustez le slider de vitesse du vent (ex: 10 m/s)
4. Cliquez sur **"Prédire"**
5. Consultez la puissance électrique prédite !

---

## 🔧 Résolution de Problèmes

### Erreur : Module not found

```bash
pip install -r requirements.txt --upgrade
```

### Port 8501 déjà utilisé

```bash
streamlit run app.py --server.port 8502
```

### Erreur d'encodage

Assurez-vous que votre terminal supporte UTF-8 :
```bash
# Windows CMD
chcp 65001

# PowerShell
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
```

---

## 📚 Ressources Utiles

- **Documentation Streamlit** : https://docs.streamlit.io/
- **Tutoriels Python** : https://docs.python.org/3/tutorial/
- **Support** : Ouvrez une issue sur GitHub

---

## 💡 Conseils

- Utilisez **Chrome** ou **Firefox** pour la meilleure expérience
- Activez le **mode développeur** de Streamlit pour le debug : `streamlit run app.py --logger.level=debug`
- Explorez les **paramètres avancés** dans la sidebar de la page Prédiction

---

Bonne exploration ! 🌬️⚡
