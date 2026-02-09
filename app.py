from flask import Flask, render_template, request
from predict import get_prediction  # Import the function from your other file

app = Flask(__name__)

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route("/predict", methods=['POST'])
def result():
    if request.method == 'POST':
        # Pass the form data to our helper file
        try:
            output = get_prediction(request.form)
            return render_template('index.html', prediction_text=f"{output} Lakhs")
        except Exception as e:
            return render_template('index.html', prediction_text=f"Error: {e}")

if __name__ == "__main__":
    app.run(debug=True)