import streamlit as st

def Delete(cursor, conexao):
    st.subheader("Remover Aluno")

    aluno = st.text_input("Digite o nome do aluno que deseja remover:")

    if st.button("Excluir Aluno"):
        if aluno:
            comando = "DELETE FROM alunos WHERE nome = %s"

            cursor.execute(comando, (aluno,))
            conexao.commit()

            if cursor.rowcount > 0:
                st.success(f"Aluno {aluno} removido com sucesso!")
            else:
                st.warning("Nenhum aluno encontrado com esse nome.")
        else:
            st.error("Informe o nome do aluno.")