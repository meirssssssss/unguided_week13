import joblib
import numpy as np

def load_model():
        model = joblib.load('insurance_model.pkl')
        return model

def predict(input_data):
    # Load model
    model = load_model()
        
    # Convert to numpy array
    input_array = np.array([input_data])
        
    # Make prediction
    prediction = model.predict(input_array)[0]
        
    prediction = model.predict(input_array)

    return float(prediction[0])