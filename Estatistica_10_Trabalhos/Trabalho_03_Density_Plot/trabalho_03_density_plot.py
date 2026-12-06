# Trabalho 3 - Density Plot com a base de dados Gapminder
# Distribuição do PIB per capita por continente (1952-2007)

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

# Traduzir os nomes dos continentes para português numa nova coluna
traducao = {
    "Asia": "Ásia",
    "Europe": "Europa",
    "Africa": "África",
    "Americas": "Américas",
    "Oceania": "Oceânia",
}
dados["continent_pt"] = dados["continent"].map(traducao)

# Criar a variável logarítmica do PIB per capita
# (os valores variam muito entre países, por isso usamos log10)
dados["log_gdpPercap"] = np.log10(dados["gdpPercap"])

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas usadas na análise:", len(dados))
print("Intervalo de anos usado:", dados["year"].min(), "a", dados["year"].max())
print("Continentes existentes:", list(dados["continent_pt"].unique()))

nulos = dados[["gdpPercap", "log_gdpPercap", "continent_pt"]].isnull().sum()
print("Valores nulos em gdpPercap, log_gdpPercap e continent_pt:")
print(nulos)

if nulos.sum() > 0:
    dados = dados.dropna(subset=["gdpPercap", "log_gdpPercap", "continent_pt"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Criar o Density Plot
plt.figure(figsize=(10, 6))
ax = sns.kdeplot(
    data=dados,
    x="log_gdpPercap",
    hue="continent_pt",   # uma curva de densidade por continente
    fill=True,            # preenche as curvas
    common_norm=False,    # cada continente tem a sua própria escala
    alpha=0.3,            # transparência para não ficarem demasiado sobrepostas
    linewidth=1.5,
    palette="Set2"
)

plt.title("Distribuição do PIB per capita por Continente (1952-2007)")
plt.xlabel("log10 do PIB per capita")
plt.ylabel("Densidade")
legenda = ax.get_legend()
if legenda is not None:
    legenda.set_title("Continente")
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()

# Criar a pasta Gráfico_03 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_03")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_03_density_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a distribuição do PIB per capita por continente, em "
    "escala logarítmica (log10). Foram usados dados de 1952 a 2007, pelo "
    "que cada observação corresponde a um país num determinado ano. Cada "
    "curva representa a forma da distribuição num continente."
)
print()
print(
    "A Europa e a Oceânia concentram-se em valores mais altos de PIB per "
    "capita, com curvas deslocadas para a direita. As Américas situam-se "
    "num nível intermédio a alto."
)
print()
print(
    "A África concentra-se claramente em valores mais baixos, com a curva "
    "deslocada para a esquerda. A Ásia apresenta uma distribuição mais "
    "alargada, com observações que vão desde valores baixos até valores "
    "elevados."
)
print()
print(
    "No conjunto, as distribuições aparentam ser diferentes entre "
    "continentes, tanto na posição como na forma. Ainda assim, esta "
    "observação não deve ser tratada como prova estatística formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do gráfico, observam-se diferenças "
    "aparentes na distribuição do PIB per capita entre continentes. Assim, "
    "os resultados visuais parecem apoiar H1, embora esta conclusão seja "
    "exploratória e não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()