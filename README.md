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

## 📌 Summary

This project delivers:

- A simple but functional recommendation model
- A unified pipeline used by both API and CLI
- Clean architecture suitable for extension
- A minimal but valid test suite
- Dockerized API ready for execution