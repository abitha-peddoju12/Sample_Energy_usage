import streamlit as st
from forecast import loaddata,predict_usage,train_forecast_model
st.set_page_config(page_title="Residance energy Analysis") #page titile
st.title("Resitance energy Analysis") # page apper title
import seaborn as sns
import altair as alt
import pandas as pd
import matplotlib.pyplot as plt
from analyzer import detect_anomaly
from recommender import generate_recommendation



#creatung the tabs as per our requitement
tab1,tab2=st.tabs(["Dashboard","Bot Assistant"]) 
with tab1:
    st.title("Dashboard of analysis")
    uploaded_file=st.file_uploader("upload csv file")
    if uploaded_file:
        df=loaddata(uploaded_file) #if we get error we need repalce df=pd.read_csv(uploaded_file)
        if not{'timestamp','usage_kwh'}.issubset(df.columns): #making that same coulmns should contain if another file shoes the errpr the column in loaddata same columns should be thier
            st.error("csv file must contain timestamp,usage_kwh")
            st.stop
            
        #chart 1:Line chart
        st.subheader("Usage over time")
        st.line_chart(df.set_index('timestamp')['usage_kwh'])
        
        #chart 2:Bar chart
        st.subheader("Hourly energy usage")
        df_groupbyhour=df.groupby('hour')['usage_kwh'].sum().reset_index()
        bar_chart=alt.Chart(df_groupbyhour).mark_bar().encode(x='hour:O',y='usage_kwh:Q',tooltip=['hour','usage_kwh']).properties(height=300)
        st.altair_chart(bar_chart,use_container_width=True)
        
        #chart 3: Heatmap Day vs Hour
        st.subheader("Heat Map based on day and hour")
        weekday_order=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
        df['day']=pd.Categorical(df['day'],categories=weekday_order)
        headmap_data=df.pivot_table(index='day',columns='hour',values='usage_kwh',aggfunc='sum').fillna(0)
        fig,ax=plt.subplots(figsize=(12,5))
        sns.heatmap(headmap_data,cmap='YlOrRd',annot=True,fmt=".1f",linewidths=0.3,ax=ax)
        st.pyplot(fig)
        #forecasting 
        st.subheader("Forecasting Next 24 hours")
        model=train_forecast_model(df)
        forecast=predict_usage(model,list(range(24)))
        st.line_chart(forecast)

        st.subheader("Anomaly Detection")
        anomailes=detect_anomaly(df)
        st.dataframe(anomailes[anomailes['anomaly']==-1])

        st.subheader("Recommendation for low usage")
        for rec in generate_recommendation(df):
            st.info(rec)

        st.caption("@ copyrights by abhitha 2025")
with tab2:
    st.title("Bot assitant")
    user_input=st.text_input("Ask queation regarding energy save")
    st.subheader("Answer for the queary")
    st.caption("@ copyrights by abhitha 2025")


