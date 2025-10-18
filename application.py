from flask import Flask, jsonify, render_template, request
import pickle
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

application = Flask(__name__)
app = application

ridge_model = pickle.load(open('models/ridge.pkl', 'rb'))
standard_scaler = pickle.load(open('models/scaler.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/form', methods=['POST','GET'])
def form():
    if request.method == 'POST':
        Hours_Studied = float(request.form['hours_studied'])
        Previous_Scores = float(request.form['previous_scores'])
        Extracurricular_Activities = float(request.form['extracurricular'])
        Sleep_Hours = float(request.form['sleep_hours'])
        Sample_Question_Papers_Practiced = float(request.form['sample_papers'])


        data = pd.DataFrame({
        'Hours Studied': [Hours_Studied],
        'Previous Scores': [Previous_Scores],
        'Extracurricular Activities': [Extracurricular_Activities],
        'Sleep Hours': [Sleep_Hours],
        'Sample Question Papers Practiced': [Sample_Question_Papers_Practiced]
        })

        new_scaled_data = standard_scaler.transform(data)
        prediction = ridge_model.predict(new_scaled_data)
        prediction = round(prediction[0], 2)


        if prediction > 105:
            display_message = "🎉 You will ace the final exam!"
        elif prediction > 100:
            prediction = 100
            display_message = None
        else:
            display_message = None

        return render_template('result.html', predictions=prediction, message=display_message)
    else:
        return render_template('form.html')
    
if __name__ == "__main__":
    print("Starting Python Flask Server For Ridge Lasso ElasticNet")
    app.run(host='0.0.0.0', port=5000, debug=True)
