import streamlit as st

st.title('About Us')

# Header section
with st.container():
    st.subheader("")
    st.title("")
    st.write("")

with st.container():
    leftcolumn, rightcolumn = st.columns(2)
    with leftcolumn:
        st.image("https://img1.wsimg.com/isteam/stock/gYKwyO2/:/cr=t:0%25,l:14.08%25,w:71.84%25,h:100%25/rs=w:1200,h:902,cg:true")
    with rightcolumn:
        st.header("Gateway to AI Solutions")
        st.write("""
        At bentobytes we believe that the true power of AI lies in its ability to simplify complexity, enhance decision-making, and drive progress. Our passionate team is dedicated to making AI accessible and beneficial for all.
        
        Step into the world of bentobytes, where we're all about making AI tasty and easy to savour. Just like how a bento box brings together a variety of flavors, we blend AI and simplicity. Our mission? Helping businesses and 
        individuals thrive by serving up AI solutions in a way that's perfect for you. From HR to finance, we've got the recipe for success. Think of us as your AI pals who not only set things up but also teach you the ropes. 
        Join us on a journey where bentobytes turns AI into bite-sized delights for your growth and success.
        """)
