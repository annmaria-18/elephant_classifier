# 🐘 Elephant Species Classification

A deep learning-based web application that classifies elephant images into **Asian** or **African** elephants using **TensorFlow**, **Keras**, and **Flask**.

## ✨ Features

- Upload elephant images for classification
- Distinguish between Asian and African elephants
- Deep learning inference with confidence scores
- Clean, simple web interface for quick testing

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend & ML** | Python, TensorFlow, Keras, NumPy, Pillow |
| **Web Framework** | Flask |
| **Frontend** | HTML, CSS |

## 📁 Project Structure

```text
elephant_classifier/
├── app.py
├── elephant.ipynb
├── requirements.txt
├── README.md
├── static/
│   └── uploads/
└── templates/
    └── index.html
```

## ⚙️ Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/annmaria-18/elephant_classifier.git
   cd elephant_classifier
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**

   ```bash
   python app.py
   ```

4. **Open in your browser**

   ```text
   http://127.0.0.1:5000/
   ```

## 🔍 How It Works

1. User uploads an elephant image through the Flask web interface.
2. The image is saved, validated, resized, and normalized for inference.
3. The trained Keras model predicts the species probabilities.
4. The app renders the predicted species and confidence score.

## 🎯 Objective

Apply deep learning and computer vision techniques to automate elephant species classification, making wildlife identification more accessible.

## 👩‍💻 Author

- **Ann Maria** — [GitHub Profile](https://github.com/annmaria-18)

---

⭐ If you find this project useful, consider starring the repository!
