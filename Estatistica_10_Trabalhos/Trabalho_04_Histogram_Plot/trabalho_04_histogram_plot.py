# Trabalho 4 - Histograma com a base de dados Gapminder
# Distribuição da esperança média de vida dos países em 2007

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

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))

nulos = df_2007["lifeExp"].isnull().sum()
print("Valores nulos em lifeExp:", nulos)
if nulos > 0:
    df_2007 = df_2007.dropna(subset=["lifeExp"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Estatísticas descritivas simples (apoiam a interpretação, não são teste formal)
media = df_2007["lifeExp"].mean()
mediana = df_2007["lifeExp"].median()
minimo = df_2007["lifeExp"].min()
maximo = df_2007["lifeExp"].max()
desvio = df_2007["lifeExp"].std()

print()
print("Estatísticas descritivas da esperança média de vida (2007):")
print("Média:", round(media, 2))
print("Mediana:", round(mediana, 2))
print("Mínimo:", round(minimo, 2))
print("Máximo:", round(maximo, 2))
print("Desvio-padrão:", round(desvio, 2))

# Criar o Histograma
plt.figure(figsize=(10, 6))
sns.histplot(
    data=df_2007,
    x="lifeExp",
    bins=15,
    kde=True,            # linha de densidade por cima das barras
    color="steelblue",
    edgecolor="white"
)

plt.title("Distribuição da Esperança Média de Vida dos Países (2007)")
plt.xlabel("Esperança média de vida")
plt.ylabel("Número de países")
plt.grid(True, linestyle="--", alpha=0.3)
plt.tight_layout()

# Criar a pasta Gráfico_04 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_04")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_04_histogram_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O histograma mostra a distribuição da esperança média de vida dos "
    "países em 2007. O eixo X representa os anos de esperança média de vida "
    "e o eixo Y o número de países em cada intervalo."
)
print()
print(
    "A maior parte dos países concentra-se em valores altos, sobretudo "
    "entre cerca de 70 e 80 anos, onde se encontra a barra mais elevada. "
    "Existe ainda um grupo de países com valores mais baixos, entre cerca "
    "de 40 e 60 anos."
)
print()
print(
    "Os valores mais baixos rondam os 40 anos e os mais altos aproximam-se "
    "dos 82 anos. A distribuição não parece uniforme, pois há uma clara "
    "concentração nos valores mais altos e uma cauda de países com valores "
    "mais baixos."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do histograma, observa-se que a esperança "
    "média de vida dos países se concentra em determinados intervalos. "
    "Assim, os resultados visuais parecem apoiar H1, embora esta conclusão "
    "seja exploratória e não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()