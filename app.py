import streamlit as st
import pandas as pd
import numpy as np 

# st.title("hello ,streamlit")
# st.write("first project")
# st.text("get started")
# name = st.text_input("Enter your name :")
# if st.button("Greet"):
#     st.success(f"hello ,{name}")

# #displaying data and charts

# # df = pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
# # st.line_chart(df)
# # st.bar_chart(df)

# st.sidebar.title("Navigation")
# st.image("mobile_upscale.e93d7497.webp",caption="simple image")

# upload_file = st.file_uploader("upload a csv ",type = 'csv')
# if upload_file :
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)

# st.title("text and markdown arrow")
# st.header("this is header")
# st.subheader("this is subheader")
# st.markdown("*bold,*Italic,code,[link](https://streamlit.io)")
# st.code("for i in range(5 : print(i)",language="python")

# st.text_input("what's your name :")
# st.text_area("Writr something ..")
# st.number_input("pick a value : ",min_value=0,max_value=100)
# st.slider("choose a range",0,100)
# st.selectbox("select fruits",["apple","banana","mango"])
# st.multiselect("choose topping",["cheese","tomato","olives"])
# st.radio("pick one",["option A","option B"]) 

# option = st.radio("choose view :",["show chart","show table"])
# if option == "show chart" :
#     st.write("chart would appear")
# else :
#     st.write("table would appear")

    
st.checkbox("I  agree")

with st.form("login form"):
    username = st.text_input("username")
    pasword = st.text_input("password",type="password")
    submitted = st.form_submit_button("Login")

    if submitted :
        st.success(f"Welcome,{username} !")