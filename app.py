import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
import base64

# Título principal
st.title("📈 Simulador Básico del Mercado de Valores")

st.write("""
Este es un simulador básico del mercado de valores para principiantes.  
""")

# Función para obtener datos históricos del precio de cierre
def get_stock_data(ticker, start_date, end_date):
    data = yf.download(ticker, start=start_date, end=end_date)
    
    if data.empty:
        return []
    
    try:
        return data['Close'].tolist()
    except KeyError:
        st.error("⚠️ No se encontró la columna 'Close' en los datos descargados.")
        return []

# Parámetros
ticker = 'AAPL'
start_date = '2025-04-01'
end_date = '2025-05-05'

# Obtener precios
prices = get_stock_data(ticker, start_date, end_date)

if prices:
    days = len(prices)
    df = pd.DataFrame({'Día': range(1, days + 1), 'Precio': prices})

    # Acción de compra/venta
    df['Acción'] = ['Mantener'] + [''] * (len(df) - 1)
    for i in range(1, len(df)):
        if df['Precio'][i] > df['Precio'][i - 1]:
            df.at[i, 'Acción'] = 'Comprar'
        else:
            df.at[i, 'Acción'] = 'Vender'

    # Mostrar tabla
    st.subheader("📊 Precios y Acciones")
    st.dataframe(df)

    # Gráfico
    st.subheader("📈 Gráfico Interactivo de Precios")

    fig, ax = plt.subplots()
    ax.plot(df['Día'], df['Precio'], marker='o', label='Precio')

    for i in range(1, len(df)):
        if df['Acción'][i] == 'Comprar':
            ax.plot(df['Día'][i], df['Precio'][i], 'g^', label='Comprar' if i == 1 else "")
        elif df['Acción'][i] == 'Vender':
            ax.plot(df['Día'][i], df['Precio'][i], 'rv', label='Vender' if i == 1 else "")

    ax.set_xlabel("Día")
    ax.set_ylabel("Precio")
    ax.legend()
    st.pyplot(fig)

    st.success("✅ Simulación completada. Puede cambiar los parámetros para probar otros escenarios.")

# ===============================
# VISUALIZADOR DE PDF
# ===============================
st.subheader("📄 Informes en PDF")

def display_pdf(pdf_file, width=700, height=500):
    with open(pdf_file, "rb") as f:
        base64_pdf = base64.b64encode(f.read()).decode('utf-8')
    pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="{width}" height="{height}" type="application/pdf"></iframe>'
    st.markdown(pdf_display, unsafe_allow_html=True)

st.markdown("📘 **Informe 1: Cierre SPY**")
display_pdf("prueba_SPY_close[1].pdf")

st.markdown("📘 **Informe 2: Ejemplo de Reporte**")
display_pdf("prueba_SPY_open[1].pdf")

# ===============================
# SIMULADOR DE COMPRA DE ACCIONES
# ===============================
st.subheader("💹 Simulador Interactivo de Compra de Acciones")

saldo_inicial = st.number_input("💰 Ingrese su saldo inicial ($):", min_value=100, value=1000, step=100)
precio_accion = st.number_input("📈 Precio actual de la acción ($):", min_value=1, value=100, step=1)
acciones_a_comprar = st.number_input("🛒 ¿Cuántas acciones desea comprar?", min_value=1, value=1, step=1)

costo_total = precio_accion * acciones_a_comprar
saldo_restante = saldo_inicial - costo_total

if st.button("Comprar Acciones"):
    if costo_total > saldo_inicial:
        st.error("❌ No tienes suficiente saldo para comprar estas acciones.")
    else:
        st.success(f"✅ Compraste {acciones_a_comprar} acciones a ${precio_accion} cada una.")
        st.info(f"💼 Saldo restante: ${saldo_restante}")
