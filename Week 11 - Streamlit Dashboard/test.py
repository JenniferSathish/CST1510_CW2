import streamlit as st


st.title("This is a Test File")
st.header("Hello World")
st.write("CAts something")

st.markdown("**Bold**, *italic*, and `code` all work here.")

st.write("Handling texts, numbers, etc...")
st.write({"repos": 5, "flagged": 2})
st.write([10, "Messi", 2030])

st.write("this line ..........")
st.write("......comes 1234jebjhgej after the one above, on the page, exactly like the codeee") 

#======== widgets ================

name = st.text_input("Your name")
st.write(name)
count = st.slider("Threshold", 0, 100, 50)
choice = st.selectbox("Type", ["Ragdoll", "Bobcat", "Shorthair"])

st.write(f"You picked: {choice}")
st.write(f"Threshold is {count}")

if st.button("scan now"):
    st.write("scanning..........")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("sub one"):
    st.session_state.count -= 1

st.write("total clicks:", st.session_state.count)



