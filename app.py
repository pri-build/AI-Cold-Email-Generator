
import streamlit as st
from email_generator import generate_email

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Cold Email Studio",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #090D16;
    color: #F9FAFB;
}

/* Header */
header[data-testid="stHeader"] {
    background: #090D16;
}

/* Main Title */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #F9FAFB;
    padding-top: 20px;
    letter-spacing: -1px;
}

.subtitle {
    text-align: center;
    font-size: 16px;
    color: #9CA3AF;
    margin-bottom: 25px;
}

/* Section Titles */
.section-title {
    color: #F9FAFB;
    font-size: 23px;
    font-weight: 750;
    margin-bottom: 12px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #111827;
    border: 1px solid #1F2937;
    border-radius: 15px;
    padding: 20px;
}

/* Input Labels */
.stTextInput label,
.stTextArea label,
.stSelectbox label {
    color: #F9FAFB !important;
    font-weight: 600 !important;
}

/* Input Fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #090D16 !important;
    color: #F9FAFB !important;
    border: 1px solid #1F2937 !important;
    border-radius: 9px !important;
}

/* Input Focus */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 1px solid #6366F1 !important;
    box-shadow: 0 0 0 1px #6366F1;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: #090D16 !important;
    border-radius: 9px;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #F9FAFB !important;
}

/* Primary Button */
div.stButton > button {
    background-color: #6366F1;
    color: #F9FAFB !important;
    border: 1px solid #6366F1;
    border-radius: 10px;
    height: 48px;
    font-size: 16px;
    font-weight: 700;
    transition: 0.2s;
}

div.stButton > button:hover {
    background-color: #4F46E5;
    border-color: #4F46E5;
    color: #FFFFFF !important;
}

/* Download Button */
div.stDownloadButton > button {
    background-color: #10B981;
    color: #090D16 !important;
    border: 1px solid #10B981;
    border-radius: 10px;
    height: 45px;
    font-weight: 700;
}

div.stDownloadButton > button:hover {
    background-color: #059669;
    border-color: #059669;
}

/* Text */
.stMarkdown p,
.stCaption {
    color: #9CA3AF;
}

/* Code Blocks */
.stCode {
    background-color: #090D16 !important;
    border: 1px solid #1F2937;
    border-radius: 9px;
}

/* Alerts */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #1F2937;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">📧 AI Cold Email Studio</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Write smarter. Connect better. Get noticed.</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()


# SESSION STATE
if "generated_subject" not in st.session_state:
    st.session_state.generated_subject = ""

if "generated_email" not in st.session_state:
    st.session_state.generated_email = ""


# DASHBOARD LAYOUT
left, right = st.columns([1, 1.15], gap="large")


# LEFT SIDE - INPUT FORM
with left:

    st.markdown(
        '<div class="section-title">✍️ Create Your Email</div>',
        unsafe_allow_html=True
    )

    st.write("Fill in the details to generate your personalized email.")

    with st.container(border=True):

        name = st.text_input(
            "Recipient Name",
            placeholder="e.g. Priya Sharma"
        )

        company = st.text_input(
            "Company Name",
            placeholder="e.g. Microsoft"
        )

        purpose = st.selectbox(
            "Email Purpose",
            [
                "Job Application",
                "Internship",
                "Business Proposal",
                "Networking"
            ]
        )

        skills = st.text_area(
            "Your Skills and Experience",
            placeholder="Describe your skills and experience...",
            height=130
        )

        tone = st.selectbox(
            "Choose Email Tone",
            [
                "Professional",
                "Friendly",
                "Formal"
            ]
        )

        generate = st.button(
            "✨ Generate Cold Email",
            use_container_width=True
        )

    if generate:

        if name.strip() and company.strip() and skills.strip():

            subject, email = generate_email(
                name,
                company,
                purpose,
                skills,
                tone
            )

            st.session_state.generated_subject = subject
            st.session_state.generated_email = email

            st.success("Email generated successfully!")

        else:

            st.warning("Please fill in all fields.")


# RIGHT SIDE - EMAIL PREVIEW
with right:

    st.markdown(
        '<div class="section-title">📨 Email Preview</div>',
        unsafe_allow_html=True
    )

    st.write("Your generated email will appear here.")

    with st.container(border=True):

        if st.session_state.generated_email:

            st.markdown(
                "### :green[● Email Ready]"
            )

            st.markdown("**Email Subject**")

            st.code(
                st.session_state.generated_subject,
                language=None
            )

            st.markdown("**Email Content**")

            st.text_area(
                "Generated Email",
                value=st.session_state.generated_email,
                height=300,
                disabled=True
            )

            st.download_button(
                "📥 Download Email",
                data=(
                    f"Subject: {st.session_state.generated_subject}"
                    f"\n\n{st.session_state.generated_email}"
                ),
                file_name="cold_email.txt",
                mime="text/plain",
                use_container_width=True
            )

            st.caption(
                "💡 Tip: Use the copy icon in the code area "
                "to copy your subject."
            )

        else:

            st.info(
                "👋 Your email preview will appear here "
                "after you click Generate Cold Email."
            )

            st.markdown("""
            **What you can do:**

            - ✨ Generate personalized emails
            - 🎯 Choose different email purposes
            - 📝 Select your preferred writing tone
            - 📥 Download your generated email
            """)


# FOOTER
st.divider()

st.markdown("""
<div style="
    text-align:center;
    color:#9CA3AF;
    padding:18px;
    font-size:13px;
">
    Made with <span style="color:#10B981;">♥</span>
    using Python and Streamlit
    <br>
    AI Cold Email Studio | College Project 2026
</div>
""", unsafe_allow_html=True)
