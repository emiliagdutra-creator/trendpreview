import streamlit as st
import pandas as pd
import plotly.express as px

# Configuração da página
st.set_page_config(
    page_title="Trend Preview",
    page_icon="📊",
    layout="wide"
)

# Carregar base de dados
df = pd.read_csv("database_vestidos_hering.csv")

# ---------------------------------------------------
# CABEÇALHO DA PLATAFORMA
# ---------------------------------------------------

st.markdown("""
# 📊 Trend Preview  
### Inteligência de tendências para varejo de moda

Plataforma de análise de mercado que identifica **tendências emergentes, saturação de estilos e oportunidades de coleção** para pequenos e médios varejistas de moda.
""")

st.markdown("---")

# ---------------------------------------------------
# COMO FUNCIONA
# ---------------------------------------------------

st.header("Como funciona")

st.markdown("""
A plataforma analisa produtos disponíveis no mercado e identifica **padrões de estilo, ocasião e tendências emergentes**.

Isso ajuda varejistas de moda a:

- identificar tendências antes de saturarem  
- reduzir risco de estoque parado  
- tomar decisões de compra baseadas em dados
""")

# ---------------------------------------------------
# BENEFÍCIOS DA PLATAFORMA
# ---------------------------------------------------

st.markdown("### 🚀 O que você pode descobrir com o Trend Preview")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
**📈 Tendências emergentes**

Identifique estilos que estão começando a aparecer no mercado antes de se tornarem saturados.
""")

with col2:
    st.markdown("""
**⚠ Saturação de mercado**

Descubra quais tendências já estão dominando o mercado e podem gerar estoque parado.
""")

with col3:
    st.markdown("""
**🛍 Planejamento de coleção**

