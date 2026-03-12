# 🍅 Tomato Leaf Disease Detection

A deep learning project that classifies tomato leaf images into different disease categories using transfer learning with **DenseNet121**, achieving **94% validation accuracy**. This tool helps farmers quickly identify and treat diseased tomato plants, improving crop yield and reducing losses.

---

## Table of Contents

- [Problem Statement](#problem-statement)
- [Dataset](#dataset)
- [Model Architecture](#model-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Results](#results)
- [How It Works](#how-it-works)
- [License](#license)

---

## Problem Statement

Given a dataset of tomato leaf images, the task is to develop a machine learning model that can accurately classify the images into different disease categories. The goal is to help farmers quickly identify and treat diseased tomato plants, thereby improving crop yield and reducing losses.

---

## Dataset

- **Training images:** 10,000 labeled tomato leaf images
- **Validation/Test images:** 1,000 labeled images
- **Number of classes:** 10 disease categories
- **Image size:** Resized to 128×128 pixels
- **Normalization:** Pixel values scaled to the 0–1 range

### Disease Classes

The model classifies tomato leaves into the following categories:

| # | Disease |
|---|---------|
| 1 | Tomato Bacterial Spot |
| 2 | Tomato Early Blight |
| 3 | Tomato Late Blight |
| 4 | Tomato Leaf Mold |
| 5 | Tomato Septoria Leaf Spot |
| 6 | Tomato Spider Mites |
| 7 | Tomato Target Spot |
| 8 | Tomato Yellow Leaf Curl Virus |
| 9 | Tomato Mosaic Virus |
| 10 | Tomato Healthy |

---

## Model Architecture

The model uses **DenseNet121** pre-trained on ImageNet as a feature extractor, with a custom classification head:

```
Input (128×128×3)
    ↓
DenseNet121 (pre-trained, frozen weights)
    ↓
Global Average Pooling
    ↓
Batch Normalization
    ↓
Dense (256 units, ReLU)
    ↓
Dropout (0.35)
    ↓
Batch Normalization
    ↓
Dense (120 units, ReLU)
    ↓
Dense (10 units, Softmax) → Disease Prediction
```

### Training Configuration

| Parameter | Value |
|-----------|-------|
| Optimizer | Adam |
| Learning Rate | 0.0001 |
| Loss Function | Categorical Crossentropy |
| Batch Size | 32 |
| Epochs | 10 – 100 (with early stopping) |
| Image Size | 128×128 |

---

## Installation

### Prerequisites

- Python 3.x
- pip

### Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/ponnavishal/tomato-leaf-disease-detection.git
   cd tomato-leaf-disease-detection
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Fix deprecated syntax in notebooks:**

   ```bash
   python fix_nb.py
   ```

   This updates the deprecated `lr=` parameter to `learning_rate=` in the Adam optimizer calls.

---

## Usage

### Training the Model

Open one of the Jupyter notebooks and run all cells:

```bash
jupyter notebook tomato-leaf-disease-94-accuracy_1.ipynb
```

- **`tomato-leaf-disease-94-accuracy_1.ipynb`** — Standard training (10 epochs with early stopping)
- **`tomato-leaf-disease-94-accuracy_2.ipynb`** — Extended training (100 epochs with early stopping)

### Inference

After training, the model is saved as an `.h5` file. You can load the trained model and use it to classify new tomato leaf images:

```python
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np

model = load_model("your_model.h5")

img = image.load_img("path/to/leaf_image.jpg", target_size=(128, 128))
img_array = image.img_to_array(img) / 255.0
img_array = np.expand_dims(img_array, axis=0)

prediction = model.predict(img_array)
predicted_class = np.argmax(prediction)
print(f"Predicted class: {predicted_class}")
```

---

## Project Structure

```
tomato-leaf-disease-detection/
├── README.md                                    # Project documentation
├── requirements.txt                             # Python dependencies
├── fix_nb.py                                    # Utility to fix deprecated notebook syntax
├── tomato-leaf-disease-94-accuracy_1.ipynb      # Training notebook (10 epochs)
└── tomato-leaf-disease-94-accuracy_2.ipynb      # Training notebook (100 epochs)
```

---

## Results

| Metric | Value |
|--------|-------|
| Validation Accuracy | **94%** |
| Model | DenseNet121 (transfer learning) |
| Training Images | 10,000 |
| Validation Images | 1,000 |

---

## How It Works

1. **Data Loading** — Training and validation images are loaded from labeled directories, resized to 128×128 pixels, and normalized.
2. **Transfer Learning** — A DenseNet121 model pre-trained on ImageNet is used as a frozen feature extractor.
3. **Custom Classifier** — Fully connected layers with batch normalization and dropout are added on top for 10-class classification.
4. **Training** — The model is trained with the Adam optimizer and early stopping to prevent overfitting.
5. **Evaluation** — Performance is measured on the held-out validation set using accuracy.
6. **Inference** — The trained model classifies new tomato leaf images into one of the 10 disease categories.

---

## License

This project is for educational and research purposes.
