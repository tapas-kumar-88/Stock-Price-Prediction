# Stock Price Prediction App

A powerful web application built with **Flask** and **Deep Learning (LSTM)** to predict stock prices using historical data fetched from Yahoo Finance.

## 🚀 Workflow

The project follows a systematic approach for data analysis, model training, and deployment:

1.  **Data Acquisition**: Historical stock data is fetched in real-time using the `yfinance` API.
2.  **Data Preprocessing**:
    *   Cleaning and handling raw stock data (Open, High, Low, Close, Volume).
    *   Normalization of data using `MinMaxScaler` to bring all values into a 0-1 range for better model performance.
3.  **Feature Engineering**: Calculation of **Exponential Moving Averages (EMA)** for better trend analysis:
    *   **EMA 20 & 50**: Short-term trend indicators.
    *   **EMA 100 & 200**: Long-term trend indicators.
4.  **Model Training**: A **Long Short-Term Memory (LSTM)** neural network is trained on the historical price data to capture sequential patterns and dependencies.
5.  **Deployment**: The trained model (`stock_dl_model.h5`) is served through a **Flask** web application.
6.  **Interactive Visualization**: The app provides dynamic plots comparing "Actual" vs "Predicted" prices and visualizing various EMAs.

## 🛠️ Tech Stack

*   **Language**: [Python](https://www.python.org/)
*   **Web Framework**: [Flask](https://flask.palletsprojects.com/)
*   **Deep Learning**: [Keras](https://keras.io/) & [TensorFlow](https://www.tensorflow.org/)
*   **Data Analysis**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
*   **Visualization**: [Matplotlib](https://matplotlib.org/)
*   **Data Source**: [yfinance](https://pypi.org/project/yfinance/)
*   **Preprocessing**: [Scikit-learn](https://scikit-learn.org/)

## Preview 

<img width="1889" height="867" alt="Image" src="https://github.com/user-attachments/assets/44d54c08-9f73-4ac9-85b5-109a74152099" />


<img width="1787" height="866" alt="Image" src="https://github.com/user-attachments/assets/e38e68ac-6fb5-4808-8e90-61f91ac5d309" />


<img width="1796" height="581" alt="Image" src="https://github.com/user-attachments/assets/210ad80a-54b1-40d8-83be-f0ae36d77229" />


<img width="1761" height="610" alt="Image" src="https://github.com/user-attachments/assets/d9bf57ba-3dd8-4883-a3b5-e1c83270c5f9" />

## 🏃 How to Run the Code

Follow these steps to set up and run the project locally:

### 1. Clone the Project
```bash
git clone <repository-url>
cd Stock_price_prediction
```

### 2. Create a Virtual Environment (Optional but Recommended)
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies
Ensure you have all the required libraries installed:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask server:
```bash
python app.py
```

### 5. Access the Web App
Open your browser and navigate to:
`http://127.0.0.1:5000/`

---
*Note: Ensure you have an active internet connection to fetch the latest stock data.*
