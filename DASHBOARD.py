import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- CACHE ----------------
@st.cache_data
def carregar_dados():
    faturamento = pd.read_csv('faturamento.csv')
    contagem_atores = pd.read_csv('contagem_atores.csv')
    genero_rentavel = pd.read_csv('genero_rentavel.csv')
    votado_top5 = pd.read_csv('votado_top5.csv')
    generos_meta = pd.read_csv('generos_meta.csv')
    genre_stats = pd.read_csv('genre_stats.csv')
    return faturamento, contagem_atores, genero_rentavel, votado_top5, generos_meta, genre_stats

faturamento, contagem_atores, genero_rentavel, votado_top5, generos_meta, genre_stats = carregar_dados()

# ---------------- AJUSTES INICIAIS ----------------
contagem_atores = contagem_atores.head()
votado_top5.rename(columns={'Series_Title': 'Série', 'Noofvotes': 'Número de Votos'}, inplace=True)

genero_rentavel.rename(columns={'Genre': 'Gênero', 'Faturamento_Total': 'Faturamento Médio'}, inplace=True)
generos_meta = generos_meta.head()

# Configuração de layout
st.set_page_config(layout='wide')
st.title('Dashboard de Filmes 🎬')


valor = faturamento['Faturamento'][0]
if valor >= 1_000_000_000:
    exibicao = f"R$ {valor/1_000_000_000:.2f} Bi"
elif valor >= 1_000_000:
    exibicao = f"R$ {valor/1_000_000:.2f} Mi"
else:
    exibicao = f"R$ {valor:,.2f}"

st.metric("Faturamento", exibicao)

# ---------------- ABA 1 ----------------
aba1, aba2 = st.tabs(['Filmes', 'Filmes Calculados'])

with aba1:
    coluna1, coluna2 = st.columns(2)


    with coluna1:
        fig = px.bar(
            contagem_atores,
            x='Ator',
            y='Quantidade',
            color='Quantidade',
            text='Quantidade',
            color_continuous_scale='Viridis'
        )
        fig.update_traces(textposition='inside', textfont=dict(color='white', size=14))
        fig.update_layout(
            title_text='🎭 Atores com mais filmes',
            title_x=0.5,
            xaxis_title=None,
            yaxis_title=None,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        st.plotly_chart(fig, use_container_width=True)

    with coluna2:
        fig = px.bar(
            votado_top5,
            x='Série',
            y='Número de Votos',
            color='Número de Votos',
            text='Número de Votos',
            color_continuous_scale='Cividis'
        )
        fig.update_traces(textposition='inside', textfont=dict(color='white', size=14))
        fig.update_layout(
            title_text='⭐ Séries mais votadas',
            title_x=0.5,
            xaxis_title=None,
            yaxis_title=None,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            xaxis=dict(tickangle=-25)
        )
        st.plotly_chart(fig, use_container_width=True)

# ---------------- ABA 2 ----------------
with aba2:
    coluna1, coluna2, coluna3 = st.columns(3)

    with coluna1:
        fig = px.bar(
            genero_rentavel,
            x='Gênero',
            y='Faturamento Médio',
            color='Faturamento Médio',
            text='Faturamento Médio',
            color_continuous_scale='Plasma'
        )
        fig.update_traces(textposition='inside', textfont=dict(color='white', size=14))
        fig.update_layout(
            title_text='💰 Gêneros mais rentáveis',
            title_x=0.5,
            xaxis_title=None,
            yaxis_title=None,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        st.plotly_chart(fig, use_container_width=True)

    with coluna2:
        fig = px.bar(
            generos_meta,
            x='Genre',
            y='Meta_score',
            color='Meta_score',
            text='Meta_score',
            color_continuous_scale='Viridis'
        )
        fig.update_traces(textposition='inside', textfont=dict(color='white', size=14))
        fig.update_layout(
            title_text='📊 Gêneros com melhores avaliações',
            title_x=0.5,
            xaxis_title=None,
            yaxis_title=None,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        st.plotly_chart(fig, use_container_width=True)

    with coluna3:
        fig = px.bar(
            genre_stats,
            x='Quantidade',
            y='Porcentagem',
            color='Porcentagem',
            text='Porcentagem',
            color_continuous_scale='Cividis'
        )
        fig.update_traces(
            textposition='inside',
            texttemplate='%{text:.2f}%',
            textfont=dict(color='white', size=14)
        )
        fig.update_layout(
            title_text='📈 Distribuição de Gêneros (%)',
            title_x=0.5,
            xaxis_title='Quantidade',
            yaxis_title='Porcentagem (%)',
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        st.plotly_chart(fig, use_container_width=True)

