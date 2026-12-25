import streamlit as st
import numpy as np

st.set_page_config(page_title="LWE CryptoLab", page_icon="🔐")
if "active_lab" not in st.session_state:
    st.session_state.active_lab = "Home"


st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0B1020, #17142B);
    color: #F5F3FF;
}
input, textarea {
    background-color: #111827 !important;
    color: #F5F3FF !important;
    border: 1px solid #64748B !important;
}

div[data-baseweb="input"] input {
    background-color: #111827 !important;
    color: #F5F3FF !important;
}

div[data-testid="stAlert"] {
    background-color: #1E293B !important;
    color: #F5F3FF !important;
}
div[data-testid="stAlert"] p {
    color: #FFFFFF !important;
    font-size: 18px !important;
}

div[data-testid="stSuccess"] {
    background-color: #172554 !important;
    color: #FFFFFF !important;
    border: 1px solid #38BDF8 !important;
}

div[data-testid="stSuccess"] p {
    color: #FFFFFF !important;
}

h1, h2, h3 {
    color: #C4B5FD !important;
}

p, label {
    color: #E2E8F0 !important;
}

div.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #06B6D4);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
}

div.stButton > button:hover {
    border: 1px solid #C4B5FD;
    color: white;
}
div[data-baseweb="input"] input,
div[data-baseweb="input"] textarea {
    background-color: #111827 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

div[data-baseweb="input"] {
    background-color: #111827 !important;
}

div[data-testid="stNumberInput"] button {
    color: #FFFFFF !important;
    background-color: #374151 !important;
}s
div[data-testid="stNumberInput"] input {
    background-color: #111827 !important;
    color: #FFFFFF !important;
    border: 1px solid #64748B !important;
}

div[data-testid="stNumberInput"] button {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
}
div[data-testid="stAlert"] {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #475569 !important;
}

div[data-testid="stAlert"] p {
    color: #FFFFFF !important;
}
div[data-testid="stAlert"] {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #475569 !important;
}

div[data-testid="stAlert"] p {
    color: #FFFFFF !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
    background: linear-gradient(135deg, #111827, #172554, #1e3a8a);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #38BDF8;
    text-align: center;
    margin-bottom: 20px;
">
    <h1 style="color:#FFFFFF; font-size:38px;">
        🔐 LWE CryptoLab
    </h1>
    <h3 style="color:#7DD3FC;">
        Post-Quantum Cryptography Learning Platform
    </h3>
    <p style="color:#E2E8F0; font-size:17px;">
        Explore the mathematics behind Learning With Errors (LWE).
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()
st.markdown("""
<div style="
    background: linear-gradient(135deg, #172554, #1D4ED8);
    border: 1px solid #38BDF8;
    border-radius: 16px;
    padding: 22px;
    margin: 20px 0;
    color: white;
">
    <h2 style="color: #FFFFFF;">Welcome to CryptoLab</h2>
    <p style="font-size: 17px; color: #E0F2FE;">
        Explore the mathematical foundations of
        Learning With Errors (LWE).
    </p>
    <p style="color: #BAE6FD;">
        Learn • Experiment • Understand
    </p>
</div>
""", unsafe_allow_html=True)
st.latex(r"b = As + e \pmod q")


col1, col2, col3, col4, col5 = st.columns(5)

card_style = """
background: linear-gradient(145deg, #172554, #1E40AF);
color: #FFFFFF;
padding: 22px 10px;
border: 1px solid #38BDF8;
border-radius: 14px;
text-align: center;
height: 180px;
box-shadow: 0 4px 15px rgba(0,0,0,0.25);
"""

with col1:
    if st.button("01\nModular Arithmetic\nNumber Theory", use_container_width=True):
        st.session_state.active_lab = "Modular Arithmetic"
        st.rerun()

with col2:
    if st.button("02\nLWE Key Generation\nSecret & Public Keys", use_container_width=True):
        st.session_state.active_lab = "LWE Key Generation"
        st.rerun()

with col3:
    if st.button("03\nMatrix & Vector Lab\nLinear Algebra", use_container_width=True):
        st.session_state.active_lab = "Matrix & Vector"
        st.rerun()

with col4:
    if st.button("04\nToy Encryption\nEncryption & Decryption", use_container_width=True):
        st.session_state.active_lab = "Toy Encryption"
        st.rerun()

with col5:
    if st.button("05\nAbout & References\nLearn More", use_container_width=True):
        st.session_state.active_lab = "About & References"
        st.rerun()

st.markdown(
    "<div style='background:#111827; color:white; padding:15px; border-radius:10px;'>Educational demonstration only. Not secure encryption.</div>",
    unsafe_allow_html=True
)
st.divider()
if st.session_state.active_lab == "Modular Arithmetic":
    st.header("1. Modular Arithmetic Lab")

    q = st.number_input("Enter modulus q", min_value=2, value=7)
    number = st.number_input("Enter a number", value=15)

    if st.button("Calculate Modulo"):
        st.success(f"{number} mod {q} = {number % q}")
    st.divider()

if st.session_state.active_lab == "LWE Key Generation":
    st.header("2. LWE Key Generation Lab")



    st.subheader("Choose Modulus q")
    lwe_q = st.number_input("Enter modulus q", min_value=2, value=7, step=1, key="lwe_q")

    st.subheader("Public Matrix A")

    col1, col2 = st.columns(2)

    with col1:
        a11 = st.number_input("A[1,1]", value=1, step=1)
        a21 = st.number_input("A[2,1]", value=3, step=1)

    with col2:
        a12 = st.number_input("A[1,2]", value=2, step=1)
        a22 = st.number_input("A[2,2]", value=4, step=1)

    st.subheader("Secret Vector s")

    s1 = st.number_input("s[1]", value=2, step=1)
    s2 = st.number_input("s[2]", value=1, step=1)

    st.subheader("Error Vector e")

    e1 = st.number_input("e[1]", value=1, step=1)
    e2 = st.number_input("e[2]", value=2, step=1)

    if st.button("Generate LWE Keys"):

        A = np.array([[a11, a12], [a21, a22]])
        s = np.array([[s1], [s2]])
        e = np.array([[e1], [e2]])
        As = A @ s
        total = As + e
        b = total % lwe_q

        st.subheader("Step-by-Step Calculation")
        st.write("Step 1: A × s")
        st.write(As)

        st.write("Step 2: A × s + e")
        st.write(total)

        st.write("Step 3: Apply modulo q")
        st.write(f"q = {lwe_q}")

        st.success("Final Public Vector b:")
        st.write(b)

        st.write("Public Matrix A:")
        st.write(A)

        st.write("Secret Vector s:")
        st.write(s)

        st.write("Error Vector e:")
        st.write(e)

        st.latex(r"b = As + e \pmod q")
        st.info("Educational LWE demonstration only. Not secure encryption.")
    

    st.divider()
if st.session_state.active_lab == "Matrix & Vector":
    st.header("3. Matrix & Vector Lab")

    st.write("Enter values to calculate Matrix Multiplication.")

    st.subheader("Matrix A")

    col1, col2 = st.columns(2)

    with col1:
        m11 = st.number_input("M[1,1]", value=1, step=1)
        m21 = st.number_input("M[2,1]", value=3, step=1)

    with col2:
            m12 = st.number_input("M[1,2]", value=2, step=1)
            m22 = st.number_input("M[2,2]", value=4, step=1)
    st.subheader("Vector x")

    x1 = st.number_input("x[1]", value=2, step=1)
    x2 = st.number_input("x[2]", value=1, step=1)

    if st.button("Calculate Matrix Multiplication"):

        M = np.array([[m11, m12], [m21, m22]])
        x = np.array([[x1], [x2]])

        result = M @ x

        st.write("Matrix A:")
        st.write(M)

        st.write("Vector x:")
        st.write(x)

        st.write("Result A × x:")
        st.success(str(result))

        st.latex(r"Ax = \begin{bmatrix}a&b\\c&d\end{bmatrix}\begin{bmatrix}x_1\\x_2\end{bmatrix}")

    st.divider()
if st.session_state.active_lab == "Toy Encryption":
    st.header("4. Toy Encryption & Decryption Lab")

    st.markdown(
        "<div style='background:#111827; color:#FFFFFF; padding:15px; border-radius:10px;'>Try a simple educational message transformation.</div>",
        unsafe_allow_html=True
    )

    message = st.text_input("Enter your message", key="toy_message")

    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    shifted = "DEFGHIJKLMNOPQRSTUVWXYZABCdefghijklmnopqrstuvwxyzabc"

    encrypt_table = str.maketrans(alphabet, shifted)
    decrypt_table = str.maketrans(shifted, alphabet)

    if "toy_cipher" not in st.session_state:
        st.session_state.toy_cipher = ""

    if "toy_plain" not in st.session_state:
        st.session_state.toy_plain = ""

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Encrypt Message"):
            st.session_state.toy_cipher = message.translate(encrypt_table)
            st.session_state.toy_plain = ""

    with col2:
        if st.button("Decrypt Message"):
            if st.session_state.toy_cipher:
                st.session_state.toy_plain = st.session_state.toy_cipher.translate(decrypt_table)
            else:
                st.warning("Please encrypt a message first.")

    if st.session_state.toy_cipher:
        st.subheader("Encrypted Message")
        st.markdown(f"<div style='background-color:#111827; color:white; padding:20px; border-radius:10px; font-size:20px; font-weight:bold;'>{st.session_state.toy_cipher}</div>", unsafe_allow_html=True)

    if st.session_state.toy_plain:
        st.subheader("Decrypted Message")
        st.markdown(f"<div style='background-color:#111827; color:white; padding:20px; border-radius:10px; font-size:20px; font-weight:bold;'>{st.session_state.toy_plain}</div>", unsafe_allow_html=True)

    st.markdown(
        "<div style='background-color:#111827; color:white; padding:20px; border-radius:10px;'>Educational toy cipher only. This is not actual LWE encryption or secure cryptography.</div>",
        unsafe_allow_html=True
    )
    st.divider()
if st.session_state.active_lab == "About & References":
    st.header("5. About & References")

    st.subheader("About LWE CryptoLab")

    st.write("""
    LWE CryptoLab is an educational project designed to
    demonstrate the mathematical foundations of
    Lattice-Based Post-Quantum Cryptography.

    It helps students understand modular arithmetic,
    matrix operations, LWE key generation and basic
    message transformation.
    """)

    st.subheader("What is Learning With Errors (LWE)?")

    st.latex(r"b = As + e \pmod{q}")

    st.write("""
    LWE is a mathematical problem that forms the
    foundation of several lattice-based cryptographic
    constructions.
    """)

    st.markdown("""
    - **A:** Public matrix
    - **s:** Secret vector
    - **e:** Error vector
    - **b:** Public vector
    - **q:** Modulus
    """)

    st.subheader("Project Features")

    st.markdown("""
    1. Modular Arithmetic Lab
    2. LWE Key Generation Lab
    3. Matrix & Vector Lab
    4. Toy Encryption & Decryption Lab
    5. About & References
    """)

    st.subheader("Important Note")

    st.markdown("""
    <div style="
    background-color:#172554;
    color:#FFFFFF;
    padding:20px;
    border-radius:10px;
    border:1px solid #38BDF8;
    ">
    <b>Important Note:</b><br><br>
    This project is for educational purposes only.<br>
    The toy cipher is not actual LWE encryption.<br>
    It does not provide real-world cryptographic security.<br>
    Do not use it to protect actual data.
    </div>
    """, unsafe_allow_html=True)

    st.subheader("References")

    st.markdown("""
    1. Oded Regev (2005) — On Lattices, Learning with Errors,
    Random Linear Codes, and Cryptography.

    2. NIST — FIPS 203: Module-Lattice-Based Key-Encapsulation
    Mechanism (ML-KEM), 2024.

    3. Introduction to Lattice-Based Cryptography.
    """)

    st.markdown("""
    <div style="
    background-color:#111827;
    color:#FFFFFF;
    padding:18px;
    border-radius:12px;
    border:1px solid #38BDF8;
    text-align:center;
    font-size:18px;
    font-weight:bold;">
    Thank you for exploring LWE CryptoLab!
    </div>
    """, unsafe_allow_html=True)