# Trabalho 6 - Boxplot with Whiskers com a base de dados Gapminder
# Comparação do PIB per capita entre continentes em 2007

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Carregar a base de dados Gapminder (vem incluída no plotly)
df = px.data.gapminder()

# Usar apenas o ano de 2007 (ano mais recente da base)
# Assim evitamos repetir o mesmo país em vários anos.
df_2007 = df[df["year"] == 2007].copy()

# Traduzir os nomes dos continentes para português numa nova coluna
traducao = {
    "Asia": "Ásia",
    "Europe": "Europa",
    "Africa": "África",
    "Americas": "Américas",
    "Oceania": "Oceânia",
}
df_2007["continent_pt"] = df_2007["continent"].map(traducao)

# Criar a variável logarítmica do PIB per capita
# (os valores variam muito entre países, por isso usamos log10)
df_2007["log_gdpPercap"] = np.log10(df_2007["gdpPercap"])

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))
print("Continentes existentes em 2007:", list(df_2007["continent_pt"].unique()))

nulos = df_2007[["gdpPercap", "log_gdpPercap", "continent_pt"]].isnull().sum()
print("Valores nulos em gdpPercap, log_gdpPercap e continent_pt:")
print(nulos)
if nulos.sum() > 0:
    df_2007 = df_2007.dropna(subset=["gdpPercap", "log_gdpPercap", "continent_pt"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Ordem dos continentes no gráfico
ordem_continentes = ["África", "Ásia", "Américas", "Europa", "Oceânia"]

# Medianas por continente
mediana_log = df_2007.groupby("continent_pt")["log_gdpPercap"].median().reindex(ordem_continentes)
mediana_original = df_2007.groupby("continent_pt")["gdpPercap"].median().round(2).reindex(ordem_continentes)

print()
print("Mediana do log10 do PIB per capita por continente:")
print(mediana_log)
print()
print("Mediana do PIB per capita original por continente:")
print(mediana_original)

# Criar o Boxplot with Whiskers
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df_2007,
    x="continent_pt",
    y="log_gdpPercap",
    hue="continent_pt",   # define uma cor por continente
    order=ordem_continentes,
    hue_order=ordem_continentes,
    palette="Set2",
    legend=False
)

plt.title("Distribuição do PIB per capita por Continente (2007)")
plt.xlabel("Continente")
plt.ylabel("log10 do PIB per capita")
plt.grid(True, axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

# Criar a pasta Gráfico_06 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_06")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_06_boxplot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a distribuição do PIB per capita por continente em "
    "2007, usando apenas os dados desse ano. O eixo Y está em escala "
    "logarítmica (log10), porque o PIB per capita varia muito entre países. "
    "Cada caixa mostra a mediana, os quartis e os whiskers, e os pontos "
    "fora dos whiskers representam outliers."
)
print()
print(
    "A Europa e a Oceânia apresentam as medianas mais altas, situando-se "
    "no topo do gráfico. As Américas surgem num nível intermédio."
)
print()
print(
    "A África apresenta a mediana mais baixa, seguida da Ásia. A dispersão "
    "(tamanho das caixas e comprimento dos whiskers) e os outliers mostram "
    "que dentro de cada continente também existem diferenças entre países, "
    "sobretudo na Ásia, que tem uma caixa mais alargada."
)
print()
print(
    "No conjunto, observam-se diferenças visíveis entre continentes, tanto "
    "na mediana como na dispersão. Esta leitura é visual e não resulta de "
    "um teste estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do boxplot, observam-se diferenças "
    "aparentes no PIB per capita entre continentes. Assim, os resultados "
    "visuais parecem apoiar H1, embora esta conclusão seja exploratória e "
    "não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()