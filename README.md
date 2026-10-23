# Crop Disease Detection & Advisory System

A web application that identifies crop diseases from leaf images and provides agricultural treatment guidance in English and Hindi.

## Key Features

- Upload or capture a leaf image for disease prediction.
- View symptoms, treatment options, and prevention advice in English or Hindi.
- Browse a crop disease library and use the spray dosage calculator.
- Register, log in, and view saved scan history.

## Tech Stack

- Python, FastAPI, PyTorch (MobileNetV2)
- HTML, Tailwind CSS, JavaScript, Chart.js
- SQLite

## Installation and Run

Requires Python 3.8 or later.

```bash
pip install -r requirements.txt
python run.py
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Dataset

The project README identifies the [Plant Diseases 100K Labelled Images dataset on Kaggle](https://www.kaggle.com/datasets/salmasyed1360/plant-diseases-100k-labelled-images) as the model dataset.
