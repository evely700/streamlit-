import streamlit as st
import pandas as pd

def Read(cursor, conexao):
    st.subheader("Consultar Alunos")

    st.write("Relatório de Alunos Matriculados")

    comando = 'SELECT * FROM alunos'
    cursor.execute(comando)

    resultado = cursor.fetchall()

    # Pega automaticamente os nomes das colunas do MySQL
    colunas = [coluna[0] for coluna in cursor.description]

    # Cria a tabela
    df = pd.DataFrame(resultado, columns=colunas)

    # Formata a data de nascimento
    if "nascimento" in df.columns:
        df["nascimento"] = pd.to_datetime(
            df["nascimento"]
        ).dt.strftime("%d/%m/%Y")

    st.dataframe(df, hide_index=True)
