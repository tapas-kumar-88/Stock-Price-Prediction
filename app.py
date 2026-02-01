import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import datetime as dt
import yfinance as yf

from tensorflow.keras.models import load_model
from flask import Flask, render_template, request, send_file
from sklearn.preprocessing import MinMaxScaler

plt.style.use("fivethirtyeight")

app = Flask(__name__)

# Ensure static folder exists
os.makedirs("static", exist_ok=True)

# Load trained model
model = load_model("stock_dl_model.h5")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        stock = request.form.get("stock") or "POWERGRID.NS"

        start = dt.datetime(2000, 1, 1)
        end = dt.datetime(2024, 10, 1)

        df = yf.download(stock, start=start, end=end)

        if df.empty:
            return render_template("index.html", error="Invalid stock symbol")

        data_desc = df.describe()

        # EMA
        ema20 = df.Close.ewm(span=20).mean()
        ema50 = df.Close.ewm(span=50).mean()
        ema100 = df.Close.ewm(span=100).mean()
        ema200 = df.Close.ewm(span=200).mean()

        # Train-test split
        data_training = pd.DataFrame(df["Close"][: int(len(df) * 0.70)])
        data_testing = pd.DataFrame(df["Close"][int(len(df) * 0.70):])

        scaler = MinMaxScaler(feature_range=(0, 1))
        data_training_scaled = scaler.fit_transform(data_training)

        past_100_days = data_training.tail(100)
        final_df = pd.concat([past_100_days, data_testing], ignore_index=True)

        input_data = scaler.transform(final_df)

        x_test, y_test = [], []
        for i in range(100, input_data.shape[0]):
            x_test.append(input_data[i-100:i])
            y_test.append(input_data[i, 0])

        x_test = np.array(x_test)
        y_test = np.array(y_test)

        y_predicted = model.predict(x_test)

        # Inverse scaling
        y_predicted = scaler.inverse_transform(y_predicted)
        y_test = scaler.inverse_transform(y_test.reshape(-1, 1))

        # Plot EMA 20 & 50
        fig1, ax1 = plt.subplots(figsize=(12, 6))
        ax1.plot(df.Close, label="Close")
        ax1.plot(ema20, label="EMA 20")
        ax1.plot(ema50, label="EMA 50")
        ax1.legend()
        ema_20_50 = "static/ema_20_50.png"
        fig1.savefig(ema_20_50)
        plt.close()

        # Plot EMA 100 & 200
        fig2, ax2 = plt.subplots(figsize=(12, 6))
        ax2.plot(df.Close, label="Close")
        ax2.plot(ema100, label="EMA 100")
        ax2.plot(ema200, label="EMA 200")
        ax2.legend()
        ema_100_200 = "static/ema_100_200.png"
        fig2.savefig(ema_100_200)
        plt.close()

        # Prediction plot
        fig3, ax3 = plt.subplots(figsize=(12, 6))
        ax3.plot(y_test, label="Actual")
        ax3.plot(y_predicted, label="Predicted")
        ax3.legend()
        prediction_plot = "static/prediction.png"
        fig3.savefig(prediction_plot)
        plt.close()

        csv_path = f"static/{stock}_dataset.csv"
        df.to_csv(csv_path)

        return render_template(
            "index.html",
            plot_path_ema_20_50=ema_20_50,
            plot_path_ema_100_200=ema_100_200,
            plot_path_prediction=prediction_plot,
            data_desc=data_desc.to_html(classes="table table-bordered"),
            dataset_link=csv_path
        )

    return render_template("index.html")

@app.route("/download/<filename>")
def download_file(filename):
    return send_file(f"static/{filename}", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
