import streamlit as st

# st.title("Hello World")

about_page=st.Page(
    page="Pages/About_us.py",
    title="About Us"
    
)
project_one= st.Page(
    page="Pages/sales.py",
    title="Sales"    
)
project_two= st.Page(
    page="Pages/Help.py",
    title="Help"    

)

#navigation setup
#pg=st.navigation(pages=[about_page, project_one, project_two])
pg= st.navigation(
{
    "information": [about_page],
    "Company info and Support": [project_one, project_two]
}
)

#share on all pages 
st.logo("assets/logo.jpg")
st.sidebar.text("Made by Daniel👤")

pg.run()
