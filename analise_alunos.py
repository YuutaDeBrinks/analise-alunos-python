"""Análise exploratória de notas de alunos com Pandas.

Projeto de prática: lê um CSV, limpa os dados, calcula a média de cada
aluno, resume o desempenho por curso e mostra quem está em risco
(média abaixo de 6 ou muitas faltas).
"""
import pandas as pd


def carregar(caminho="alunos.csv"):
    df = pd.read_csv(caminho)
    df = df.dropna()
    df["media"] = (df["nota1"] + df["nota2"]) / 2
    return df


def resumo_por_curso(df):
    return df.groupby("curso").agg(
        alunos=("nome", "count"),
        media_geral=("media", "mean"),
        faltas_media=("faltas", "mean"),
    ).round(2)


def alunos_em_risco(df):
    return df[(df["media"] < 6) | (df["faltas"] >= 8)][
        ["nome", "curso", "media", "faltas"]
    ]


if __name__ == "__main__":
    dados = carregar()
    print("Primeiras linhas:")
    print(dados.head())
    print("\nResumo por curso:")
    print(resumo_por_curso(dados))
    print("\nAlunos em risco:")
    print(alunos_em_risco(dados).to_string(index=False))
