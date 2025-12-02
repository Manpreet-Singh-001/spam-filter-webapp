from flask import Flask, render_template, request
import pickle
import os

app = Flask(_name_)

# load model & vectorizer (files must be in the same folder as this file)
MODEL_PATH = os.path.join(os.path.dirname(_file_), 'model.pkl')
VECT_PATH = os.path.join(os.path.dirname(_file_), 'vectorizer.pkl')

with open(VECT_PATH, 'rb') as f:
    vectorizer = pickle.load(f)

with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    message = request.form.get('message', '')
    if not message:
        return render_template('index.html', prediction="Please enter a message.", user_message="")
    X = [message]
    X_vec = vectorizer.transform(X)
    pred = model.predict(X_vec)[0]
    # if model was trained spam=1, ham=0. Adjust text below if you used opposite mapping.
    if int(pred) == 1:
        result = "Spam (Unsafe Message)"
    else:
        result = "Ham (Safe Message)"
    return render_template('index.html', prediction=result, user_message=message)

if _name_ == "_main_":
    app.run()
