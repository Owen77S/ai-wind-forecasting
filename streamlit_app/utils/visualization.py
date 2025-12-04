"""
Module de visualisation pour l'application de prédiction de puissance éolienne
"""

import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import matplotlib.pyplot as plt
from .data_processing import wind_to_power


def plot_prediction_vs_real(predictions, real_values, x_axis=None, title="Comparaison Prédictions vs Valeurs Réelles"):
    """
    Crée un graphique comparant prédictions et valeurs réelles

    Args:
        predictions (array): Valeurs prédites
        real_values (array): Valeurs réelles
        x_axis (array): Axe des abscisses (heures/dates)
        title (str): Titre du graphique

    Returns:
        plotly.graph_objects.Figure: Graphique interactif
    """
    if x_axis is None:
        x_axis = np.arange(len(predictions))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x_axis,
        y=predictions.flatten() if hasattr(predictions, 'flatten') else predictions,
        mode='lines',
        name='Prédiction',
        line=dict(color='#1E88E5', width=2)
    ))

    fig.add_trace(go.Scatter(
        x=x_axis,
        y=real_values.flatten() if hasattr(real_values, 'flatten') else real_values,
        mode='lines',
        name='Valeur réelle',
        line=dict(color='#E53935', width=2, dash='dash')
    ))

    fig.update_layout(
        title=title,
        xaxis_title='Temps (heures)',
        yaxis_title='Vitesse du vent (m/s)',
        hovermode='x unified',
        template='plotly_white',
        height=500,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )

    return fig


def plot_power_curve(wind_range=(0, 25, 100), highlight_wind=None):
    """
    Affiche la courbe de puissance théorique d'une éolienne

    Args:
        wind_range (tuple): (min, max, nombre de points)
        highlight_wind (float): vitesse du vent à mettre en évidence avec une ligne verticale

    Returns:
        plotly.graph_objects.Figure: courbe de puissance
    """
    wind_speeds = np.linspace(wind_range[0], wind_range[1], wind_range[2])
    powers = [wind_to_power(ws) for ws in wind_speeds]

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=wind_speeds,
        y=powers,
        mode='lines',
        fill='tozeroy',
        name='courbe de puissance',
        line=dict(color='#43A047', width=3),
        fillcolor='rgba(67, 160, 71, 0.2)'
    ))

    # Ligne verticale pour la position du slider
    if highlight_wind is not None:
        highlight_power = wind_to_power(highlight_wind)
        fig.add_vline(
            x=highlight_wind,
            line_dash="dash",
            line_color="red",
            line_width=2,
            annotation_text=f"{highlight_wind:.1f} m/s",
            annotation_position="top"
        )
        # Point sur la courbe
        fig.add_trace(go.Scatter(
            x=[highlight_wind],
            y=[highlight_power],
            mode='markers',
            marker=dict(size=12, color='red', symbol='circle'),
            name='position actuelle',
            showlegend=False
        ))

    # Zones de fonctionnement
    fig.add_vrect(x0=0, x1=3, fillcolor="gray", opacity=0.1,
                  annotation_text="arrêt", annotation_position="top left")
    fig.add_vrect(x0=3, x1=12, fillcolor="green", opacity=0.1,
                  annotation_text="montée en puissance", annotation_position="top left")
    fig.add_vrect(x0=12, x1=25, fillcolor="blue", opacity=0.1,
                  annotation_text="puissance nominale", annotation_position="top left")

    fig.update_layout(
        title='courbe de puissance théorique de l\'éolienne',
        xaxis_title='vitesse du vent (m/s)',
        yaxis_title='puissance (kW)',
        template='plotly_white',
        height=500,
        showlegend=False
    )

    return fig


def plot_power_comparison(wind_speeds, pred_powers, real_powers, x_axis=None):
    """
    Compare les puissances prédites et réelles

    Args:
        wind_speeds (array): Vitesses de vent
        pred_powers (array): Puissances prédites
        real_powers (array): Puissances réelles
        x_axis (array): Axe des abscisses

    Returns:
        plotly.graph_objects.Figure: Graphique de comparaison
    """
    if x_axis is None:
        x_axis = np.arange(len(pred_powers))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=x_axis,
        y=pred_powers,
        mode='lines',
        name='Puissance prédite',
        line=dict(color='#1E88E5', width=2)
    ))

    fig.add_trace(go.Scatter(
        x=x_axis,
        y=real_powers,
        mode='lines',
        name='Puissance réelle',
        line=dict(color='#E53935', width=2, dash='dash')
    ))

    fig.update_layout(
        title='Prédiction de la Puissance de la Turbine (kW)',
        xaxis_title='Heures',
        yaxis_title='Puissance (kW)',
        hovermode='x unified',
        template='plotly_white',
        height=500
    )

    return fig


