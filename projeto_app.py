import pandas as pd
import plotly.express as px
from dash import Dash, html, dcc

# 1. Leia o arquivo 'ecommerce_estatistica.csv' dentro de um dataframe
import os
import pandas as pd

# Localiza automaticamente a pasta onde o projeto_app.py está salvo
diretorio_atual = os.path.dirname(os.path.abspath(__file__))
caminho_csv = os.path.join(diretorio_atual, 'ecommerce_estatistica.csv')

df = pd.read_csv(caminho_csv)

# 2. Crie os gráficos usando Plotly Express (substitua pelos nomes reais das colunas do seu CSV)
# Exemplo 1: Histograma (ex: distribuição de Precos ou notas)
fig_hist = px.histogram(
    df, 
    x='Preco',  # <-- Ajuste para o nome exato da coluna no seu CSV
    title='Distribuição de Precos'
)

# Exemplo 2: Gráfico de Dispersão (ex: relação entre duas variáveis numéricas)
fig_scatter = px.scatter(
    df, 
    x='Preco',          # <-- Ajuste a coluna
    y='Qtd_Vendidos',   # <-- Ajuste a coluna
    title='Relação entre Preco e Quantidade Vendida'
)

# Exemplo 3: Gráfico de Barras (ex: contagem ou média por categoria/marca)
fig_bar = px.bar(
    df, 
    x='Marca',          # <-- Ajuste a coluna
    y='Nota',           # <-- Ajuste a coluna
    title='Avaliação por Marca'
)

# 3. Inicialize a aplicação Dash
app = Dash(_name_)

# 4. Defina o layout da página web
app.layout = html.Div(children=[
    html.H1(
        children='Dashboard de Análise - E-commerce',
        style={'textAlign': 'center', 'fontFamily': 'Arial'}
    ),
    
    html.P(
        children='Visualização interativa dos dados estatísticos de e-commerce.',
        style={'textAlign': 'center', 'fontFamily': 'Arial'}
    ),

    # Renderizando os gráficos na tela
    dcc.Graph(id='grafico-histograma', figure=fig_hist),
    dcc.Graph(id='grafico-dispersao', figure=fig_scatter),
    dcc.Graph(id='grafico-barras', figure=fig_bar)
])

# 5. Execute o servidor local
if _name_ == '_main_':
    app.run(debug=True)