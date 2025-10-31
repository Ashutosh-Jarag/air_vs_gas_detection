# Gas Detection System

This project is a simple gas detection system that uses a machine learning model to predict the type of gas present based on sensor readings. It includes a Flask web application for user interaction and a script to generate synthetic training data.

## Project Structure

- `app.py`: The main Flask application that serves the web interface and provides a prediction API.
- `generate_csv.py`: A script to generate the `gas_detection_data.csv` file with synthetic data for training the model.
- `gas_detection_data.csv`: The dataset used for training and testing the model.
- `gas_detection_model.pkl`: A pre-trained machine learning model for gas detection.
- `gas_label_encoder.pkl`: A label encoder for converting gas types to numerical labels.
- `main.ipynb`: A Jupyter notebook for data exploration, model training, and evaluation.
- `requirements.txt`: A file listing the Python dependencies for the project.
- `templates/index.html`: The HTML template for the web interface.

## Running the Application From Start to End

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/air-vs-gas.git
   cd air-vs-gas
   ```

2. **Create a virtual environment and install the dependencies:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Generate the training data:**
   ```bash
   python generate_csv.py
   ```

4. **Run the Flask application:**
   ```bash
   python app.py
   ```

5. **Open your web browser and navigate to `http://127.0.0.1:5000` to use the gas detection system.**

## Frontend Parameters

The following parameters are required to be input in the frontend:

- **Temperature (°C)**
- **Humidity (%%)**
- **MQ2 Smoke (ppm)**
- **MQ135 CO₂ (ppm)**
- **MQ4 CH₄ (ppm)**
- **MQ6 LPG (ppm)**

| Parameter        | Description                         | Example Range | Sensor Used   | Unit |
| ---------------- | ----------------------------------- | ------------- | ------------- | ---- |
| **Temperature**  | Ambient temperature of environment  | 20 – 40       | DHT11 / DHT22 | °C   |
| **Humidity**     | Relative humidity level             | 30 – 80       | DHT11 / DHT22 | %    |
| **MQ2 Sensor**   | Detects smoke and combustible gases | 200 – 1000    | MQ-2          | ppm  |
| **MQ135 Sensor** | Detects CO₂ and air quality         | 400 – 2000    | MQ-135        | ppm  |
| **MQ4 Sensor**   | Detects methane (CH₄) gas           | 300 – 1500    | MQ-4          | ppm  |
| **MQ6 Sensor**   | Detects LPG and butane gas          | 300 – 2000    | MQ-6          | ppm  |


## API Endpoint

The application also provides an API endpoint for predictions. You can send a POST request to `/api/predict` with a JSON payload containing the sensor readings.

**Example:**
```bash
curl -X POST -H "Content-Type: application/json" -d '{
    "temperature": 25.5,
    "humidity": 60.2,
    "mq2": 400.0,
    "mq135": 1500.0,
    "mq4": 600.0,
    "mq6": 800.0
}' http://127.0.0.1:5000/api/predict
```

**Response:**
```json
{
    "predicted_gas": "CO2"
}
```
