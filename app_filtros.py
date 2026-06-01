import pandas as pd
import plotly.express as px
import streamlit as st
#select box, aplicando filtro do mes 
df = pd.DataFrame({
     "Mês":["Jan","Fev","Mar","Abr","Mai","Jun"],
     "Vendas":[120, 145, 98, 200, 175, 230],
     "Clientes":[40, 55, 35, 80, 70, 95],

})


#cabeçalho
st.title(" Painel de Vendas ")

#exibe texto simples
st.write (" Resumo dos últimos 6 meses  ")

#um subtitulo, na tela dataframe
st.subheader(" Dados Brutos ")
st.dataframe(df, use_container_width =True)

#texto com markdown
#st.markdown(" vem logo!  ")


#aplicar o select box para facilitar por mes
mes = st.selectbox ("Mês", df["Mês"].unique ())# menu suspenso na coluna de mes, com o unique os messes não repete
df_filtrado = df[df["Mês"]==mes]# crio uma variavel e coloco o resultado do mes que foi escolhido em cima
st.dataframe(df_filtrado)# exibir o dataframe filtrado/resultado

#mostrando o grafico com filtro
st.subheader("Vendas por mês")#subtitulo
fig_bar = px.bar(df_filtrado, x="Mês", y="Vendas",text="Vendas")#grafico com barras
st.plotly_chart(fig_bar, use_container_width=True)

#=======================================================================================================
#slider, intervalo numerico
#usar quando o usuario precisar escolher um valor
#ou um intervalo dentro de uma escala mumerica
minimo = st.slider(
    "Vendas minimas",
    min_value=0,
    max_value=230,
    value=100 #valor incial
)
#usar o valor para filtrar o dataframe
filtrado = df[df["Vendas"]>=minimo] #filtrar as vendas a apartir do valor minimo 
#q é o que o ususario citar a cima
st.dataframe(filtrado)

#mostrando o grafico
st.subheader("Vendas por mês-filtros multiplos")#subtitulo
fig_bar = px.bar(filtrado, x="Mês", y="Vendas",text="Vendas")#grafico com barras
st.plotly_chart(fig_bar, use_container_width=True)#usada para renderizar e exibir gráficos interativos 
#da biblioteca Plotly diretamente em uma página web.
#===============================================================================================

# multiselect/usa se quando o usuario selecionar 
# uma ou mais opções ao mesmo tempo, retorna uma lsita de itens escolhido 
meses = st.multiselect(
    "Selecione os meses",# exibido como texto de cabeçalho para o usuario
     options=df["Mês"].tolist(), #lista de meses
     default=["Jan", "Fev"], #quais meses já vem pre selcionados 
)
if meses: # so filtra se tiver algo selecionado
     filtrado = df[df["Mês"].isin(meses)]# dentro da variavel filtrado, vou colocar os messes
     #que isin= estão dentro, os meses que o usuario selecionou
     st.dataframe(filtrado)
else:
     st.warning("selecione ao menos um mês")

#mostrando o grafico
st.subheader("painel de vendas")#subtitulo
fig_bar = px.bar(filtrado, x="Mês", y="Vendas",text="Vendas")#grafico com barras
st.plotly_chart(fig_bar, use_container_width=True, key="grafico_barras_vendas")




