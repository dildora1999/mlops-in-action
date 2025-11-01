# MLOps in Action: From Jupyter to Production

**Author / Trainer:** Dildorakhon (Dora), SQB Ventures Workshop

This repository is a workshop template that demonstrates a small but complete MLOps flow:
train a model in Jupyter → expose it with FastAPI → containerize with Docker → one-click deploy to Render.

## Quick start (local)

1. Clone the repo:
```bash
git clone <your-repo-url>
cd mlops-in-action
```

2. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.\.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

3. Open and run the notebook to train the model:
```bash
jupyter notebook notebooks/train_model.ipynb
```
The notebook trains a classifier on the Iris dataset and saves `model/model.pkl`.

4. Run the API locally:
```bash
uvicorn app.main:app --reload
```
Test:
```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" \
-d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

5. Run with Docker:
```bash
docker build -t mlops-api .
docker run -p 8000:8000 mlops-api
```

## One-click deploy to Render

This repo includes `.render.yaml` so you can connect the GitHub repository to Render and deploy the service.
- Render will build the Docker image using the included `Dockerfile`.
- The service runs `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.

## Mini Challenge (15 minutes)
1. Add `/health` endpoint returning `{"status":"ok"}`.
2. Swap `RandomForestClassifier` with `LogisticRegression` in the notebook and compare accuracy.
3. Re-deploy to Render and test the new endpoint.

## Files
- `notebooks/train_model.ipynb` — Notebook to train and save the model.
- `app/main.py` — FastAPI app exposing `/` and `/predict`.
- `requirements.txt` — Python dependencies.
- `Dockerfile` — Containerization instructions.
- `.render.yaml` — Render service config for one-click deploy.
- `.gitignore` — Useful ignores.

Good luck! If you want, I can also generate slides or prepare the GitHub Actions workflow next.
