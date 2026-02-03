import pandas as pd
import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import datetime as dt
import numpy as np

st.set_page_config(page_title="Dashboard Faturamento", layout="wide")
st.title("Dashboard Faturamento")

url = "https://docs.google.com/spreadsheets/d/1TPVURSOu7gTQeFnkP4YtDf-IrBOcgWkvQTrHQwwQUi0/gviz/tq?tqx=out:csv"
df = pd.read_csv(url, on_bad_lines='skip')

df_base = df.copy()

def col_letra_para_index(col):
    col = col.upper()
    index = 0
    for c in col:
        index = index * 26 + (ord(c) - ord('A') + 1)
    return index - 1

supervisores = ["ALEX FABIANO MENDONÇA CORREA", "ANDERSON PANSINI ALMEIDA", "ANDERSON DA BELLA MARTINS","HIGOR DE JESUS EVANGELISTA", "MARCOS ANTONIO DE SOUZA LUCAS", "WAGNER VIEIRA"]

filtro_supervisor = st.selectbox("Filtrar Valores:", ["BASE27", "THIAGO CARPANEDO", "JHONY FRANKLIN"] + supervisores)

df_meta = df_base[df_base["META.1"] == filtro_supervisor]
df_cols_mt = df_meta.iloc[:, col_letra_para_index("AY"):col_letra_para_index("CC")+1]
df_valores_mt = (
    df_cols_mt.iloc[0]
    .str.replace("R$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
    .str.replace("-", "0", regex=False)
    .str.strip()
    .astype(float)
)

if filtro_supervisor == "BASE27":
    filtro_supervisor = "FATURAMENTO"

df_faturamento = df_base[df_base["FATURAMENTO PERÍODO ATUAL"] == filtro_supervisor]
df_cols_fat = df_faturamento.iloc[:, col_letra_para_index("Q"):col_letra_para_index("AU")+1]
df_valores_fat = (
    df_cols_fat.iloc[0]
    .str.replace("R$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
    .str.replace("-", "0", regex=False)
    .str.strip()
    .astype(float)
)

meta_geral = df_base[df_base["RESUMO"] == "META FATURAMENTO"]
projecao_geral = df_base[df_base["RESUMO"] == "PROJEÇÃO FATUTURAMENTO"]
fat_acumulado_geral = df_base[df_base["RESUMO"] == "FATURAMENTO ACUMULADO"]
acum_projetado_geral = df_base[df_base["RESUMO"] == "ACUM. PROJETADO"]
saldo_geral = df_base[df_base["RESUMO"] == "SALDO"]
atg_geral = df_base[df_base["RESUMO"] == "% ATINGIMENTO"]

geral_mt = "BASE"
geral_fat = "BASE"
geral_pj = "BASE"
geral_sd = "BASE"
geral_mt_acum = "BASE"

if filtro_supervisor == "THIAGO CARPANEDO":
    geral_mt = "VALORES GV/SUL"
    geral_fat = "VALORES GV/SUL"
    geral_pj = "VALORES GV/SUL"
    geral_sd = "VALORES GV/SUL"
    geral_mt_acum = "VALORES GV/SUL"

if filtro_supervisor == "JHONY FRANKLIN":
    geral_mt = "VALORES NORTE"
    geral_fat = "VALORES NORTE"
    geral_pj = "VALORES NORTE"
    geral_sd = "VALORES NORTE"
    geral_mt_acum = "VALORES NORTE"

if filtro_supervisor == "BASE27":
    print("teste")
    pass

for i in supervisores:
        if filtro_supervisor == i:
            print("teste1")
            meta_geral = df_base[df_base["SUPERVISOR"] == filtro_supervisor]
            projecao_geral = df_base[df_base["SUPERVISOR"] == filtro_supervisor]
            fat_acumulado_geral = df_base[df_base["SUPERVISOR"] == filtro_supervisor]
            saldo_geral = df_base[df_base["SUPERVISOR"] == filtro_supervisor]
            acum_projetado_geral = df_base[df_base["SUPERVISOR"] == filtro_supervisor]
            geral_mt = "META"
            geral_fat = "ACUMULADO"
            geral_pj = "ACUM PROJ"
            geral_sd = "SALDO"
            geral_mt_acum = "ACUM PROJ"

loop = True

dias = 1

while loop:
    try:
        data_atual = dt.date.today() - dt.timedelta(days=dias)
        data = '{}/{}'.format(data_atual.day, data_atual.month)

        fat_diario = df_cols_fat[data].iloc[0]
        mt_diario = df_cols_mt[data+'.1'].iloc[0]

        saldo_diario = (float(fat_diario.replace("R$", "").replace(".","").replace(',',".").replace("-", "0"))) - (float(mt_diario.replace("R$", "").replace(".","").replace(',',".").replace("-", "0")))
        saldo_diario = str(f"{saldo_diario:.2f}").replace(".", ",")

        loop = False
    except:
        dias += 1


try:
    atg_acum = (float(fat_acumulado_geral[geral_fat].iloc[0].replace("R$", "").replace(".","").replace(',',".").replace("-", "0"))) / (float(acum_projetado_geral[geral_mt_acum].iloc[0].replace("R$", "").replace(".","").replace(',',".").replace("-", "0"))) * 100
    atg_diario = (float(fat_diario.replace("R$", "").replace(".","").replace(',',".").replace("-", "0"))) / (float(mt_diario.replace("R$", "").replace(".","").replace(',',".").replace("-", "0"))) * 100
except:
    atg_diario = 100

color_text = "#5dfc57"
seta = "⬆"

if atg_diario < 100:
    color_text = "#ff4851"
    seta = "⬇"

color_text_acum = "#5dfc57"
seta_acum = "⬆"

if atg_acum < 100:
    color_text_acum = "#ff4851"
    seta_acum = "⬇"

atg_diario = str(f"{atg_diario:.2f}").replace(".", ",")
atg_acum = str(f"{atg_acum:.2f}").replace(".", ",")


st.markdown(f"""
    <style>
        .row1{{
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            grid-template-rows: repeat(1, 1fr);
            gap: 10px;
            margin-bottom: 0;
            padding:20px;
            border:solid 1px #323332;
            border-radius: 20px;
            overflow:scroll;
        }}
        .row2{{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            grid-template-rows: repeat(1, 1fr);
            gap: 10px;
            margin-bottom: 20px;
            padding:20px;
            border:solid 1px #323332;
            border-radius: 20px;
            overflow:scroll;
        }}
        .card{{
            min-width: 175px;
            display: flex;
            flex-direction: column;
            border-radius: 10px;
            background: #262730;
            text-align: center;
            font-size: 22px;
            padding: 20px 10px;
            gap: 5px;
            box-shadow: 0px 4px 12px rgba(71, 72, 89, 0.2);
            border: solid 1px #61626b;
            
        }}
        .mt{{
            color:#e683fc;
            font-weight: 600;
        }}
        .mt-prd{{
            color: #b0ceff;
            font-weight: 600
        }}
        .fat{{
            color:{color_text};
            font-weight: 600;
        }}
        .pj{{
            color:{color_text};
            font-weight: 600;
        }}
        h4{{
            margin-bottom: -30px !important;
            margin-left:20px !important;
        }}
        .img{{
            background-image: url("https://icones.pro/wp-content/uploads/2021/02/icone-de-fleche-vers-le-haut-vert.png");
        }}
        .acum{{
            color: {color_text_acum}
        }}
        @media (max-width:500px){{
            .card{{
                min-width: 250px;
            }}
        }}
    </style>
""", unsafe_allow_html=True)

st.markdown(f"""
    <h4>Acumulado</h4>
    <div class="row1">
        <div class="card">
            <label>Meta Período</label>
            <label class="mt-prd">{meta_geral[geral_mt].iloc[0]}</label>
        </div>
        <div class="card">
            <label>Meta Acumulada</label>
            <label class="mt">{acum_projetado_geral[geral_mt_acum].iloc[0]}</label>
        </div>
        <div class="card">
            <label>Fat. Acumulado</label>
            <label class="fat acum">{fat_acumulado_geral[geral_fat].iloc[0]} {seta_acum}</label>
        </div>
        <div class="card">
            <label>Atingimento</label>
            <label class="fat acum">{atg_acum} % {seta_acum}</label>
        </div>
        <div class="card">
            <label>Saldo (Meta - Fat)</label>
            <label class="pj acum">{saldo_geral[geral_sd].iloc[0]} {seta_acum}</label>
        </div>
    </div>
    <h4>Diário</h4>
    <div class="row2">
        <div class="card">
            <label>Meta {data}</label>
            <label class="mt">{mt_diario}</label>
        </div>
        <div class="card">
            <label>Faturamento {data} {seta}</label>
            <label class="fat">{fat_diario}</label>
        </div>
       <div class="card">
            <label>Atingimento {data}</label>
            <label class="pj">{atg_diario} % {seta}</label>
        </div>
        <div class="card">
            <label>Saldo {data}</label>
            <label class="pj">R$ {saldo_diario} {seta}</label>
        </div>
    </div>
    
""", unsafe_allow_html=True)


fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df_cols_fat.columns,
    y=df_valores_fat,
    name="Faturamento",
    mode="lines+markers",
    line=dict(color="#1FDD3F", width=2,),
    fill="tozeroy",
    fillcolor="rgba(30, 158, 32, 0.20)",
    hovertemplate="<b>%{x}</b><br>" +
        "Faturamento:%{y}<br>" +
        "<extra></extra>",
))

