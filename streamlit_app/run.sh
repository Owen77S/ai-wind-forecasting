#!/bin/bash

echo "========================================"
echo " Lancement de l'Application Streamlit"
echo " Prédiction de Puissance Éolienne"
echo "========================================"
echo ""

echo "Vérification de l'installation..."
python3 --version
echo ""

echo "Installation des dépendances..."
pip3 install -r requirements.txt
echo ""

echo "Lancement de l'application..."
echo "L'application sera accessible à: http://localhost:8501"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter l'application"
echo ""

streamlit run app.py
