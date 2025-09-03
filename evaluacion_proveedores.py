
import streamlit as st
import pandas as pd

if 'nickname' not in st.session_state:
    st.session_state.nickname = ""
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'votes' not in st.session_state:
    st.session_state.votes = []

lista_proveedores = [
    {'Sucursal': 'Cundinamarca', 'Proveedor': 'FUNDACION HOSPITAL DE LA MISERICORDIA'},
    {'Sucursal': 'Antioquia', 'Proveedor': 'SOCIEDAD MÉDICA RIONEGRO S.A. SOMER S.A.'},
    {'Sucursal': 'Antioquia', 'Proveedor': 'CENTRO ONCOLOGICO DE ANTIOQUIA SA'},
    {'Sucursal': 'Atlántico', 'Proveedor': 'IPS CLINICA REINA CATALINA S.A.S.'},
    {'Sucursal': 'Atlántico', 'Proveedor': 'OINSAMED S.A.S.'},
]


acciones = ["PEDAGÓGICO", "FINANCIERO", "CIERRE TEMPORAL DE DIRECCIONAMIENTO", "TERMINACIÓN"]

st.title("Evaluación de Proveedores")

if st.session_state.nickname == "":
    st.session_state.nickname = st.text_input("Ingresa tu nombre o nickname:")
    st.stop()

if st.session_state.current_index < len(lista_proveedores):
    proveedor = lista_proveedores[st.session_state.current_index]
    st.subheader(f"Sucursal: {proveedor['Sucursal']}")
    st.write(f"Proveedor: {proveedor['Proveedor']}")

    seleccion = st.radio("Selecciona la acción por incumplimiento:", acciones)

    if st.button("Registrar Voto y Ver Siguiente Proveedor"):
        st.session_state.votes.append({
            "Votante": st.session_state.nickname,
            "Sucursal": proveedor['Sucursal'],
            "Proveedor": proveedor['Proveedor'],
            "Acción": seleccion
        })
        st.session_state.current_index += 1
        st.experimental_rerun()
else:
    st.success("¡Has terminado la evaluación de todos los proveedores!")

if st.session_state.votes:
    st.subheader("Estadísticas de Votación")
    df_votes = pd.DataFrame(st.session_state.votes)
    conteo = df_votes['Acción'].value_counts(normalize=True) * 100
    st.bar_chart(conteo)

    st.subheader("Historial de Votaciones")
    st.dataframe(df_votes)

    excel_file = "votaciones_proveedores.xlsx"
    df_votes.to_excel(excel_file, index=False)
    with open(excel_file, "rb") as f:
        st.download_button("Descargar Votaciones en Excel", f, file_name=excel_file)
else:
    st.info("Aún no hay votaciones registradas.")
