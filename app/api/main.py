from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

app = FastAPI()

# Request model
class TrainRequest(BaseModel):
    learning_rate: float
    epochs: int
    initial_w: float
    initial_b: float
    n_points: int = 100  # Optional, default 100

# Response model
class TrainResponse(BaseModel):
    final_w: float
    final_b: float
    mse: float
    y_pred: list
    x: list
    y_true: list

# Hypothesis function
def predict(x, w, b):
    return w * x + b

# Loss function (MSE)
def compute_loss(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

# Gradient descent function
def gradient_descent(x, y, w, b, lr, epochs):
    n = len(x)
    for _ in range(epochs):
        y_pred = predict(x, w, b)
        error = y_pred - y
        dw = (2 / n) * np.dot(error, x)
        db = (2 / n) * np.sum(error)
        w -= lr * dw
        b -= lr * db
    return w, b

# POST endpoint
@app.post('/train', response_model=TrainResponse)
def train_model(request: TrainRequest):
    # Generate synthetic data
    x = np.linspace(0, 10, request.n_points)
    noise = np.random.randn(request.n_points)
    y_true = 2.5 * x + 5 + noise

    # Train model
    w, b = gradient_descent(x, y_true, request.initial_w, request.initial_b,
                            request.learning_rate, request.epochs)
    y_pred = predict(x, w, b)
    mse = compute_loss(y_true, y_pred)

    return {
        'final_w': w,
        'final_b': b,
        'mse': mse,
        'y_pred': y_pred.tolist(),
        'x': x.tolist(),
        'y_true': y_true.tolist()
    }

