from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load the dataset
df = pd.read_csv(r"C:\Users\shrushti\OneDrive\Desktop\realistic_mobile_features_dataset_inr.csv")
df.drop_duplicates(inplace=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    brands = sorted(df['Brand'].unique())

    if request.method == 'POST':
        brand = request.form['brand']
        model_name = request.form['model']

        try:
            # Lookup the matching row
            matched_row = df[(df['Brand'] == brand) & (df['Model'] == model_name)]

            if not matched_row.empty:
                row = matched_row.iloc[0]  # Take the first match
                prediction = {
                    'Launch Year': int(row['Launch_Year']),
                    'Display Size (inches)': row['Display_Size'],
                    'Resolution': row['Resolution'],
                    'RAM (GB)': int(row['RAM']),
                    'Storage (GB)': int(row['Storage']),
                    'Battery (mAh)': int(row['Battery']),
                    'Primary Camera (MP)': int(row['Primary_Camera']),
                    'Selfie Camera (MP)': int(row['Selfie_Camera']),
                    'Processor': row['Processor'],
                    'OS': row['OS'],
                    'Price (INR)': f"₹{int(row['Price_INR']):,}"
                }
            else:
                prediction = {'error': f"No match found for {brand} {model_name}"}

        except Exception as e:
            prediction = {'error': f"Error: {str(e)}"}

    return render_template('index.html', brands=brands, prediction=prediction)

@app.route('/get_models', methods=['POST'])
def get_models():
    selected_brand = request.json.get('brand')
    models = sorted(df[df['Brand'] == selected_brand]['Model'].unique())
    return jsonify({'models': models})

if __name__ == '__main__':
    app.run(debug=True)
