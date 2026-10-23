# 📘 Comprehensive Project Defense & Explanation Guide
## Crop Disease Detection & Advisory System

---

## 🟢 Level 1: Basic (Executive Overview & Problem-Solution)

### 1. What is the Problem?
Farmers across the world suffer significant crop yield loss due to plant diseases caused by fungi, bacteria, and viruses. Traditional plant pathology diagnosis requires expert agricultural scientists, which is expensive, slow, and unavailable in remote rural areas. Consequently, farmers either miss early disease symptoms or overuse harmful chemical pesticides.

### 2. What is the Solution?
An AI-powered Web & Mobile Advisory System. A farmer photographs an infected plant leaf (such as Corn, Potato, Tomato, Apple, Grape, or Bell Pepper). The system processes the image using a **Convolutional Neural Network (CNN)**, identifies the disease in seconds, and returns exact organic solutions, chemical fungicides, dosage instructions, and preventive measures in **English and Hindi**.

### 3. Key User Features
* **AI Leaf Scanner**: Drag & drop upload or live WebCam photo capture.
* **Neat Disease Library**: Filterable catalog across crop families.
* **Specific Dosage Calculator**: Computes exact chemical weight/volume, water liters, pump tank doses, and cost estimates per acre.
* **User Authentication**: Login/Register with "Remember Me" persistent credential saving.
* **Report Export**: Print/Export clinical diagnostic report.

---

## 🟡 Level 2: Intermediate (Software Architecture & Web Stack)

### 1. Tech Stack Overview
* **Backend**: Python 3.8+ with **FastAPI** (Async REST API framework).
* **Frontend**: HTML5, **Tailwind CSS** (responsive UI design system), JavaScript (ES6+), **Chart.js** (confidence distribution graph), Lucide Icons.
* **Database**: **SQLite 3** (`database.db`) using Python `sqlite3` for user management and scan history tracking.
* **Deep Learning Framework**: **PyTorch** & **Torchvision** (`MobileNetV2`).

### 2. System Flow Architecture
```text
[Farmer Leaf Photo] ➔ [FastAPI Upload Endpoint (/api/predict)]
                                │
                                ▼
                   [Image Preprocessing (224x224 RGB)]
                                │
                                ▼
                  [PyTorch CNN Model (MobileNetV2)]
                                │
                                ▼
                   [Softmax Logits Probability]
                                │
                                ▼
                   [Advisory Database Lookup (EN/HI)]
                                │
                                ▼
               [JSON Output ➔ Web UI Render & Chart.js]
```

### 3. Database Schema (SQLite)
* **`users` Table**: `id`, `full_name`, `email` (UNIQUE), `password_hash`, `salt`, `created_at`.
* **`scan_history` Table**: `id`, `user_email`, `crop_name`, `disease_name`, `confidence`, `advisory_summary`, `created_at`.
* **`sessions` Table**: `token` (PRIMARY KEY), `user_email`, `expires_at` (Supports "Remember Me" sessions up to 30 days).

---

## 🔴 Level 3: Advanced (Machine Learning & CNN Mechanics)

### 1. Convolutional Neural Networks (CNN) Explained
Standard Dense Neural Networks fail on images because flattening 224x224x3 pixels creates over 150,000 input nodes, destroying spatial relationships. 
CNNs solve this using 3 key operations:
1. **Convolutional Layers ($W * X + b$)**: Small 3x3 matrices (filters) slide across the image to extract visual primitives like edges, corners, leaf veins, and spot textures.
2. **Activation Functions (ReLU)**: $f(x) = \max(0, x)$ introduces non-linearity.
3. **Max Pooling**: Reduces spatial dimensions while retaining critical features.

### 2. Transfer Learning with MobileNetV2
Instead of training a neural network from scratch (which requires millions of images and weeks of GPU computing), we utilize **Transfer Learning** on **MobileNetV2**:
* MobileNetV2 is pre-trained on ImageNet (1.4 million images, 1,000 object classes).
* **Inverted Residual Blocks & Linear Bottlenecks**: Uses depthwise separable convolutions to drastically reduce parameters (3.4M params vs ResNet-50's 25M params), making inference instantaneous.
* **Classifier Replacement**: We freeze the feature extractor layers and replace the final linear classification layer with $N$ target plant disease outputs.

### 3. Softmax Probability & Loss Function
* **Softmax Function**: Converts raw neural network output logits $z_i$ into a normalized probability distribution:
  $$P(y = i | X) = \frac{e^{z_i}}{\sum_{j=1}^{K} e^{z_j}}$$
* **Categorical Cross-Entropy Loss**:
  $$\mathcal{L} = -\sum_{i=1}^{K} y_i \log(\hat{y}_i)$$

---

## 🟣 Level 4: Super Advanced (Dataset & Model Pipeline Details)

### 1. Dataset Attribution & Preprocessing
* **Kaggle Dataset**: `salmasyed1360/plant-diseases-100k-labelled-images` (Over 100,000 labelled leaf images).
* **Image Augmentation Pipeline**:
  - `RandomResizedCrop(224)`
  - `RandomHorizontalFlip(p=0.5)`
  - `RandomRotation(degrees=20)`
  - `ColorJitter(brightness=0.2, contrast=0.2)`
  - `Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])`

### 2. Training Jupyter Notebook Pipeline (`crop_disease_model_training.ipynb`)
1. Download dataset via `kagglehub.dataset_download("salmasyed1360/plant-diseases-100k-labelled-images")`.
2. Split dataset: 80% Training, 20% Validation.
3. Optimization: Adam Optimizer ($\text{lr} = 0.001$).
4. Metrics Tracked: Loss Curves, Accuracy Curves, Confusion Matrix, Classification Report (Precision, Recall, F1-Score).
5. Weight Export: Exported to `crop_disease_mobilenetv2.pt`.
