# 🔧 Linear Regression Trainer

> **⚠️ Work in Progress** — This project is still under development. New features and improvements are coming!

An interactive web app to train a linear regression model from scratch using gradient descent. No scikit-learn — just NumPy and the math behind it.

![App demo](demo.gif)

---

## 🎯 What Does This App Do?

You have dots on a graph. Linear regression finds the **best straight line** that fits them.

This app lets you:

1. **Generate synthetic data** — Creates points that roughly follow a line (with random noise).
2. **Train a model** — Uses **gradient descent** to learn the line's slope (`w`) and intercept (`b`).
3. **Visualize the result** — See the learned line vs. the data, plus MSE.

Tweak sliders and watch how they affect training — great for understanding how optimization works.

---

## 🧠 How It Works

```
┌─────────────────────┐         HTTP POST          ┌─────────────────────┐
│   Streamlit (UI)    │  ───────────────────────►  │   FastAPI (Backend) │
│   Sliders + Plots   │   /train with parameters   │   Gradient descent  │
│   Port 8501         │  ◄───────────────────────  │   Port 8000         │
└─────────────────────┘   Returns w, b, MSE, data  └─────────────────────┘
```

- **Streamlit (frontend):** Sliders, button, plots. Sends your choices to the backend.
- **FastAPI (backend):** Generates data, runs gradient descent, returns learned weights.
- **Gradient descent:** Iteratively updates `w` and `b` by moving in the direction that reduces the loss (MSE).
- **MSE (Mean Squared Error):** Average of squared differences between predictions and true values — lower is better.

---

## 📚 Brief Concept Notes

| Concept | Brief |
|---------|-------|
| **FastAPI** | Python framework for building APIs — lets your code talk to apps, dashboards, or other services. |
| **Streamlit** | Turns Python scripts into web apps quickly — sliders, plots, buttons with minimal code. |
| **Gradient descent** | Optimization algorithm: take small steps in the direction that reduces the loss until you reach a (hopefully) good solution. |
| **Linear regression** | Fits a line $\hat{y} = w \cdot x + b$ by finding the best `w` and `b` that minimize prediction error. |

---

## 📦 What You Need

| Requirement | Why |
|-------------|-----|
| **Docker Desktop** | Runs both app and API in containers. [Download](https://www.docker.com/products/docker-desktop/) |
| **OR** Python 3.11+ | For running without Docker |

---

## 🚀 How to Run

### Option A: Docker (Recommended)

1. Install **Docker Desktop** and ensure it's running.

2. Open a terminal in the project folder:
   ```bash
   cd path/to/linear_regression_app
   ```

3. Start everything:
   ```bash
   docker-compose up --build
   ```
   Wait until you see `Uvicorn running` and `You can now view your Streamlit app`.

4. Open **http://localhost:8501** in your browser.

5. To stop: `Ctrl+C` or `docker-compose down`.

---

### Option B: Without Docker

1. Create and activate a venv:
   ```bash
   python -m venv venv
   .\venv\Scripts\Activate.ps1   # Windows
   source venv/bin/activate       # Mac/Linux
   ```

2. Install deps:
   ```bash
   pip install -r requirements.txt
   ```

3. Terminal 1 — backend:
   ```bash
   uvicorn app.api.main:app --reload --port 8000
   ```

4. Terminal 2 — frontend:
   ```bash
   streamlit run app/streamlit_app/main.py
   ```

5. Open **http://localhost:8501**.

---

## 🖥️ Using the App

- **Learning rate** — Step size for updates (too high → unstable, too low → slow).
- **Epochs** — Number of training iterations.
- **Initial w, b** — Starting guesses before training.
- **Data points** — How many synthetic points to generate.

Click **"📊 Train Model"** to see final `w`, `b`, MSE, and the fit plot.

---

## 📂 Project Structure

```
linear_regression_app/
├── app/
│   ├── api/main.py           # FastAPI + gradient descent
│   └── streamlit_app/main.py # Streamlit UI
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 🔗 Links (When Running)

| URL | What |
|-----|------|
| **http://localhost:8501** | Main app |
| **http://localhost:8000/docs** | FastAPI Swagger — test `/train` |

---

## 🛠️ Tech Stack

Streamlit · FastAPI · NumPy · Plotly · Docker

---

**Status:** 🚧 *Still working on this — more to come!*


## License

MIT — see [LICENSE](LICENSE).