def plot_error_distribution(errors):
    """
    Affiche la distribution des erreurs de prédiction

    Args:
        errors (array): Erreurs de prédiction

    Returns:
        plotly.graph_objects.Figure: Histogramme des erreurs
    """
    fig = go.Figure()

    fig.add_trace(go.Histogram(
        x=errors.flatten() if hasattr(errors, 'flatten') else errors,
        nbinsx=50,
        name='Distribution des erreurs',
        marker_color='#1E88E5',
        opacity=0.7
    ))

    fig.update_layout(
        title='Distribution des Erreurs de Prédiction',
        xaxis_title='Erreur (m/s)',
        yaxis_title='Fréquence',
        template='plotly_white',
        height=400
    )

    return fig


def plot_scatter_pred_vs_real(predictions, real_values):
    """
    Crée un scatter plot comparant prédictions et valeurs réelles

    Args:
        predictions (array): Valeurs prédites
        real_values (array): Valeurs réelles

    Returns:
        plotly.graph_objects.Figure: Scatter plot
    """
    fig = go.Figure()

    # Points de données
    fig.add_trace(go.Scatter(
        x=real_values.flatten() if hasattr(real_values, 'flatten') else real_values,
        y=predictions.flatten() if hasattr(predictions, 'flatten') else predictions,
        mode='markers',
        name='Prédictions',
        marker=dict(
            color='#1E88E5',
            size=5,
            opacity=0.5
        )
    ))

    # Ligne y=x (prédiction parfaite)
    min_val = min(np.min(real_values), np.min(predictions))
    max_val = max(np.max(real_values), np.max(predictions))
    fig.add_trace(go.Scatter(
        x=[min_val, max_val],
        y=[min_val, max_val],
        mode='lines',
        name='Prédiction parfaite (y=x)',
        line=dict(color='red', width=2, dash='dash')
    ))

    fig.update_layout(
        title='Valeurs Prédites vs Valeurs Réelles',
        xaxis_title='Valeurs Réelles (m/s)',
        yaxis_title='Valeurs Prédites (m/s)',
        template='plotly_white',
        height=500
    )

    return fig


def plot_training_cost(costs, iterations=None):
    """
    Affiche l'évolution du coût pendant l'entraînement

    Args:
        costs (list): Liste des coûts par itération
        iterations (list): Liste des numéros d'itération

    Returns:
        plotly.graph_objects.Figure: Courbe d'apprentissage
    """
    if iterations is None:
        iterations = list(range(0, len(costs) * 100, 100))

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=iterations,
        y=costs,
        mode='lines+markers',
        name='Coût',
        line=dict(color='#E53935', width=2),
        marker=dict(size=6)
    ))

    fig.update_layout(
        title='Courbe d\'Apprentissage : Évolution du Coût',
        xaxis_title='Nombre d\'itérations',
        yaxis_title='Coût (MSE)',
        template='plotly_white',
        height=400
    )

    return fig


def plot_wind_distribution(wind_speeds, bins=30):
    """
    Affiche la distribution des vitesses de vent

    Args:
        wind_speeds (array): Vitesses de vent
        bins (int): Nombre de bins pour l'histogramme

    Returns:
        plotly.graph_objects.Figure: Histogramme
    """
    fig = go.Figure()

    fig.add_trace(go.Histogram(
        x=wind_speeds.flatten() if hasattr(wind_speeds, 'flatten') else wind_speeds,
        nbinsx=bins,
        name='Distribution des vitesses',
        marker_color='#43A047',
        opacity=0.7
    ))

    fig.update_layout(
        title='Distribution des Vitesses de Vent',
        xaxis_title='Vitesse du vent (m/s)',
        yaxis_title='Fréquence',
        template='plotly_white',
        height=400
    )

    return fig


