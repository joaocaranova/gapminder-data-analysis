# Trabalho 8 - 2D Density Chart com a base de dados Gapminder
# Concentração de observações entre PIB per capita e esperança média de vida

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Carregar a base de dados Gapminder (vem incluída no plotly)
df = px.data.gapminder()

# Cópia dos dados para análise (usamos todos os anos, de 1952 a 2007)
dados = df.copy()

# Criar a variável logarítmica do PIB per capita
# (os valores variam muito entre países, por isso usamos log10)
dados["log_gdpPercap"] = np.log10(dados["gdpPercap"])

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas usadas na análise:", len(dados))
print("Intervalo de anos usado:", dados["year"].min(), "a", dados["year"].max())

nulos = dados[["gdpPercap", "log_gdpPercap", "lifeExp"]].isnull().sum()
print("Valores nulos em gdpPercap, log_gdpPercap e lifeExp:")
print(nulos)
if nulos.sum() > 0:
    dados = dados.dropna(subset=["gdpPercap", "log_gdpPercap", "lifeExp"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

print()
print("Mínimo e máximo de log_gdpPercap:",
      round(dados["log_gdpPercap"].min(), 2), "a", round(dados["log_gdpPercap"].max(), 2))
print("Mínimo e máximo de lifeExp:",
      round(dados["lifeExp"].min(), 2), "a", round(dados["lifeExp"].max(), 2))

# Criar o 2D Density Chart
plt.figure(figsize=(10, 6))

# densidade 2D preenchida
sns.kdeplot(
    data=dados,
    x="log_gdpPercap",
    y="lifeExp",
    fill=True,
    cmap="mako",
    levels=12,
    thresh=0.05,
    cbar=True,
    cbar_kws={"label": "Densidade"}
)

# pontos reais por cima, com baixa opacidade, para mostrar as observações
plt.scatter(dados["log_gdpPercap"], dados["lifeExp"], color="black", s=8, alpha=0.12)

plt.title("Concentração entre PIB per capita e Esperança Média de Vida (1952-2007)")
plt.xlabel("log10 do PIB per capita")
plt.ylabel("Esperança média de vida")
plt.tight_layout()

# Criar a pasta Gráfico_08 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_08")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_08_2d_density_chart.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a concentração de observações entre o PIB per capita "
    "e a esperança média de vida. Foram usados dados de 1952 a 2007, pelo "
    "que cada observação corresponde a um país num determinado ano. O eixo "
    "X usa log10 do PIB per capita."
)
print()
print(
    "As zonas com cor mais intensa indicam maior concentração de observações. "
    "Existe uma faixa onde os dados se concentram, o que parece indicar "
    "padrões na relação entre o PIB per capita e a esperança média de vida."
)
print()
print(
    "Nos valores mais baixos de PIB per capita, a esperança média de vida "
    "apresenta maior variação. Nos valores mais altos de PIB per capita, as "
    "observações tendem a concentrar-se em valores de esperança média de "
    "vida mais elevados."
)
print()
print(
    "Esta leitura é visual e exploratória e não resulta de um teste "
    "estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do 2D Density Chart, observam-se zonas de "
    "maior concentração de observações em determinados níveis de PIB per "
    "capita e esperança média de vida. Assim, os resultados visuais parecem "
    "apoiar H1, embora esta conclusão seja exploratória e não resulte de um "
    "teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()