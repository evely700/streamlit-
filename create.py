import streamlit as st

def Create(cursor, conexao):
    st.subheader("Cadastrar Novo Aluno")

    nome = st.text_input('Informe o nome do aluno:')

    profissao = st.text_input('Informe a profissão do aluno:')

    if st.button('Cadastrar Aluno'):
        if nome and profissao:
            comando = 'INSERT INTO alunos (nome, profissao) VALUES (%s, %s)'

            cursor.execute(comando, (nome, profissao))
            conexao.commit()

            st.success('Aluno cadastrado com sucesso.')
        else:
            st.error("Por favor, preencha todos os campos.")
import streamlit as st

def Create(cursor, conexao):
    st.subheader("Cadastrar Novo Aluno")

    nome = st.text_input('Informe o nome do aluno:')

    profissao = st.text_input('Informe a profissão do aluno:')

    if st.button('Cadastrar Aluno'):
        if nome and profissao:
            comando = 'INSERT INTO alunos (nome, profissao) VALUES (%s, %s)'

            cursor.execute(comando, (nome, profissao))
            conexao.commit()

            st.success('Aluno cadastrado com sucesso.')
        else:
            st.error("Por favor, preencha todos os campos.")