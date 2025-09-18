import streamlit as st
import pandas as pd
import plotly.express as px
# import subprocess to run tiktok script from command line 
from subprocess import call
#input button
st.set_page_config(layout='wide')
# st.sidebar.markdown("<img src='tiktok.jpg'>",unsafe_allow_html=True,width=200)
st.sidebar.image("tiktok.jpg", width=200)
st.sidebar.markdown("this dashboard allows you to analyze trending tiktoks veidos using python and streamlit")

hastag = st.text_input("search for hastag",value="")

if st.button('get data'):
    #Run data function 
    st.write(hastag)
    call(['python','tiktok.py',hastag])
    
    df = pd.read_csv("tiktokdata.csv")
    
    #plotly visulize here
    fig=px.histogram(df,x='desc',y='stats_diggCount',hover_data=['desc'],height=300)
    st.plotly_chart(fig,use_container_width=True)
    
     #first chart -vedio stats
    left_col,right_col = st.columns(2)
        
    #First Chart -vedio stats
    scatter1= px.scatter(df,x='stats_shareCount',y='stats_commentCount',hover_data=['desc'],color='authorStats_followingCount')
    left_col.plotly_chart(scatter1,use_container_width=True)
    
    #Scond Chart
    scatter2= px.scatter(df,x='authorStats_heartCount',y='authorStats_videoCount',hover_data=['author_nickname'],size='authorStats_followerCount')
    right_col.plotly_chart(scatter2,use_container_width=True)

    #show tabular datafreame in streamlit
    df