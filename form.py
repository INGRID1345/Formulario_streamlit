import streamlit as st 

st.title("formulario de Registro Estudiantil IP-2026")

nombre = st.text_input("Nombre completo")
edad=st.number_input("Edad", min_value=0, max_value=80)
Carrera=st.selectbox(" carrera", ["Ingeniería de Sistemas", "Medicina", "Derecho", "Arquitectura", "Administración de Empresas"])
comentarios=st.text_area("Comentarios adicionales(opcinal)")

if st.button("Enviar Registro"):
    st.write("###Dtos registrados:")
    st.write(f"**Nombre completo** {nombre}")
    st.write(f"**Edad** {edad}")
    st.write(f"**Carrera** {Carrera}")
    st.success(f"**Comentarios:** {comentarios}")
    st.success("Registro enviado con éxito")
