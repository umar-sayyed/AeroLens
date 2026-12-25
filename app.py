import streamlit as st
from database import DB
import plotly.express as px
st.set_page_config(page_title="Flight Analytics",page_icon=":bar_chart:",layout='wide')


st.sidebar.title("Flight Dashboard")

user_input=st.sidebar.selectbox('Menu',['Select One','Check Flights','Analytics'])

if user_input =='Check Flights':

    try:
        db = DB()

        st.title("Check Flights")
        col1,col2=st.columns(2)
    
        
        with col1:
            source=st.selectbox('Source',db.fetch_source())
        with col2:
            destination=st.selectbox('Destination',db.fetch_destination(source))

        if st.button('Search Flights',disabled=(source == 'Select One' or destination == 'Select One')):
            flights=db.fetch_flights(source,destination)
            if len(flights)==0:
                st.warning("No flights available on the selected route.")
            else:
                st.dataframe(flights)

    finally:
        db.close()

elif user_input =='Analytics':
    try:
        db = DB()
        st.title("Analytics")

    # Graphical Visualisations

    # 1) ---------- Airline Distribution ----------

        airline,frequency=db.airline_frequency()
        fig_pie=px.pie(names=airline,values=frequency)
        with st.container(border=True):
            st.subheader("Flight Distribution by Airline")
            st.plotly_chart(fig_pie)

    # 2) ---------- Airport Traffic ----------

        airport,freq=db.busy_airport()
        fig_bar=px.bar(x=airport,y=freq,labels={"x": "Airport","y": "Number of Flights"})
        with st.container(border=True):
            st.subheader("Busiest Airports by Flight Volume")
            st.plotly_chart(fig_bar)

    # 3) ---------- Daily Flight Trends ----------

        date,f=db.daily_flights()
        fig_line=px.line(x=date,y=f,labels={"x":"Date","y":"Number of Flights"},color_discrete_sequence=["#F59E0B"],markers=True)
        with st.container(border=True):
            st.subheader("Daily Flight Volume Trends")
            fig_line.update_traces(marker=dict(color="#38BDF8", size=7))
            st.plotly_chart(fig_line)




    finally:
        db.close()

else:
    st.title("About")
    st.markdown("""
    ### ✈️ Flight Dashboard

    Flight Dashboard is an interactive data analytics
    application built using Python, Streamlit and PostgreSQL.

    It provides a user-friendly interface for exploring,
    querying and analysing flight data.

    ### 🛠️ Technology Stack

    - Python
    - Streamlit
    - PostgreSQL
    - SQL

    ### 🎯 Project Objective

    To demonstrate practical database integration, 
    data analysis and interactive dashboard development.
    

     """)

    st.html("""
<style>
    .developer-section {
        border-top: 1px solid #363636;
        padding-top: 20px;
        margin-top: 25px;
    }

    .social-links {
        display: flex;
        flex-wrap: wrap;
        gap: 12px;
        margin-top: 15px;
    }

    .social-links a {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 12px 18px;
        background: #242424;
        border: 1px solid #404040;
        border-radius: 10px;
        text-decoration: none;
        color: white !important;
        font-weight: 500;
        transition: all 0.25s ease;
    }

    .social-links a:hover {
        background: #353535;
        transform: translateY(-4px);
        border-color: #888888;
    }

    .social-links img {
        width: 23px;
        height: 23px;
    }
    .linkedin-icon {
    background-color: #0A66C2;
    color: white;
    width: 23px;
    height: 23px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
    font-size: 18px;
    font-weight: bold;
    font-family: Arial, sans-serif;
}
</style>

<div class="developer-section">
    <small style="color: #999999;">DEVELOPED BY</small>
    <h3>Umar Sayyed</h3>
    <p style="color: #aaaaaa;">Connect with me</p>

    <div class="social-links">
        <a href="https://github.com/umar-sayyed" target="_blank">
            <img src="https://cdn.simpleicons.org/github/white">
            GitHub
        </a>
        <a href="https://linkedin.com/in/umar-sayyed-445b95394" target="_blank">
           <span class="linkedin-icon">in</span>
            LinkedIn
        </a>
        <a href="YOUR_INSTAGRAM_URL" target="_blank">
            <img src="https://cdn.simpleicons.org/instagram/E4405F">
            Instagram
        </a>
    </div>
</div>
""")



