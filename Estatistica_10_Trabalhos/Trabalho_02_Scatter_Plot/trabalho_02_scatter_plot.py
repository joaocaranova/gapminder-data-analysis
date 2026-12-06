# Trabalho 2 - Scatter Plot com a base de dados Gapminder
# Relação entre o PIB per capita e a esperança média de vida em 2007

import os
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

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))
print("Continentes existentes em 2007:", list(df_2007["continent_pt"].unique()))

nulos = df_2007[["gdpPercap", "lifeExp", "continent_pt"]].isnull().sum()
print("Valores nulos em gdpPercap, lifeExp e continent_pt:")
print(nulos)

if nulos.sum() > 0:
    df_2007 = df_2007.dropna(subset=["gdpPercap", "lifeExp", "continent_pt"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Criar o Scatter Plot
ax = sns.scatterplot(
    data=df_2007,
    x="gdpPercap",
    y="lifeExp",
    hue="continent_pt",   # cor dos pontos por continente
    palette="Set2",
    s=60,
    alpha=0.75,
    edgecolor="white"
)

# Escala logarítmica no eixo X (o PIB per capita varia muito entre países)
plt.xscale("log")

plt.title("Relação entre PIB per capita e Esperança Média de Vida (2007)")
plt.xlabel("PIB per capita (escala logarítmica)")
plt.ylabel("Esperança média de vida")
ax.legend(title="Continente")
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()

# Criar a pasta Gráfico_02 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_02")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_02_scatter_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a relação entre o PIB per capita e a esperança média "
    "de vida em 2007, em que cada ponto representa um país e a cor indica o "
    "continente. O eixo X está em escala logarítmica, porque o PIB per "
    "capita varia muito entre países e essa escala permite visualizar "
    "melhor as diferenças."
)
print()
print(
    "De forma geral, os países com maior PIB per capita tendem a apresentar "
    "maior esperança média de vida, situando-se na parte superior direita "
    "do gráfico (sobretudo países europeus e da Oceânia)."
)
print()
print(
    "Os países com PIB per capita mais baixo apresentam maior variação na "
    "esperança média de vida e, em muitos casos, valores mais baixos. Este "
    "padrão é especialmente visível nos países africanos, que se concentram "
    "à esquerda do gráfico."
)
print()
print(
    "A relação aparenta ser positiva, ou seja, a esperança média de vida "
    "parece aumentar à medida que o PIB per capita aumenta. Ainda assim, "
    "esta observação não deve ser tratada como prova estatística formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do gráfico, observa-se uma tendência "
    "aparente de aumento da esperança média de vida à medida que o PIB per "
    "capita aumenta. Assim, os resultados visuais parecem apoiar H1, embora "
    "esta conclusão seja exploratória e não resulte de um teste estatístico "
    "formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()