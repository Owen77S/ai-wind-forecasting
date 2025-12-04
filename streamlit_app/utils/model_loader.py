"""
Module de chargement et gestion du modèle
"""

import pickle
import json
import numpy as np
from pathlib import Path


def save_trained_model(parameters, model_path='models/trained_model.pkl'):
    """
    Sauvegarde le modèle entraîné dans un fichier pickle

    Args:
        parameters (dict): Paramètres du réseau de neurones
        model_path (str): Chemin où sauvegarder le modèle
    """
    Path(model_path).parent.mkdir(parents=True, exist_ok=True)
    with open(model_path, 'wb') as f:
        pickle.dump(parameters, f)
    print(f"✅ Modèle sauvegardé dans {model_path}")


def load_trained_model(model_path='models/trained_model.pkl'):
    """
    Charge le modèle entraîné depuis un fichier pickle

    Args:
        model_path (str): Chemin vers le fichier du modèle

    Returns:
        dict: Paramètres du réseau de neurones
    """
    try:
        with open(model_path, 'rb') as f:
            parameters = pickle.load(f)
        return parameters
    except FileNotFoundError:
        print(f"❌ Erreur : Le fichier {model_path} n'existe pas")
        return None
    except Exception as e:
        print(f"❌ Erreur lors du chargement du modèle : {e}")
        return None


def save_model_config(config, config_path='models/model_config.json'):
    """
    Sauvegarde la configuration du modèle

    Args:
        config (dict): Configuration du modèle
        config_path (str): Chemin où sauvegarder la configuration
    """
    Path(config_path).parent.mkdir(parents=True, exist_ok=True)
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)
    print(f"✅ Configuration sauvegardée dans {config_path}")


def load_model_config(config_path='models/model_config.json'):
    """
    Charge la configuration du modèle

    Args:
        config_path (str): Chemin vers le fichier de configuration

    Returns:
        dict: Configuration du modèle
    """
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        print(f"⚠️ Avertissement : Le fichier {config_path} n'existe pas")
        # Retourner une configuration par défaut
        return {
            "architecture": {
                "layer_dims": [8, 20, 10, 5, 1],
                "activations": ["relu", "relu", "relu", "linear"]
            },
            "training": {
                "learning_rate": 2.0,
                "num_iterations": 1000,
                "optimizer": "gradient_descent"
            },
            "performance": {
                "train_cost": 0.0,
                "test_cost": 0.0,
                "rmse": 0.0,
                "r2_score": 0.0
            }
        }
    except Exception as e:
        print(f"❌ Erreur lors du chargement de la configuration : {e}")
        return None


def save_scalers(scaler_x, scaler_y, scaler_path='models/scalers.pkl'):
    """
    Sauvegarde les scalers de normalisation

    Args:
        scaler_x: Scaler pour les features
        scaler_y: Scaler pour les labels
        scaler_path (str): Chemin où sauvegarder les scalers
    """
    Path(scaler_path).parent.mkdir(parents=True, exist_ok=True)
    scalers = {'scaler_x': scaler_x, 'scaler_y': scaler_y}
    with open(scaler_path, 'wb') as f:
        pickle.dump(scalers, f)
    print(f"✅ Scalers sauvegardés dans {scaler_path}")


def load_scalers(scaler_path='models/scalers.pkl'):
    """
    Charge les scalers de normalisation

    Args:
        scaler_path (str): Chemin vers le fichier des scalers

    Returns:
        tuple: (scaler_x, scaler_y)
    """
    try:
        with open(scaler_path, 'rb') as f:
            scalers = pickle.load(f)
        return scalers['scaler_x'], scalers['scaler_y']
    except FileNotFoundError:
        print(f"⚠️ Avertissement : Le fichier {scaler_path} n'existe pas")
        return None, None
    except Exception as e:
        print(f"❌ Erreur lors du chargement des scalers : {e}")
        return None, None


def get_model_info(parameters):
    """
    Extrait les informations sur l'architecture du modèle

    Args:
        parameters (dict): Paramètres du modèle

    Returns:
        dict: Informations sur le modèle
    """
    if parameters is None:
        return None

    # Nombre de couches
    num_layers = len(parameters) // 2

    # Dimensions de chaque couche
    layer_dims = []
    for l in range(1, num_layers + 1):
        W = parameters[f'W{l}']
        layer_dims.append(W.shape[0])

    # Taille de l'input (dernière dimension de W1)
    input_size = parameters['W1'].shape[1]
    layer_dims.insert(0, input_size)

    # Nombre total de paramètres
    total_params = 0
    for l in range(1, num_layers + 1):
        W = parameters[f'W{l}']
        b = parameters[f'b{l}']
        total_params += W.size + b.size

    return {
        'num_layers': num_layers,
        'layer_dims': layer_dims,
        'input_size': input_size,
        'output_size': layer_dims[-1],
        'total_params': total_params
    }


def create_default_model_config(layer_dims, learning_rate, num_iterations, performance_metrics):
    """
    Crée une configuration de modèle par défaut

    Args:
        layer_dims (list): Dimensions des couches
        learning_rate (float): Taux d'apprentissage
        num_iterations (int): Nombre d'itérations
        performance_metrics (dict): Métriques de performance

    Returns:
        dict: Configuration du modèle
    """
    config = {
        "architecture": {
            "layer_dims": layer_dims,
            "activations": ["relu"] * (len(layer_dims) - 2) + ["linear"]
        },
        "training": {
            "learning_rate": learning_rate,
            "num_iterations": num_iterations,
            "optimizer": "gradient_descent"
        },
        "performance": performance_metrics,
        "features": {
            "indices": [0, 3, 4, 5, 6, 7, 8, 10],
            "names": [
                "Year",
                "Day",
                "Hour",
                "Air Temperature (°C)",
                "Wind Speed 3h ago (m/s)",
                "Wind Speed 2h ago (m/s)",
                "Wind Speed 1h ago (m/s)",
                "Air Density"
            ]
        }
    }
    return config
