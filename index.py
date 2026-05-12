import streamlit as st
import random 

#sidebar
st.sidebar.title('Menu')
pagina = st.sidebar.selectbox(
    'Escolha uma página',
    ['Home', 'Gráfico']
)

#Home
if pagina == 'Home':
    st.title('Página Home')
    st.write('Sistema de navegação usando Streamlit')

#Input
    nome = st.text_input('Digite seu nome')

#selectbox
    curso = st.selectbox(
    'Escolha um curso',
    ['Python', 'JavaScript', 'Banco de dados']
)
    #Slider
    nota = st.slider(
    'Escolha sua nota', 
    0,
    10,
    5
)
#CheckBox
    mostrar = st.checkbox('Mostrar mensagem')
    if mostrar:
        st.success('Checkbox selecionado!')

#BUtton
    if st.button('Enviar'):
        st.write(F'Nome : {nome}')
        st.write(F'Curso : {curso}')
        st.write(F'Nota : {nota}')
        
    st.subheader('Colunas')
    col1,col2 = st.columns(2)

    with col1:
        st.info('Informações da coluna 1')
        
    with col2:
        st.warning('Informações da coluna 2')
    
elif pagina == 'Gráfico':
    st.title('Página Gráfico')
    valores =[]
    for i in range(5):
        valores.append(random.randint(0,100))
    st.bar_chart(valores)