fig.add_trace(go.Scatter(
    x=df_cols_mt.columns.str.replace(r"\.\d+$", "", regex=True),
    y=df_valores_mt,
    mode="lines+markers",
    name="Meta",
    
    hovertemplate="<b>%{x}</b><br>" +
        "Meta:%{y}<br>" +
        "<extra></extra>",
    line=dict(color="#a421c5", width=2)
))

fig.update_layout(
    height=350,
    margin=dict(l=10, r=10, t=10, b=10),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    xaxis=dict(
        showgrid=False,
        showline=False,
        tickfont=dict(color="#ffffff")
    ),
    yaxis=dict(
        showgrid=True,
        gridcolor="#252525",
        zeroline=False,
        tickfont=dict(color="#ffffff")
    ),
     hoverlabel=dict(
        font_size=18,          # 👈 tamanho da fonte
        font_family="Verdana",
    ),
    legend=dict(
        orientation="h",      # legenda horizontal
        y=1.15,               # sobe a legenda
        x=0.5,                # centraliza
        xanchor="center",
        yanchor="bottom"
    ),
     dragmode=False
)
fig.update_xaxes(
    tickangle=90,
    tickfont=dict(size=16)
)
fig.update_yaxes(
    tickprefix="R$ ",
    tickformat=",",
    tickfont=dict(size=16),
)
fig.update_traces(
    line=dict(width=3),
    marker=dict(size=6)
)


