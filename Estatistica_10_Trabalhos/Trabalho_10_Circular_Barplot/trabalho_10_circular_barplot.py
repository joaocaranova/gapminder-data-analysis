# Trabalho 10 - Circular Barplot com a base de dados Gapminder
# Esperança média de vida média por continente em 2007 (gráfico polar)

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

# Verificações iniciais
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))
print("Continentes existentes em 2007:", list(df_2007["continent_pt"].unique()))

# Excluir a Oceânia (queremos apenas 4 continentes)
df_4 = df_2007[df_2007["continent_pt"] != "Oceânia"].copy()

# Ordem dos quatro continentes a usar no gráfico e nas estatísticas
ordem = ["África", "Ásia", "Américas", "Europa"]

print("Continentes usados no gráfico:", ordem)
print("Número de países por continente:")
print(df_4["continent_pt"].value_counts().reindex(ordem))

nulos = df_4[["lifeExp", "continent_pt"]].isnull().sum()
print("Valores nulos em lifeExp e continent_pt:")
print(nulos)
if nulos.sum() > 0:
    df_4 = df_4.dropna(subset=["lifeExp", "continent_pt"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Calcular a esperança média de vida média por continente (na ordem definida)
medias = df_4.groupby("continent_pt")["lifeExp"].mean().reindex(ordem)
print()
print("Média da esperança média de vida por continente:")
print(medias.round(2))

# Criar o Circular Barplot (gráfico polar)
valores = medias.values
n = len(ordem)

# um ângulo para cada continente, distribuídos à volta do círculo
angulos = np.linspace(0, 2 * np.pi, n, endpoint=False)
largura = 2 * np.pi / n * 0.8
cores = sns.color_palette("Set2", n)

fig = plt.figure(figsize=(8, 8))
ax = plt.subplot(111, polar=True)
ax.set_theta_offset(np.pi / 2)   # começar no topo
ax.set_theta_direction(-1)       # sentido dos ponteiros do relógio

# o comprimento de cada barra representa a média da esperança de vida
ax.bar(angulos, valores, width=largura, color=cores, edgecolor="white", alpha=0.9)

# nomes dos continentes à volta do gráfico
ax.set_xticks(angulos)
ax.set_xticklabels(ordem, fontsize=11)

# esconder os números radiais para o gráfico ficar mais limpo
ax.set_yticklabels([])
ax.set_ylim(0, max(valores) + 12)

# valor médio junto a cada barra, com 1 casa decimal
for ang, val in zip(angulos, valores):
    ax.text(ang, val + 4, f"{val:.1f}", ha="center", va="center",
            fontsize=11, fontweight="bold")

plt.title("Média da Esperança Média de Vida por Continente (2007)", pad=20)
plt.tight_layout()

# Criar a pasta Gráfico_10 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_10")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_10_circular_barplot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a média da esperança média de vida por continente em "
    "2007, num formato circular. Cada barra representa um continente e o "
    "seu comprimento representa o valor médio da esperança média de vida."
)
print()
print(
    "Foram analisados quatro continentes: África, Ásia, Américas e Europa. "
    "A Oceânia foi excluída porque o gráfico deve ter 4 grupos e porque em "
    "2007 está representada apenas por dois países."
)
print()
print(
    "A Europa apresenta a maior média de esperança média de vida, seguida das "
    "Américas e da Ásia. A África apresenta o valor mais baixo. Observam-se "
    "assim diferenças visíveis entre os quatro continentes analisados."
)
print()
print(
    "Esta leitura é visual e não resulta de um teste estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do Circular Barplot, observam-se diferenças "
    "aparentes na esperança média de vida média entre os quatro continentes "
    "analisados. Assim, os resultados visuais parecem apoiar H1, embora esta "
    "conclusão seja exploratória e não resulte de um teste estatístico "
    "formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()