# Trabalho 7 - Beeswarm Plot com a base de dados Gapminder
# Comparação da esperança média de vida entre continentes em 2007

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

# Ordem dos continentes a usar no gráfico e nas estatísticas
ordem = ["África", "Ásia", "Américas", "Europa", "Oceânia"]

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))
print("Continentes existentes em 2007:", list(df_2007["continent_pt"].unique()))

nulos = df_2007[["lifeExp", "continent_pt"]].isnull().sum()
print("Valores nulos em lifeExp e continent_pt:")
print(nulos)
if nulos.sum() > 0:
    df_2007 = df_2007.dropna(subset=["lifeExp", "continent_pt"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Mediana e média por continente (na ordem definida)
mediana = df_2007.groupby("continent_pt")["lifeExp"].median().reindex(ordem).round(2)
media = df_2007.groupby("continent_pt")["lifeExp"].mean().reindex(ordem).round(2)

print()
print("Mediana da esperança média de vida por continente:")
print(mediana)
print()
print("Média da esperança média de vida por continente:")
print(media)

# Criar o Beeswarm Plot
plt.figure(figsize=(10, 6))
sns.swarmplot(
    data=df_2007,
    x="continent_pt",
    y="lifeExp",
    order=ordem,
    hue="continent_pt",   # uma cor por continente
    hue_order=ordem,
    palette="Set2",
    legend=False,
    size=4
)

plt.title("Distribuição da Esperança Média de Vida por Continente (2007)")
plt.xlabel("Continente")
plt.ylabel("Esperança média de vida")
plt.grid(True, axis="y", linestyle="--", alpha=0.3)
plt.tight_layout()

# Criar a pasta Gráfico_07 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_07")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_07_beeswarm_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a distribuição da esperança média de vida por "
    "continente em 2007, usando apenas os dados desse ano. Cada ponto "
    "representa um país, o que permite ver a dispersão real dos países "
    "dentro de cada continente."
)
print()
print(
    "A Europa e a Oceânia apresentam os valores mais altos de esperança "
    "média de vida, com os pontos concentrados na parte superior do "
    "gráfico. As Américas surgem num nível intermédio a alto."
)
print()
print(
    "A África apresenta os valores mais baixos e também a maior dispersão, "
    "com países desde cerca de 40 anos até valores mais altos. A Ásia "
    "também mostra alguma dispersão, situando-se num nível intermédio."
)
print()
print(
    "No conjunto, observam-se diferenças visíveis entre continentes, tanto "
    "na posição dos pontos como na dispersão. Esta leitura é visual e não "
    "resulta de um teste estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do Beeswarm Plot, observam-se diferenças "
    "aparentes na esperança média de vida entre continentes. Assim, os "
    "resultados visuais parecem apoiar H1, embora esta conclusão seja "
    "exploratória e não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()