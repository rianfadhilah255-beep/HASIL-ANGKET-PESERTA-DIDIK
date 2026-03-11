import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import numpy as np

st.subheader("Regresi Linear Keseluruhan Angket")

# kolom soal
soal = df.columns[1:]

# skor total dan rata-rata
df["Total_Skor"] = df[soal].sum(axis=1)
df["Rata_Skor"] = df[soal].mean(axis=1)

X = df[["Rata_Skor"]]
y = df["Total_Skor"]

model = LinearRegression()
model.fit(X, y)

y_pred = model.predict(X)

fig, ax = plt.subplots()

ax.scatter(X, y)
ax.plot(X, y_pred)

ax.set_xlabel("Rata-rata Skor")
ax.set_ylabel("Total Skor")
ax.set_title("Regresi Linear Keseluruhan Angket")

st.pyplot(fig)

st.write("Koefisien regresi:", model.coef_[0])
st.write("Intercept:", model.intercept_)