import streamlit as st


st.dialog("Contact Us")
def contact_form():
    st.text_input("Name")
    
col1, col2=st.columns(2,gap="small",vertical_alignment="center")
with col1:
    st.image("assets/young.jpg",width=220)
with col2:
    st.title("Nickolas Jackson", anchor=False)
    st.write(
        "Data Scientist, with 5 years of experience in machine learning and data analysis."
        )
    if st.button("📩Contact Us"):
        contact_form()