# Trabalho 5 - Ridgeline Plot com a base de dados Gapminder
# Evolução da distribuição da esperança média de vida ao longo dos anos

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Carregar a base de dados Gapminder (vem incluída no plotly)
df = px.data.gapminder()

# Cópia dos dados para análise (usamos todos os anos, de 1952 a 2007)
dados = df.copy()

# Verificações simples dos dados
print("Número de linhas do dataset original:", len(df))

anos = sorted(dados["year"].unique())
print("Intervalo de anos disponível:", dados["year"].min(), "a", dados["year"].max())
print("Anos usados:", anos)

nulos = dados[["lifeExp", "year"]].isnull().sum()
print("Valores nulos em lifeExp e year:")
print(nulos)
if nulos.sum() > 0:
    dados = dados.dropna(subset=["lifeExp", "year"])
    print("Foram removidos os valores nulos encontrados.")
else:
    print("Não existem valores nulos relevantes.")

# Estatísticas descritivas do primeiro e do último ano
primeiro_ano = anos[0]
ultimo_ano = anos[-1]

media_primeiro = dados[dados["year"] == primeiro_ano]["lifeExp"].mean()
media_ultimo = dados[dados["year"] == ultimo_ano]["lifeExp"].mean()
mediana_primeiro = dados[dados["year"] == primeiro_ano]["lifeExp"].median()
mediana_ultimo = dados[dados["year"] == ultimo_ano]["lifeExp"].median()

print()
print("Média da esperança média de vida em", primeiro_ano, ":", round(media_primeiro, 2))
print("Média da esperança média de vida em", ultimo_ano, ":", round(media_ultimo, 2))
print("Mediana da esperança média de vida em", primeiro_ano, ":", round(mediana_primeiro, 2))
print("Mediana da esperança média de vida em", ultimo_ano, ":", round(mediana_ultimo, 2))

# Criar o Ridgeline Plot
# Ideia: um subplot por ano, todos com o mesmo eixo X, sobrepostos verticalmente.
n = len(anos)
x_min = dados["lifeExp"].min()
x_max = dados["lifeExp"].max()
cores = sns.color_palette("viridis", n)

fig, axes = plt.subplots(n, 1, figsize=(10, 9), sharex=True)

for i, ano in enumerate(anos):
    ax = axes[i]
    subset = dados[dados["year"] == ano]

    # curva de densidade da esperança média de vida nesse ano
    sns.kdeplot(
        data=subset,
        x="lifeExp",
        ax=ax,
        fill=True,
        color=cores[i],
        alpha=0.8,
        linewidth=1,
        cut=0
    )

    # mesmo limite no eixo X para todos os anos
    ax.set_xlim(x_min - 2, x_max + 2)

    # esconder o eixo Y e as bordas para parecer um Ridgeline
    ax.set_ylabel("")
    ax.set_yticks([])
    ax.set_xlabel("")
    for lado in ["left", "right", "top"]:
        ax.spines[lado].set_visible(False)
    if i < n - 1:
        ax.spines["bottom"].set_visible(False)
        ax.tick_params(bottom=False)
    ax.patch.set_alpha(0)

    # colocar o ano como label em cada linha
    ax.text(x_min - 1, 0, str(ano), ha="right", va="bottom", fontsize=9)

# reduzir o espaço vertical para as curvas se sobreporem ligeiramente
fig.subplots_adjust(hspace=-0.4)

axes[-1].set_xlabel("Esperança média de vida")
fig.suptitle("Evolução da Distribuição da Esperança Média de Vida (1952-2007)", y=0.93)
fig.text(0.04, 0.5, "Ano", rotation=90, va="center")

# Criar a pasta Gráfico_05 dentro da pasta do próprio trabalho
pasta_atual = os.path.dirname(os.path.abspath(__file__))
pasta_outputs = os.path.join(pasta_atual, "Gráfico_05")
if not os.path.exists(pasta_outputs):
    os.makedirs(pasta_outputs)

# Guardar a imagem
caminho_imagem = os.path.join(pasta_outputs, "trabalho_05_ridgeline_plot.png")
plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
print()
print("Imagem guardada em:", caminho_imagem)

# Interpretação e conclusão (impressas antes do plt.show())
print()
print("=== Interpretação do gráfico ===")
print(
    "O gráfico mostra a evolução da distribuição da esperança média de vida "
    "ao longo dos anos. Foram usados dados de 1952 a 2007 e cada curva "
    "representa a distribuição da esperança média de vida num determinado "
    "ano."
)
print()
print(
    "Ao longo do tempo, as curvas deslocam-se progressivamente para a "
    "direita, ou seja, para valores mais altos. Isto sugere um aumento "
    "geral da esperança média de vida ao longo das décadas."
)
print()
print(
    "Nos primeiros anos, a distribuição estava mais centrada em valores "
    "mais baixos e mais espalhada; nos anos mais recentes, concentra-se em "
    "valores mais altos. Esta leitura é visual e exploratória e não resulta "
    "de um teste estatístico formal."
)
print()
print("=== Conclusão ===")
print(
    "Com base na análise visual do Ridgeline Plot, observa-se uma "
    "deslocação progressiva da distribuição da esperança média de vida para "
    "valores mais elevados ao longo dos anos. Assim, os resultados visuais "
    "parecem apoiar H1, embora esta conclusão seja exploratória e não "
    "resulte de um teste estatístico formal."
)

# Mostrar o gráfico no ecrã (fica no fim do código)
plt.show()