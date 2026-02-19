import streamlit as st
import pandas as pd
import io

st.set_page_config(page_title="Perceptron Final Viewer", layout="wide")
st.title("📊 Perceptron Final – Limpio")

archivo = st.file_uploader(
    "Carga tu archivo TXT exportado de Perceptron",
    type=["txt"]
)

if archivo is not None:
    try:


        df = pd.read_csv(
            archivo,
            sep=r"\t",
            engine="python",
            on_bad_lines="skip",
            header=None
        )

        # 2️⃣ Usar la primera fila como encabezado real
        df.columns = df.iloc[0].astype(str).str.strip()
        df = df[1:].reset_index(drop=True)

        # 3️⃣ Limpiar espacios en nombres de columnas
        df.columns = df.columns.str.strip()

        # 4️⃣ Limpiar columna JSN
        df["JSN"] = df["JSN"].astype(str).str.strip()

        # 5️⃣ Eliminar SOLO UTL, LTL, NOMINAL
        filas_borrar = ["UTL", "LTL", "NOMINAL"]
        df = df[~df["JSN"].isin(filas_borrar)]

        st.subheader("Tabla limpia")
        st.dataframe(df)

        # Exportar
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
            df.to_excel(writer, sheet_name="Datos", index=False)

        st.download_button(
            label="📥 Descargar Excel limpio",
            data=output.getvalue(),
            file_name="Perceptron_Limpio.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    except Exception as e:
        st.error(f"❌ Error al procesar archivo: {e}")
