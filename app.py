#load the train model 
#load the train model 
import os
from flask import Flask, request, jsonify, render_template
import pickle 
import numpy as np 

#load the train model 
import os
from flask import Flask, request, jsonify, render_template
import pickle 
import numpy as np 

model_path = 'model.pkl'
with open(model_path, 'rb') as f:
    model = pickle.load(f)

app = Flask(__name__)

FEATURES = [
    "spec_score",
    "ram",
    "storage",
    "ppi",
    "5g",
    "refresh_rate",
    "screen_size",
    "front_primary",
    "rear_primary",
    "rear_cameras",
    "os",
    "cpu_cores",
    "front_cameras",
    "battery",
    "cpu_brand"
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        
        # Validate all features are present
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        missing_features = [f for f in FEATURES if f not in data]
        if missing_features:
            return jsonify({"error": f"Missing features: {missing_features}"}), 400
        
        input_data = np.array([[data[f] for f in FEATURES]])
        pred = model.predict(input_data)[0]

        return jsonify({"predicted_price": round(float(pred), 2)})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)