import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Panel de Análisis")

datos_vehiculos = pd.read_csv("Electric_Vehicle_Population-2.csv")
datos_gimnasio = pd.read_csv("GymExerciseTracking.csv")
datos_videojuegos = pd.read_csv("steam_store_data_2024.csv")
datos_videojuegos["price"] = datos_videojuegos["price"].astype(str)
datos_videojuegos["price"] = datos_videojuegos["price"].str.replace("$", "", regex=False)
datos_videojuegos["price"] = datos_videojuegos["price"].str.replace("Free", "0", regex=False)
datos_videojuegos["price"] = pd.to_numeric(datos_videojuegos["price"], errors="coerce")

datos_videojuegos["salePercentage"] = pd.to_numeric(datos_videojuegos["salePercentage"], errors="coerce")


datos_netflix = pd.read_csv("netflix_titles.csv")

opcion = st.selectbox("Selecciona dataset", ["Vehículos", "Gimnasio", "Videojuegos", "Netflix"])

if opcion == "Vehículos":
    df = datos_vehiculos
elif opcion == "Gimnasio":
    df = datos_gimnasio
elif opcion == "Videojuegos":
    df = datos_videojuegos
else:
    df = datos_netflix

st.write(df.shape)
st.write(df.columns)
st.dataframe(df.head(6))
st.dataframe(df.describe())

if opcion == "Vehículos":
    valor1 = st.number_input("Año máximo", 2000, 2025, 2020)
    valor2 = st.number_input("Precio máximo", 0, 845000, 50000)
    filtrado = df[(df["Model Year"] < valor1) & (df["Base_MSRP"] < valor2)]
    df["categoria"] = pd.cut(df["Electric_Range"], bins=[0,100,250,1000], labels=["Bajo","Medio","Alto"])

elif opcion == "Gimnasio":
    valor1 = st.number_input("Calorías mínimas", 0.0)
    valor2 = st.number_input("Grasa máxima", 0.0, 100.0)
    filtrado = df[(df["Calories_Burned"] >= valor1) & (df["Fat_Percentage"] <= valor2)]
    df["categoria"] = pd.cut(df["Workout_Frequency (days/week)"], bins=[0,3,5,7], labels=["Baja","Moderada","Alta"])

elif opcion == "Videojuegos":
    valor1 = st.number_input("Precio mínimo", 0.0)
    valor2 = st.number_input("Descuento máximo", 0.0)
    filtrado = df[(df["price"] > valor1) & (df["salePercentage"] < valor2)]
    df["categoria"] = pd.cut(df["price"], bins=[0,10,24,1000], labels=["Baja","Media","Alta"])

else:
    valor1 = st.number_input("Duración mínima", 0)
    valor2 = st.number_input("Año máximo", 1900, 2025)
    df["anio"] = pd.to_datetime(df["date_added"], errors="coerce").dt.year
    filtrado = df[(df["anio"] < valor2)]
    condiciones = [
        df["rating"].isin(["G","TV-Y","TV-G","TV-Y7","TV-Y7-FV"]),
        df["rating"].isin(["PG","TV-PG"]),
        df["rating"].isin(["PG-13","TV-14"]),
        df["rating"].isin(["R","TV-MA","NC-17"])
    ]
    valores = ["Niños","Adolescentes","AdultosJovenes","Adultos"]
    df["categoria"] = ""
    for i in range(len(condiciones)):
        df.loc[condiciones[i], "categoria"] = valores[i]

st.dataframe(filtrado)

conteo = df["categoria"].value_counts()
st.write(conteo)

fig, ax = plt.subplots()
conteo.plot(kind="bar", ax=ax)
st.pyplot(fig)

if st.button("Guardar"):
    nombre = opcion + "_Actualizado.csv"
    df.to_csv(nombre, index=False)
    st.write("Guardado:", nombre)
