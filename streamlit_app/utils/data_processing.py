"""
Module de traitement des données pour la prédiction de puissance éolienne
"""

import numpy as np
import pandas as pd
import math
from sklearn.preprocessing import MinMaxScaler
from .dnn_app_utils_v3 import L_model_forward


def wind_to_power(wind):
    """
    Convertit une vitesse de vent en puissance électrique produite par l'éolienne

    Args:
        wind (float): Vitesse du vent en m/s

    Returns:
        float: Puissance électrique en kW
    """
    rw = math.floor(wind)
    wind_to_power_dict = {
        '0': 0, '1': 0, '2': 0, '3': 1.2, '4': 7.2,
        '5': 14.5, '6': 24.7, '7': 37.9, '8': 58.7,
        '9': 74.8, '10': 85.1, '11': 90.2, '12': 94.7,
        '13': 95.3, '14': 95.1, '15': 94.2, '16': 92.9,
        '17': 91.1, '18': 88.9, '19': 87.1, '20': 84.1,
        '21': 81.3, '22': 78.6, '23': 76.1, '24': 74.3,
        '25': 71.7
    }

    if rw >= 25:
        return 71.7
    elif rw < 0:
        return 0
    else:
        min_p = wind_to_power_dict[str(rw)]
        max_p = wind_to_power_dict[str(1 + rw)]
        x = (wind - rw)
        return min_p * (1 - x) + max_p * x


def predict_power_from_wind(wind_speed, parameters):
    """
    Prédit la puissance pour une vitesse de vent donnée

    Args:
        wind_speed (float): Vitesse du vent en m/s
        parameters (dict): Paramètres du modèle entraîné

    Returns:
        float: Puissance prédite en kW
    """
    # Conversion en utilisant la courbe théorique
    power = wind_to_power(wind_speed)
    return power


def predict_wind_speed(input_features, parameters, scaler_x=None):
    """
    Prédit la vitesse du vent en utilisant le modèle de Deep Learning

    Args:
        input_features (array): Caractéristiques d'entrée normalisées
        parameters (dict): Paramètres du modèle entraîné
        scaler_x (MinMaxScaler): Scaler pour normaliser les inputs

    Returns:
        float: Vitesse du vent prédite en m/s
    """
    # Normalisation si scaler fourni
    if scaler_x is not None:
        input_features = scaler_x.transform(input_features.reshape(1, -1))

    # Reshape pour le modèle (features, samples)
    X = input_features.T if len(input_features.shape) == 2 else input_features.reshape(-1, 1)

    # Propagation avant
    AL, _ = L_model_forward(X, parameters)

    return AL[0, 0]


def predict_wind_speed_series(input_features_array, parameters, scaler_x=None):
    """
    Prédit les vitesses de vent pour une série d'inputs

    Args:
        input_features_array (array): Tableau de caractéristiques d'entrée
        parameters (dict): Paramètres du modèle
        scaler_x (MinMaxScaler): Scaler pour normaliser les inputs

    Returns:
        array: Vitesses de vent prédites
    """
    predictions = []
    for features in input_features_array:
        pred = predict_wind_speed(features, parameters, scaler_x)
        predictions.append(pred)
    return np.array(predictions)


def load_and_preprocess_data(data_path, inputs=[0, 3, 4, 5, 6, 7, 8, 10]):
    """
    Charge et prétraite les données d'entraînement

    Args:
        data_path (str): Chemin vers le fichier de données
        inputs (list): Indices des colonnes à utiliser comme features

    Returns:
        tuple: (train_x, train_y, scaler_x, scaler_y)
    """
    # Chargement des données
    input_data = pd.read_excel(data_path)
    input_data = input_data.values

    # Extraction des features et labels
    train_set_x_orig = input_data[:, inputs]
    train_set_y_orig = input_data[:, -1:]

    # Normalisation
    scaler_x = MinMaxScaler(feature_range=(0, 1))
    scaler_y = MinMaxScaler(feature_range=(0, 1))

    train_set_x_normalized = scaler_x.fit_transform(train_set_x_orig)
    train_set_y_normalized = scaler_y.fit_transform(train_set_y_orig)

    # Transposition pour le modèle
    train_set_x_normalized = train_set_x_normalized.T
    train_set_y_normalized = train_set_y_normalized.T

    return train_set_x_normalized, train_set_y_normalized, scaler_x, scaler_y


def compute_metrics(y_pred, y_true):
    """
    Calcule les métriques de performance du modèle

    Args:
        y_pred (array): Valeurs prédites
        y_true (array): Valeurs réelles

    Returns:
        dict: Dictionnaire contenant les métriques
    """
    # MSE
    mse = np.mean((y_true - y_pred) ** 2)

    # RMSE
    rmse = np.sqrt(mse)

    # MAE
    mae = np.mean(np.abs(y_true - y_pred))

    # R²
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0

    # MAPE
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100 if np.all(y_true != 0) else 0

    return {
        'mse': mse,
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'mape': mape
    }


def validate_wind_speed(wind_speed):
    """
    Valide la vitesse du vent entrée par l'utilisateur

    Args:
        wind_speed (float): Vitesse du vent en m/s

    Returns:
        tuple: (is_valid, error_message)
    """
    if wind_speed < 0:
        return False, "❌ La vitesse du vent ne peut pas être négative."
    elif wind_speed > 50:
        return False, "⚠️ Vitesse du vent anormalement élevée (>50 m/s). Vérifiez la valeur."
    elif wind_speed > 30:
        return True, "⚠️ Attention : vitesse élevée, la prédiction peut être moins précise."
    else:
        return True, None


def get_wind_speed_statistics(wind_speeds):
    """
    Calcule les statistiques descriptives des vitesses de vent

    Args:
        wind_speeds (array): Tableau de vitesses de vent

    Returns:
        dict: Statistiques descriptives
    """
    return {
        'min': np.min(wind_speeds),
        'max': np.max(wind_speeds),
        'mean': np.mean(wind_speeds),
        'median': np.median(wind_speeds),
        'std': np.std(wind_speeds),
        'q25': np.percentile(wind_speeds, 25),
        'q75': np.percentile(wind_speeds, 75)
    }


def compute_moving_average(data, window):
    """
    Calcule la moyenne glissante avec fenêtre centrée

    Args:
        data (array): données d'entrée
        window (int): taille de demi-fenêtre (dt)
                     window=1 => moyenne sur 3 points (t-1, t, t+1)
                     window=2 => moyenne sur 5 points (t-2, t-1, t, t+1, t+2)

    Returns:
        array: moyenne glissante
    """
    ma = np.zeros_like(data)
    for i in range(len(data)):
        start = max(0, i - window)
        end = min(len(data), i + window + 1)
        ma[i] = np.mean(data[start:end])
    return ma