Simule compras e veja a distribuição ideal de produtos para sua coleção.
""")

st.markdown("---")

# Métricas principais
col1, col2, col3 = st.columns(3)

col1.metric("Total de Produtos", len(df))
col2.metric("Tipos de Estilo", df["estilo"].nunique())
col3.metric("Tipos de Tendência", df["tendencia"].nunique())

st.divider()

# Filtros laterais
st.sidebar.header("Filtros")

estilos = st.sidebar.multiselect(
    "Estilo",
    options=df["estilo"].dropna().unique(),
    default=df["estilo"].dropna().unique()
)

ocasioes = st.sidebar.multiselect(
    "Ocasião",
    options=df["ocasiao"].dropna().unique(),
    default=df["ocasiao"].dropna().unique()
)

df_filtrado = df[
    (df["estilo"].isin(estilos)) &
    (df["ocasiao"].isin(ocasioes))
]

# Gráficos
col4, col5 = st.columns(2)

trend_counts = df_filtrado["tendencia"].value_counts().reset_index()
trend_counts.columns = ["tendencia", "quantidade"]

total_produtos = len(df_filtrado)

trend_counts["indice_saturacao"] = (
    trend_counts["quantidade"] / total_produtos
) * 100

def classificar_saturacao(x):
    if x < 20:
        return "Emergente"
    elif x < 40:
        return "Crescendo"
    elif x < 60:
        return "Popular"
    else:
        return "Saturada"

trend_counts["status"] = trend_counts["indice_saturacao"].apply(classificar_saturacao)

st.subheader("Radar de Tendências Emergentes")

fig_emergentes = px.scatter_polar(
    trend_counts,
    r="indice_saturacao",
    theta="tendencia",
    color="status",
    size="quantidade",
    title="Mapa de Oportunidades de Tendência"
)

st.plotly_chart(fig_emergentes, use_container_width=True)

fig_radar = px.line_polar(
    trend_counts,
    r="indice_saturacao",
    theta="tendencia",
    color="status",
    line_close=True,
    title="Radar de Saturação de Tendências"
)

col4.plotly_chart(fig_radar, use_container_width=True)

st.subheader("Ranking de Tendências")

ranking = df_filtrado["tendencia"].value_counts().reset_index()
ranking.columns = ["Tendência", "Número de Produtos"]

st.dataframe(ranking)

st.subheader("Mapa de Oportunidades de Coleção")

emergentes = trend_counts[trend_counts["status"] == "Emergente"]
crescendo = trend_counts[trend_counts["status"] == "Crescendo"]
saturadas = trend_counts[trend_counts["status"] == "Saturada"]

if not emergentes.empty:
    st.success("Oportunidades identificadas:")
    for t in emergentes["tendencia"]:
        st.write("•", t)

if not crescendo.empty:
    st.info("Tendências em crescimento (monitorar):")
    for t in crescendo["tendencia"]:
        st.write("•", t)

if not saturadas.empty:
    st.warning("Tendências com alta saturação:")
    for t in saturadas["tendencia"]:
        st.write("•", t)

st.subheader("Recomendação Estratégica")

tendencia_top = ranking.iloc[0]["Tendência"]
quantidade_top = ranking.iloc[0]["Número de Produtos"]

if quantidade_top >= 10:
    st.warning(f"A tendência '{tendencia_top}' apresenta alta saturação no mercado.")
    st.write("Recomendação: evitar ampliar estoque nessa categoria e buscar alternativas emergentes.")
else:
    st.success(f"A tendência '{tendencia_top}' ainda apresenta espaço de crescimento.")
    st.write("Recomendação: considerar explorar essa tendência nas próximas coleções.")

st.subheader("Produtos Monitorados")

produtos = df_filtrado.head(6)

col1, col2, col3 = st.columns(3)


for i, row in produtos.iterrows():

    if i % 3 == 0:
        with col1:
            st.write("Produto:", row["nome"])
            st.write("Preço:", row["preco_venda"])
            st.write("Ver produto:", row["url_anuncio"])
            st.write("---")

    elif i % 3 == 1:
        with col2:
            st.write("Produto:", row["nome"])
            st.write("Preço:", row["preco_venda"])
            st.write("Ver produto:", row["url_anuncio"])
            st.write("---")

    else:
        with col3:
            st.write("Produto:", row["nome"])
            st.write("Preço:", row["preco_venda"])
            st.write("Ver produto:", row["url_anuncio"])
            st.write("---")


estilo_counts = df_filtrado["estilo"].value_counts().reset_index()
estilo_counts.columns = ["estilo", "quantidade"]

fig_estilo = px.bar(
    estilo_counts,
    x="estilo",
    y="quantidade",
    title="Distribuição de Estilos"
)

col5.plotly_chart(fig_estilo, use_container_width=True)

ocasiao_counts = df_filtrado["ocasiao"].value_counts().reset_index()
ocasiao_counts.columns = ["ocasiao", "quantidade"]

fig_ocasiao = px.pie(
    ocasiao_counts,
    names="ocasiao",
    values="quantidade",
    title="Ocasiões de Uso"
)

st.plotly_chart(fig_ocasiao, use_container_width=True)




# -----------------------------
# SIMULADOR DE COMPRA DE COLEÇÃO
# -----------------------------

st.markdown("---")
st.header("Simulador de Compra de Coleção")

st.subheader("Defina o tamanho da coleção")

colA, colB, colC = st.columns(3)

with colA:
    total_pecas = st.number_input(
        "Quantidade de peças da coleção",
        min_value=10,
        max_value=500,
        value=100
    )

with colB:
    custo_medio = st.number_input(
        "Custo médio por peça (R$)",
        min_value=10,
        max_value=500,
        value=60
    )

with colC:
    markup = st.number_input(
        "Markup da loja",
        min_value=1.5,
        max_value=5.0,
        value=2.5
    )

# -----------------------------
# CÁLCULOS DA COLEÇÃO
# -----------------------------

investimento = total_pecas * custo_medio
preco_venda = custo_medio * markup
faturamento_potencial = total_pecas * preco_venda
lucro_estimado = faturamento_potencial - investimento

# -----------------------------
# RESULTADO DA SIMULAÇÃO
# -----------------------------

st.subheader("Resultado da Simulação")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Peças", total_pecas)
col2.metric("Investimento", f"R$ {investimento:,.2f}")
col3.metric("Faturamento Potencial", f"R$ {faturamento_potencial:,.2f}")
col4.metric("Lucro Estimado", f"R$ {lucro_estimado:,.2f}")

# -----------------------------
# DISTRIBUIÇÃO INTELIGENTE DA COLEÇÃO
# -----------------------------

st.subheader("Distribuição Recomendada da Coleção")

distribuicao = trend_counts.copy()

distribuicao["pecas_recomendadas"] = (
    distribuicao["indice_saturacao"] / distribuicao["indice_saturacao"].sum()
) * total_pecas

distribuicao["pecas_recomendadas"] = distribuicao["pecas_recomendadas"].round().astype(int)

st.dataframe(
    distribuicao[["tendencia", "pecas_recomendadas", "status"]]
)

# -----------------------------
# GRÁFICO DA COLEÇÃO
# -----------------------------

fig_colecao = px.bar(
    distribuicao,
    x="tendencia",
    y="pecas_recomendadas",
    color="status",
    title="Distribuição Ideal da Coleção"
)

st.plotly_chart(fig_colecao, use_container_width=True)




# Tabela
st.subheader("Base de Produtos")

colunas_disponiveis = [
    col for col in [
        "nome",
        "preco_venda",
        "estilo",
        "ocasiao",
        "tendencia",
        "url_anuncio"
    ]
    if col in df_filtrado.columns
]

st.dataframe(df_filtrado[colunas_disponiveis], use_container_width=True)