st.plotly_chart(fig, use_container_width=True)

tipo_valor = st.selectbox("Selecione o tipo de Valor", ["Diário", "Acumulado"])
col1, col2, col3 = st.columns([3,0.5, 4])

df_bar = df_base.sort_values(
    by="VALOR POR CIDADE",
    ascending=True
)

if tipo_valor ==  "Diário":
    valor_atividade = df_base["VALOR ATIVIDADE DIÁRIO"]
    valor_cidade = df_bar["VALOR POR CIDADE"]
if tipo_valor == "Acumulado":
    valor_atividade = df_base["VALOR ATIVIDADE"]
    valor_cidade = df_bar["VALOR POR CIDADE TOTAL"]

valor_atividade = (
    valor_atividade
    .astype(str)
    .str.replace("R$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
    .astype(float)
)

colors = ["DarkSlateGrey", "DarkGreen","LightGreen", ]

fig_pie = px.pie(
    df_base,
    values=valor_atividade,
    names="FATURAMENTO POR ATIVIDADE",
    title="FATURAMENTO POR ATIVIDADE",
    hole=.3
)

fig_pie.update_traces(
    texttemplate="R$ %{value:,.2f}<br>(%{percent})",
    textinfo=f"percent+value", 
    textfont_size=16,
    marker=dict(colors=colors),
    hovertemplate=(
        "<b>Atividade:</b> %{label}<br>"
        "<b>Valor :</b> R$ %{value:,.2f}<br>"
        "<b>Percentual :</b> %{percent}<br>"
        "<extra></extra>"
    ),
    pull=0.03,
    textposition="outside",
    insidetextorientation="radial",
    domain=dict(x=[0.15, 0.85], y=[0.15, 0.85])
    
)
fig_pie.update_layout(
    margin=dict(l=40, r=40, t=80, b=40)
)

#col1.plotly_chart(fig_pie, use_container_width=True)

valor_cidade = (
    valor_cidade
    .astype(str)
    .str.replace("R$", "", regex=False)
    .str.replace(".", "", regex=False)
    .str.replace(",", ".", regex=False)
    .astype(float)
)



fig3 = px.scatter(
    df_bar,
    x=valor_cidade,
    y="FATURAMENTO PERÍODO ATUAL CIDADE",
    size=valor_cidade,
    title="Faturamento por cidade"
)

fig3.update_yaxes(title_text="")
fig3.update_xaxes(title_text="")

fig3.update_traces(
    marker=dict(
         color="#56ad05",
        opacity=0.85,
        line=dict(width=1, color="white")
    ),
    hovertemplate=(
        "<b>Cidade:</b> %{y}<br>"
        "<b>Faturamento:</b> R$ %{x:,.2f}<br>"
        "<extra></extra>"
    ),
     textfont_size=16,
)

fig3.update_layout(
    height=500,

    margin=dict(l=20, r=20, t=60, b=20),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)"
)

