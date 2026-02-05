import dash
from dash import dcc, html, Input, Output
import plotly.graph_objs as go
import pandas as pd
import numpy as np
from datetime import datetime

# Initialize the Dash app
app = dash.Dash(__name__)

# --- Layout ---
app.layout = html.Div(style={'backgroundColor': '#f4f4f9', 'padding': '20px', 'fontFamily': 'Arial'}, children=[
    html.H1("Industrial Digital Twin Dashboard", style={'textAlign': 'center', 'color': '#2c3e50'}),

    # Top Row: Health Metrics
    html.Div(className='row', style={'display': 'flex', 'justifyContent': 'space-around', 'marginBottom': '20px'},
             children=[
                 html.Div([
                     html.H3("Asset Health Score", style={'margin': '0'}),
                     html.H2(id="health-score", style={'color': '#27ae60', 'fontSize': '40px'})
                 ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 'width': '30%',
                           'textAlign': 'center', 'boxShadow': '2px 2px 10px #ccc'}),

                 html.Div([
                     html.H3("Status", style={'margin': '0'}),
                     html.H2("OPERATIONAL", style={'color': '#2980b9', 'fontSize': '40px'})
                 ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 'width': '30%',
                           'textAlign': 'center', 'boxShadow': '2px 2px 10px #ccc'}),
             ]),

    # Middle Row: Real vs Digital Twin Graph
    html.Div([
        dcc.Graph(id='live-update-graph'),
    ], style={'backgroundColor': 'white', 'padding': '10px', 'borderRadius': '10px', 'boxShadow': '2px 2px 10px #ccc',
              'marginBottom': '20px'}),

    # Bottom Row: Failure Prediction Graph
    html.Div([
        dcc.Graph(id='prediction-graph'),
    ], style={'backgroundColor': 'white', 'padding': '10px', 'borderRadius': '10px', 'boxShadow': '2px 2px 10px #ccc'}),

    # Interval component for live updates (every 1 second)
    dcc.Interval(id='interval-component', interval=1 * 1000, n_intervals=0)
])


# --- Callbacks for Interactivity ---

@app.callback(
    [Output('live-update-graph', 'figure'),
     Output('prediction-graph', 'figure'),
     Output('health-score', 'children')],
    [Input('interval-component', 'n_intervals')]
)
def update_dashboard(n):
    # 1. Simulate Data
    time_range = pd.date_range(start=datetime.now() - pd.Timedelta(seconds=60), periods=60, freq='S')

    # Digital Twin: Perfect Sine Wave
    twin_data = 50 + 10 * np.sin(np.linspace(0, 10, 60))
    # Real Asset: Digital Twin + Random Noise + Slight Drift
    noise = np.random.normal(0, 2, 60)
    real_data = twin_data + noise + (n / 10)  # n/10 simulates gradual wear

    # 2. Real vs Digital Twin Figure
    fig_comparison = go.Figure()
    fig_comparison.add_trace(
        go.Scatter(x=time_range, y=twin_data, name="Digital Twin (Baseline)", line=dict(color='#bdc3c7', dash='dash')))
    fig_comparison.add_trace(
        go.Scatter(x=time_range, y=real_data, name="Real Asset (Sensor)", line=dict(color='#e67e22', width=3)))
    fig_comparison.update_layout(title="Real-Time Performance: Real vs. Digital Twin", xaxis_title="Time",
                                 yaxis_title="Vibration (Hz)")

    # 3. Health % Calculation
    # Health drops as "Real" deviates from "Twin"
    deviation = np.abs(real_data[-1] - twin_data[-1])
    health_pct = max(0, 100 - (deviation * 5))
    health_str = f"{int(health_pct)}%"

    # 4. Failure Prediction Graph (Probability over next 24 hours)
    future_hours = np.linspace(0, 24, 24)
    # Sigmoid function to simulate rising failure probability
    fail_prob = 1 / (1 + np.exp(-(future_hours - (24 - n / 5))))

    fig_pred = go.Figure()
    fig_pred.add_trace(
        go.Scatter(x=future_hours, y=fail_prob, fill='tozeroy', name="Failure Probability", line=dict(color='#e74c3c')))
    fig_pred.update_layout(title="Failure Prediction (Next 24 Hours)", xaxis_title="Hours from Now",
                           yaxis_title="Probability of Failure", yaxis=dict(range=[0, 1]))

    return fig_comparison, fig_pred, health_str


if __name__ == '__main__':
    # Changed from app.run_server(debug=True)
    app.run(debug=True)