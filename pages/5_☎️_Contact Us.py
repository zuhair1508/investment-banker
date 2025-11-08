import streamlit as st

st.title('Contact Us')

# Use local CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

local_css("./style/style.css")

with st.container():
    st.header("Get in touch with us!")

    contact_form = """
    <form action="https://formsubmit.co/azzuhair96@gmail.com" method="POST">
        <input type="text" name="Name" placeholder="Your name" required>
        <input type="text" name="Organization" placeholder="Your organization" required>
        <input type="text" name="Position" placeholder="Your position" required>
        <input type="email" name="Email" placeholder="Your email" required>
        <textarea name="message" placeholder="Your message" required></textarea>
        <button type="submit">Send</button>
    </form>
    """

    left_column, right_column = st.columns(2)

    with left_column:
        st.markdown(contact_form, unsafe_allow_html=True)
    with right_column:
        st.header("Better yet, see us in person!")
        st.write("We love our customers, so feel free to schedule a meet at your convenience!")
        st.write("Bangsar South, Kuala Lumpur, Federal Territory of Kuala Lumpur, Malaysia")
        st.write("Phone: +6017-2414564")
        st.write("Email: contact@bentobytes.ai")


