import os
import pickle
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Load the model and vectorizer
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
vectorizer_path = os.path.join(os.path.dirname(__file__), 'vectorizer.pkl')

try:
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    with open(vectorizer_path, 'rb') as f:
        vectorizer = pickle.load(f)
    
    # Compatibility patch for scikit-learn version differences across environments
    if model is not None and not hasattr(model, 'multi_class'):
        setattr(model, 'multi_class', 'auto')

    print("Model and vectorizer loaded successfully.")
except Exception as e:
    print(f"Error loading model/vectorizer: {e}")
    model, vectorizer = None, None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if not model or not vectorizer:
        return jsonify({'error': 'Model or vectorizer is not loaded on the server.'}), 500
    
    try:
        data = request.get_json()
        abstract = data.get('abstract', '').strip()
        keywords = data.get('keywords', '').strip()
        
        # Combine text in the exact same format as during training
        combined_text = f"{abstract} {keywords}".strip()
        
        if not combined_text:
            return jsonify({'error': 'Please provide either a narrative or event keywords.'}), 400
        
        # Vectorize and predict
        if not hasattr(model, 'multi_class'):
            setattr(model, 'multi_class', 'auto')

        vectorized_input = vectorizer.transform([combined_text])
        prediction = int(model.predict(vectorized_input)[0])
        probability = float(model.predict_proba(vectorized_input)[0][1])
        
        # Get decision function value
        decision_value = float(model.decision_function(vectorized_input)[0])
        
        return jsonify({
            'success': True,
            'prediction': prediction,
            'probability': probability,
            'decision_value': decision_value
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
