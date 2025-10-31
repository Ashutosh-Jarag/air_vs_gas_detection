from flask import Flask, render_template, request, jsonify
import numpy as np
import joblib

# Initialize Flask app
app = Flask(__name__)

# Load model and label encoder
model = joblib.load("gas_detection_model.pkl")
encoder = joblib.load("gas_label_encoder.pkl")

# Home page (frontend)
@app.route('/')
def home():
    return render_template('index.html')

# Predict route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Get input data from form
        temperature = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        mq2 = float(request.form['mq2'])
        mq135 = float(request.form['mq135'])
        mq4 = float(request.form['mq4'])
        mq6 = float(request.form['mq6'])

        # Prepare input array
        features = np.array([[temperature, humidity, mq2, mq135, mq4, mq6]])
        prediction = model.predict(features)
        gas_type = encoder.inverse_transform(prediction)[0]

        return render_template('index.html', prediction_text=f"Detected Gas: {gas_type}")

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")

# API endpoint (for external use)
@app.route('/api/predict', methods=['POST'])
def api_predict():
    data = request.json
    features = np.array([[data['temperature'], data['humidity'], data['mq2'], data['mq135'], data['mq4'], data['mq6']]])
    prediction = model.predict(features)
    gas_type = encoder.inverse_transform(prediction)[0]
    return jsonify({'predicted_gas': gas_type})

if __name__ == '__main__':
    app.run(debug=True)