def plot_neural_network_architecture(layer_dims):
    """
    Crée une visualisation de l'architecture du réseau de neurones

    Args:
        layer_dims (list): Dimensions de chaque couche

    Returns:
        plotly.graph_objects.Figure: Schéma du réseau
    """
    fig = go.Figure()

    # Configuration
    max_neurons_display = 10
    layer_spacing = 2
    neuron_spacing = 0.5

    # Positions des couches
    layer_positions = []
    for i, layer_size in enumerate(layer_dims):
        x = i * layer_spacing
        neurons_to_display = min(layer_size, max_neurons_display)
        y_positions = np.linspace(0, neurons_to_display * neuron_spacing, neurons_to_display)
        layer_positions.append([(x, y) for y in y_positions])

    # Dessiner les connexions
    for i in range(len(layer_positions) - 1):
        for neuron1 in layer_positions[i]:
            for neuron2 in layer_positions[i + 1]:
                fig.add_trace(go.Scatter(
                    x=[neuron1[0], neuron2[0]],
                    y=[neuron1[1], neuron2[1]],
                    mode='lines',
                    line=dict(color='lightgray', width=0.5),
                    showlegend=False,
                    hoverinfo='skip'
                ))

    # Dessiner les neurones
    layer_names = ['Input'] + [f'Hidden {i}' for i in range(1, len(layer_dims) - 1)] + ['Output']
    for i, (layer, name) in enumerate(zip(layer_positions, layer_names)):
        x_coords = [pos[0] for pos in layer]
        y_coords = [pos[1] for pos in layer]

        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers+text',
            marker=dict(size=20, color='#1E88E5'),
            text=[name] * len(layer) if i == 0 or i == len(layer_positions) - 1 else [''] * len(layer),
            textposition='top center',
            name=f'{name} ({layer_dims[i]} neurons)',
            hovertemplate=f'<b>{name}</b><br>Neurons: {layer_dims[i]}<extra></extra>'
        ))

    fig.update_layout(
        title='Architecture du Réseau de Neurones',
        showlegend=True,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        template='plotly_white',
        height=400,
        hovermode='closest'
    )

    return fig


def create_gauge_chart(value, max_value=100, title="Puissance"):
    """
    Crée un graphique de jauge

    Args:
        value (float): Valeur actuelle
        max_value (float): Valeur maximale
        title (str): Titre de la jauge

    Returns:
        plotly.graph_objects.Figure: Jauge
    """
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title},
        delta={'reference': max_value * 0.8},
        gauge={
            'axis': {'range': [None, max_value]},
            'bar': {'color': "#1E88E5"},
            'steps': [
                {'range': [0, max_value * 0.3], 'color': "lightgray"},
                {'range': [max_value * 0.3, max_value * 0.7], 'color': "gray"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': max_value * 0.9
            }
        }
    ))

    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=40, b=20)
    )

    return fig


def plot_power_with_moving_averages(wind_speeds, powers, x_axis=None):
    """
    Affiche la puissance calculée avec moyennes glissantes dt=1 et dt=2

    Args:
        wind_speeds (array): vitesses du vent
        powers (array): puissances calculées
        x_axis (array): axe des abscisses

    Returns:
        plotly.graph_objects.Figure: graphique avec moyennes glissantes
    """
    if x_axis is None:
        x_axis = np.arange(len(powers))

    # Calcul des moyennes glissantes
    def moving_average(data, window):
        """Calcule la moyenne glissante avec fenêtre centrée"""
        ma = np.zeros_like(data)
        for i in range(len(data)):
            start = max(0, i - window)
            end = min(len(data), i + window + 1)
            ma[i] = np.mean(data[start:end])
        return ma

    ma_1 = moving_average(powers, 1)  # dt=1: moyenne sur 3 points (t-1, t, t+1)
    ma_2 = moving_average(powers, 2)  # dt=2: moyenne sur 5 points (t-2, t-1, t, t+1, t+2)

    fig = go.Figure()

    # Puissance calculée
    fig.add_trace(go.Scatter(
        x=x_axis,
        y=powers,
        mode='lines',
        name='puissance calculée',
        line=dict(color='#1E88E5', width=1.5, dash='dot'),
        opacity=0.6
    ))

    # Moyenne glissante dt=1
    fig.add_trace(go.Scatter(
        x=x_axis,
        y=ma_1,
        mode='lines',
        name='mg_1(t) - moyenne glissante dt=1',
        line=dict(color='#43A047', width=2)
    ))

    # Moyenne glissante dt=2
    fig.add_trace(go.Scatter(
        x=x_axis,
        y=ma_2,
        mode='lines',
        name='mg_2(t) - moyenne glissante dt=2',
        line=dict(color='#E53935', width=2.5)
    ))

    fig.update_layout(
        title='puissance avec moyennes glissantes',
        xaxis_title='temps (heures)',
        yaxis_title='puissance (kW)',
        hovermode='x unified',
        template='plotly_white',
        height=500,
        legend=dict(
            yanchor="top",
            y=0.99,
            xanchor="left",
            x=0.01
        )
    )

    return fig
