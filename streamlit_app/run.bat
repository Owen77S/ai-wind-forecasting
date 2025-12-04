@echo off
echo ========================================
echo  Lancement de l'Application Streamlit
echo  Prediction de Puissance Eolienne
echo ========================================
echo.

echo Verification de l'installation...
python --version
echo.

echo Installation des dependances...
pip install -r requirements.txt
echo.

echo Lancement de l'application...
echo L'application sera accessible a: http://localhost:8501
echo.
echo Appuyez sur Ctrl+C pour arreter l'application
echo.

streamlit run app.py

pause