fig3.update_xaxes(
    title_text="",
    tickprefix="R$ ",

    gridcolor="rgba(200,200,200,0.3)"
)

fig3.update_yaxes(
    title_text="",
 
)

#col3.plotly_chart(fig3, use_container_width=True)

top = df_bar.sort_values("VALOR POR CIDADE", ascending=False)

top_n = top.head(5)
outros = pd.DataFrame({
    "FATURAMENTO PERÍODO ATUAL CIDADE": ["Outros"],
    "VALOR POR CIDADE": [top.iloc[5:]["VALOR POR CIDADE"].sum()]
})

df_plot = pd.concat([top_n, outros])

col4, col5= st.columns([4,3])



df_base["VALOR_ATIVIDADE"] = valor_atividade

q1 = df_base["VALOR_ATIVIDADE"].quantile(0.25)
q3 = df_base["VALOR_ATIVIDADE"].quantile(0.75)
iqr = q3 - q1

limite = q3 + 1.5 * iqr

df_base["VALOR_LIMITADO"] = np.where(
    df_base["VALOR_ATIVIDADE"] > limite,
    limite,
    df_base["VALOR_ATIVIDADE"]
)


fig_bar = px.bar(
    df_base,
    x="VALOR_LIMITADO",
    y="FATURAMENTO POR ATIVIDADE",
    title="Faturamento Por atividade",
    orientation='h'
)
fig_bar.update_traces(
   textfont_size=16,
   
    hovertemplate=(
        "<b>Atividade:</b> %{label}<br>"
        "<b>Valor :</b> R$ %{value:,.2f}<br>"
        "<b>Percentual :</b> %{percent}<br>"
        "<extra></extra>"
    ),
    customdata=df_base["VALOR_ATIVIDADE"],
    texttemplate="R$ %{customdata:,.2f}<br>",
    textposition="outside",
    cliponaxis=False,
    insidetextanchor="start",
    marker=dict(
        color=colors,   # verde com transparência
       
    )
)

fig_bar.update_layout(
    
    height=400
)

fig_bar.update_xaxes(
    title_text="",
    tickprefix="R$ ",

    gridcolor="rgba(200,200,200,0.3)",
    range=[0, limite],
    showticklabels=False
    
)

fig_bar.update_yaxes(
    title_text="",
 
)

col5.plotly_chart(fig_bar, use_container_width=True)

df_base["VALOR_CIDADE"] = valor_cidade

max_val = df_base["VALOR_CIDADE"].max()


limite2 = df_base["VALOR_CIDADE"].quantile(0.9)


# garante que o limite não fique muito próximo do máximo
limite2 = min(limite2, max_val * 0.85)

margem = limite2 * 0.2

df_base["VALOR_LIMITADO_CIDADE"] = np.where(
    df_base["VALOR_CIDADE"] > limite2,
    limite2,
    df_base["VALOR_CIDADE"]
)

fig_bar_cid = px.bar(
    df_base,
    x="VALOR_LIMITADO_CIDADE",
    y="FATURAMENTO PERÍODO ATUAL CIDADE",
    title="Faturamento por Cidade",
    orientation='h'
)
fig_bar_cid.update_traces(
   textfont_size=16,
   hovertemplate=(
        "<b>Atividade:</b> %{label}<br>"
        "<b>Valor :</b> R$ %{value:,.2f}<br>"
        "<b>Percentual :</b> %{percent}<br>"
        "<extra></extra>"
    ),
    customdata=df_base["VALOR_CIDADE"],
    texttemplate="R$ %{customdata:,.2f}",
    textposition="outside",
    cliponaxis=False,
    insidetextanchor="start",
    marker=dict(
        color="DarkSlateGrey",   # verde com transparência
    )
)

fig_bar_cid.update_xaxes(
    title_text="",
    tickprefix="R$ ",

    gridcolor="rgba(200,200,200,0.3)",
    range=[0, limite2+margem],
    showticklabels=False
    
)
fig_bar_cid.update_layout(
    margin=dict(l=0)
)

fig_bar_cid.update_yaxes(
    title_text="",
    ticklabelposition="outside left"
)

col4.plotly_chart(fig_bar_cid, use_container_width=True)