import streamlit as st

def Update(cursor, conexao):
    st.subheader("Editar Cadastro")

    aluno = st.text_input('Digite o nome do aluno:')

    profissao = st.text_input('Informe a nova profissão:')
    
    nacionalidade = st.text_input('Informe a nova nacionalidade:')

    if st.button('Atualizar Aluno'):
        if aluno and profissao and nacionalidade:
            comando = """
            UPDATE alunos
            SET profissao = %s, nacionalidade = %s
            WHERE nome = %s
            """

            valores = (profissao, nacionalidade, aluno)

            cursor.execute(comando, valores)
            conexao.commit()

            if cursor.rowcount > 0:
                st.success(f'O cadastro do aluno {aluno} foi atualizado!')
            else:
                st.warning('Nenhum aluno encontrado com esse nome.')
        else:
            st.error('Preencha todos os campos.')