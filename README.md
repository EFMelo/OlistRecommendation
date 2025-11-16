# Olist Recommendation Challenge

This project implements a simple recommendation system.  
It provides:

- A FastAPI endpoint to request recommendations  
- A CLI mode for running recommendations directly from the terminal  
- A full end-to-end pipeline including evaluation (precision@k, recall@k)  
- Unit tests with pytest  

---

## 📁 Project Structure

```bash
├── data/ # Olist datasets (CSV)
├── src/
│ ├── api.py # FastAPI routes
│ ├── cli.py # CLI entrypoint
│ ├── data_loader.py # Data loading and preprocessing
│ ├── evaluate.py # Evaluation metrics
│ ├── main.py # API or CLI router
│ ├── model.py # Recommendation model
│ └── run_recommendation_pipeline.py # Unified pipeline
├── tests/
│ └── test_model.py # Pytest tests
├── .gitignore
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

---

## 🚀 How to Run

### 🛠️ Setup (required only for running via terminal)

Create and activate a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
```

```sh
pip install -r requirements.txt
```

### 1️⃣ Run the API (FastAPI)

From the project root:
```sh
source .venv/bin/activate
python -m src.main
```

The API will be available at:

```bash
http://localhost:8000/docs
```

### 2️⃣ Run the CLI (Command Line Interface)

From the project root:
```sh
source .venv/bin/activate
python -m src.main --customer_id <CUSTOMER_ID> --top_k 10
```

### 3️⃣ Run using Docker Compose

Build and start the API:

```sh
docker compose up --build
```

The API will then be available at:
```bash
http://localhost:8000/docs
```

Run the CLI inside the container:
```sh
docker compose run --rm olist_api python -m src.main --customer_id <ID> --top_k 10
```

---

## 🧪 Running Tests

Run all tests with pytest from the root of the project:
```sh
pytest -q
```

---

📬 API Endpoint

POST `/api/v1/recommend_product`

Body parameters:
- `customer_id`: string
- `top_k`: integer (optional, default=10)

---

## 🧩 Modeling Overview

The recommendation model is based on a simple but effective probabilistic baseline. Instead of relying on co-purchase signals (which are extremely sparse in this dataset), the model aggregates 3 independent behavioral signals:

1. **Global Purchase Frequency**: How popular each product is across all customers.
2. **City-Level Purchase Frequency**: How commonly each product is purchased within the customer’s city, used as a regional preference proxy.
3. **Category-Level Purchase Frequency**: How frequently products are purchased within their category, used to capture affinity to similar product types.

These signals are scaled using `MinMaxScaler` into non-overlapping ranges and combined using **Fibonacci-based weights** (5 for category match, 3 for city match, 1 for global popularity).
Fibonacci numbers ensure natural proportional separation while still keeping the score interpretable.

The final recommendation score is:

```makefile
score = category_weight × category_purchase_perc + city_weight × city_purchase_perc + global_purchase_perc
```

This baseline is interpretable, fast to compute, and works well despite the limited per-customer purchase history.

---

## ⚖️ Assumptions & Tradeoffs

To keep the solution simple, reproducible, and aligned with the challenge’s expectations, the following assumptions were made:

- **Sparse co-purchase data**: Most orders contain exactly one product, making co-purchase or collaborative filtering impractical. The model therefore relies on population-level frequencies instead of per-customer personalization.
- **Customer-level history is extremely small**: With only 1 product per order, deep personalization is not feasible. City and category act as reasonable proxies for preference clustering.
- **Popularity-based baselines are strong benchmarks for marketplaces**: Especially when historical behavior is limited. The model starts simple and avoids unnecessary complexity.
- **Weighted heuristic instead of ML model**: A simple interpretable scoring function was chosen, instead of training a model, because:
  - It is transparent
  - Easy to justify
  - Requires no hyperparameters
  - Works within the limited dataset constraints
- **Focus on clarity and modularity over model complexity**: Consistent with the challenge scope (2–3 hours), priority was given to:
  - clean pipeline (run_recommendation_pipeline)
  - testability
  - CLI usability
  - Docker reproducibility

These tradeoffs balance simplicity, interpretability, and usefulness, producing a defensible baseline recommender suitable for this dataset and challenge.

---

## 📌 Summary

This project delivers:

- A simple but functional recommendation model
- A unified pipeline used by both API and CLI
- Clean architecture suitable for extension
- A minimal but valid test suite
- Dockerized API ready for execution