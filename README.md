🐘 Elephant Species Classification

An image classification web application built using Deep Learning, TensorFlow, and Flask to identify whether an uploaded elephant image belongs to the Asian Elephant or African Elephant species.

📌 Project Overview

Elephants are broadly classified into two major groups: Asian elephants and African elephants. This project uses a trained deep learning model to classify elephant images automatically.

Users can upload an elephant image through a simple web interface, and the application processes the image and predicts its species along with a confidence score.

✨ Features
Image Upload: Upload elephant images through a web interface.
Species Classification: Identifies Asian and African elephants.
Deep Learning Model: Uses a trained TensorFlow/Keras model.
Image Preprocessing: Resizes and normalizes uploaded images before prediction.
Prediction Confidence: Displays the model's confidence percentage.
Web Interface: Provides an easy-to-use interface powered by Flask.
🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
TensorFlow 2.16.1	Deep learning model
Keras	Model loading and prediction
Flask	Web application framework
NumPy	Image array processing
Pillow (PIL)	Image loading and preprocessing
HTML/CSS	Frontend interface
Jupyter Notebook	Model development and experimentation
📂 Project Structure
text
elephant_classifier/
│
├── app.py                  # Flask application
├── elephant.ipynb          # Model development notebook
├── elephant.keras          # Trained model (required)
├── requirements.txt        # Project dependencies
│
├── templates/
│   └── index.html          # Web application interface
│
├── static/
│   └── uploads/            # Uploaded images
│
└── README.md               # Project documentation


Note: The trained model file elephant.keras must be available in the project root directory before running the application.

⚙️ Installation and Setup

Follow these steps to run the project locally.

1. Clone the Repository
bash
git clone https://github.com/annmaria-18/elephant_classifier.git

2. Navigate to the Project Directory
bash
cd elephant_classifier

3. Create a Virtual Environment (Recommended)
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


Linux / macOS:

bash
source venv/bin/activate

4. Install Dependencies
bash
pip install -r requirements.txt

5. Add the Trained Model

Make sure the trained model file named elephant.keras is placed in the root directory of the project.

If it is not available, generate or export it from the model development notebook.

6. Run the Application
bash
python app.py

7. Open the Application

Open your browser and visit:

text
http://127.0.0.1:5000/

🔍 How It Works

The application follows these steps to classify an elephant image:

Image Upload: The user uploads an elephant image through the web interface.
Image Preprocessing: The uploaded image is converted to RGB format and resized to 256 × 256 pixels.
Normalization: Pixel values are normalized to the range 0–1.
Model Prediction: The processed image is passed to the trained TensorFlow/Keras model.
Classification: The prediction score is compared against a threshold of 0.5.
Result Display: The predicted elephant species and confidence percentage are displayed on the webpage.
Classification Logic

The application uses binary classification:

Prediction score greater than 0.5 → Asian Elephant
Prediction score less than or equal to 0.5 → African Elephant

The confidence percentage is calculated based on the predicted class score.

📦 Requirements

The project uses the following Python libraries:

text
tensorflow==2.16.1
Flask
numpy
Pillow


Install all dependencies using:

bash
pip install -r requirements.txt

🎯 Project Objective

The main objective of this project is to demonstrate how deep learning and computer vision can be applied to wildlife image classification.

It provides a simple way to explore automated elephant species identification using image processing and neural network predictions.

🚀 Future Improvements
Improve classification accuracy with a larger and more diverse dataset.
Add support for more elephant species or subspecies.
Improve the user interface and user experience.
Display additional prediction details.
Deploy the application to a cloud platform.
Add model performance visualizations and evaluation metrics.
👩‍💻 Author

Ann Maria

GitHub: @annmaria-18

📄 License

This project is intended for educational and research purposes. Add an appropriate open-source license if you plan to distribute or reuse the project.

⭐ If you find this project interesting, consider giving the repository a star!
