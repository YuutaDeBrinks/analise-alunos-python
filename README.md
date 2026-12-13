# Análise de notas de alunos com Python e Pandas

Projeto de prática de análise exploratória de dados, feito durante meus
estudos de Python, NumPy e Pandas.

## O que o projeto faz
- Lê um arquivo CSV com notas e faltas de alunos
- Limpa os dados e calcula a média de cada aluno
- Resume o desempenho por curso (quantidade de alunos, média geral, faltas)
- Identifica alunos em risco: média abaixo de 6 ou 8 faltas ou mais

## Como rodar
```bash
pip install pandas
python analise_alunos.py
```

## Arquivos
- `analise_alunos.py` — código da análise
- `alunos.csv` — dados de exemplo usados na prática

## O que aprendi
Leitura e limpeza de CSV com Pandas, criação de colunas calculadas,
agrupamento com `groupby`, filtros com condições e apresentação de
resultados de forma legível no terminal.
