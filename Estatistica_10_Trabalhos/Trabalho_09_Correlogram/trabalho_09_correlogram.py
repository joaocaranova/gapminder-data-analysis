# Trabalho 9 - Correlogram com a base de dados Gapminder
# Correlações entre variáveis económicas e demográficas (1952-2007)

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# para a matriz de correlação aparecer completa no terminal
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

# Carregar a base de dados Gapminder (vem incluída no plotly)
df = px.data.gapminder()

# Cópia dos dados para análise (usamos todos os anos, de 1952 a 2007)
dados = df.copy()

# Criar as variáveis logarítmicas (PIB per capita e população têm valores muito diferentes)
dados["log_gdpPercap"] = np.log10(dados["gdpPercap"])
dados["log_pop"] = np.log10(dados["pop"])

# Selecionar as variáveis numéricas a usar no Correlogram
colunas = ["year", "lifeExp", "gdpPercap", "pop", "log_gdpPercap", "log_pop"]
dados_corr = dados[colunas].copy()

# Renomear as variáveis para português (aparecem assim no gráfico)
nomes_pt = {
    "year": "Ano",
    "lifeExp": "Esperança média de vida",
    "gdpPercap": "PIB per capita",
    "pop": "População",
    "log_gdpPercap": "log10 do PIB per capita",
    "log_pop": "log10 da população",
}
dados_corr = dados_corr.rename(columns=nomes_pt)

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Intervalo de anos usado:", dados["year"].min(), "a", dados["year"].max())
print("Variáveis usadas no Correlogram:", list(dados_corr.columns))

nulos = dados_corr.isnull().sum()
print("Valores nulos nas variáveis usadas:")
print(nulos)
if nulos.sum() > 0:
    dados_corr = dados_corr.dropna()
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Calcular a matriz de correlação de Pearson (estatística descritiva)
matriz = dados_corr.corr(method="pearson")

print()
print("Matriz de correlação (arredondada a 2 casas decimais):")
print(matriz.round(2))

print()
print("Correlação entre log10 do PIB per capita e esperança média de vida:",
      round(matriz.loc["log10 do PIB per capita", "Esperança média de vida"], 2))
print("Correlação entre ano e esperança média de vida:",
      round(matriz.loc["Ano", "Esperança média de vida"], 2))
print("Correlação entre log10 da população e esperança média de vida:",
      round(matriz.loc["log10 da população", "Esperança média de vida"], 2))

# Criar o Correlogram (heatmap da matriz de correlação)
plt.figure(figsize=(11, 8))
sns.heatmap(
    matriz,
    annot=True,          # mostra os valores dentro das células
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1, vmax=1,     # escala de -1 a 1
    center=0,            # centro em 0
    square=True,
    linewidths=0.5,
    annot_kws={"size": 9},
    cbar_kws={"label": "Correlação"}
)

plt.title("Correlação entre Variáveis Económicas e Demográficas", pad=20)
plt.xticks(rotation=45, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()

# Criar a pasta Gráfico_09 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_09")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_09_correlogram.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O Correlogram mostra as correlações entre as variáveis económicas e "
    "demográficas, usando dados de 1952 a 2007. Cada célula indica a "
    "correlação de Pearson entre duas variáveis. As correlações variam "
    "entre -1 e 1."
)
print()
print(
    "Valores próximos de 1 indicam correlação positiva forte; valores "
    "próximos de -1 indicam correlação negativa forte; valores próximos de "
    "0 indicam ausência de relação linear forte."
)
print()
print(
    "A esperança média de vida tende a apresentar correlação positiva com o "
    "PIB per capita, sendo essa relação mais forte quando o PIB per capita "
    "é usado em escala logarítmica (log10). A relação com a população "
    "aparenta ser mais fraca."
)
print()
print(
    "Esta leitura é visual e descritiva e não resulta de um teste "
    "estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do Correlogram, observam-se correlações "
    "aparentes entre algumas variáveis económicas e demográficas. Assim, os "
    "resultados visuais parecem apoiar H1, embora esta conclusão seja "
    "exploratória e não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()