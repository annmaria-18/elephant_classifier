
from flask import Flask, render_template, request
import tensorflow as tf
import numpy as np
from PIL import Image
import os

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load trained model
model = tf.keras.models.load_model('elephant.keras')

# Home page
@app.route('/')
def home():
    return render_template('index.html')


# Image prediction
@app.route('/predict', methods=['POST'])
def predict():

    if 'image' not in request.files:
        return "No image uploaded"

    file = request.files['image']

    if file.filename == '':
        return "Please select an image"

    if file:

        # Save uploaded image
        filepath = os.path.join(
            app.config['UPLOAD_FOLDER'],
            file.filename
        )

        # Open and preprocess image
        img = Image.open(file).convert('RGB')

        img.save(filepath)

        img = img.resize((256, 256))

        img_array = np.array(img)

        # Normalize image
        img_array = img_array / 255.0

        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)

        # Model prediction
        prediction = model.predict(img_array)

        # Binary classification
        score = float(np.asarray(prediction).reshape(-1)[0])

        if score > 0.5:
            result = "Asian Elephant"
            confidence = score * 100
        else:
            result = "African Elephant"
            confidence = (1 - score) * 100

        return render_template(
            'index.html',
            prediction=result,
            confidence=round(confidence, 2),
            image_path=filepath
        )


if __name__ == '__main__':
    app.run(debug=True)
