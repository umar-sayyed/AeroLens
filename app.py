import streamlit as st
from database import DB




st.set_page_config(page_title="Flight Analytics",page_icon=":bar_chart:",layout='wide')


st.sidebar.title("Flight Dashboard")

user_input=st.sidebar.selectbox('Menu',['Select One','Check Flights','Analytics'])

if user_input =='Check Flights':

    try:
        db = DB()

        data=db.fetch_city()

        st.title("Check Flights")

        col1,col2=st.columns(2)
    
        
        with col1:
            st.selectbox('Source',data)
        with col2:
            st.selectbox('Destination',data)

        if st.button('Search Flights'):
            pass

    finally:
        db.close()

elif user_input =='Analytics':
    st.title("Analytics")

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
    

     #### 👨‍💻 Developed by UMAR SAYYED

    [![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/umar-sayyed)
    [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/umar-sayyed-445b95394)
    [![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://instagram.com/sayyed__umar__)          
    """)





