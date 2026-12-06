# Trabalho 1 - Violin Plot com a base de dados Gapminder
# Análise da esperança média de vida por continente em 2007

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

# Traduzir os nomes dos continentes para português
mapa_continentes = {
    "Asia": "Ásia",
    "Europe": "Europa",
    "Africa": "África",
    "Americas": "Américas",
    "Oceania": "Oceânia"
}

df_2007["continent_pt"] = df_2007["continent"].map(mapa_continentes)

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))
print("Número de linhas após filtrar 2007:", len(df_2007))
print("Continentes existentes em 2007:", list(df_2007["continent_pt"].unique()))

# Confirmar valores nulos nas variáveis que vamos usar
nulos = df_2007[["continent_pt", "lifeExp"]].isnull().sum()
print("Valores nulos em continent_pt e lifeExp:")
print(nulos)

if nulos.sum() > 0:
    df_2007 = df_2007.dropna(subset=["continent_pt", "lifeExp"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes em continent_pt e lifeExp.")

# Criar o Violin Plot
plt.figure(figsize=(10, 6))
sns.violinplot(
    data=df_2007,
    x="continent_pt",
    y="lifeExp",
    hue="continent_pt",   # define uma cor por continente
    palette="Set2",       # cores suaves
    legend=False,         # não precisamos de legenda (o eixo X já identifica)
    inner="box"           # mostra a mediana e os quartis dentro de cada violino
)

plt.title("Distribuição da Esperança Média de Vida por Continente (2007)")
plt.xlabel("Continente")
plt.ylabel("Esperança média de vida")
plt.tight_layout()

# Criar a pasta Gráfico_01 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_grafico = os.path.join(pasta_atual, "Gráfico_01")
if not os.path.exists(pasta_grafico):
    os.makedirs(pasta_grafico)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_grafico, "trabalho_01_violin_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (em português, para copiar para o Word)
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a distribuição da esperança média de vida em 2007, "
    "separada por continente. A largura de cada violino indica onde se "
    "concentram mais países, e a caixa interior mostra a mediana e os quartis."
)
print()
print(
    "A Oceânia e a Europa apresentam os valores mais elevados de esperança "
    "média de vida. A Europa tem uma distribuição concentrada em valores "
    "altos (a maioria dos países acima dos 75 anos). A Oceânia surge com o "
    "valor mais elevado, mas convém notar que em 2007 só está representada "
    "por dois países (Austrália e Nova Zelândia), pelo que o seu violino é "
    "muito estreito e pouco representativo."
)
print()
print(
    "A África apresenta claramente os valores mais baixos e a distribuição "
    "mais alargada, indo desde valores muito baixos até valores intermédios. "
    "Isto reflete grandes diferenças entre os países africanos."
)
print()
print(
    "A Ásia e as Américas situam-se em níveis intermédios. A Ásia mostra uma "
    "grande dispersão, com países desde valores baixos até aos mais altos."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do gráfico, observam-se diferenças aparentes "
    "na distribuição da esperança média de vida entre continentes. Assim, os "
    "resultados visuais parecem apoiar H1, embora esta conclusão seja "
    "exploratória e não resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã
plt.show()