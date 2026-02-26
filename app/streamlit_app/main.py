import os
import streamlit as st
import requests
import plotly.graph_objects as go

API_URL = os.getenv('API_URL', 'http://localhost:8000')

st.set_page_config(page_title='Linear Regression Trainer', layout='centered')
st.title('🔧 Interactive Linear Regression (Streamlit + FastAPI + Docker)')

# --- Sliders / User Input ---
st.sidebar.header('Model Settings')
lr = st.sidebar.slider('Learning Rate', 0.001, 0.1, 0.01, step=0.001)
epochs = st.sidebar.slider('Epochs', 10, 1000, 100, step=10)
initial_w = st.sidebar.slider('Initial Weight (w)', -10.0, 10.0, 0.0, step=0.1)
initial_b = st.sidebar.slider('Initial Bias (b)', -10.0, 10.0, 0.0, step=0.1)
n_points = st.sidebar.slider('Number of Data Points', 10, 500, 100, step=10)

# --- Submit Button ---
if st.button('📊 Train Model'):
    with st.spinner('Training model...'):

        # Send data to FastAPI backend
        payload = {
            'learning_rate': lr,
            'epochs': epochs,
            'initial_w': initial_w,
            'initial_b': initial_b,
            'n_points': n_points
        }

        try:
            response = requests.post(f'{API_URL}/train', json=payload)

            result = response.json()

            # --- Show Metrics ---
            st.subheader('📈 Results')
            st.metric('Final Weight (w)', round(result['final_w'], 4))
            st.metric('Final Bias (b)', round(result['final_b'], 4))
            st.metric('Final MSE', round(result['mse'], 4))

            # --- Plot Prediction vs Real Data ---
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=result['x'], y=result['y_true'], mode='markers', name='True Data'))
            fig.add_trace(go.Scatter(x=result['x'], y=result['y_pred'], mode='lines', name='Predictions'))
            fig.update_layout(title='Predictions vs Ground Truth', xaxis_title='X', yaxis_title='Y')
            st.plotly_chart(fig, use_container_width=True)

        except Exception as e:
            st.error(f"Error connecting to backend: {e}")

