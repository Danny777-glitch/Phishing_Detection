import streamlit as st
import pickle
import numpy as np

st.set_page_config(
    page_title="Phishing Threat Detector",
    page_icon="🛡️",
    layout="wide"
)

model = pickle.load(open("phishing_tree_model.pkl", "rb"))
features_list = pickle.load(open("features_list.pkl", "rb"))

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #090d16, #111827, #070a12);
}
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #00ff66;
    text-shadow: 0 0 10px rgba(0, 255, 102, 0.3);
    margin-bottom: 5px;
}
.sub-title {
    text-align: center;
    font-size: 18px;
    color: #94a3b8;
    margin-bottom: 35px;
}
.card {
    background: rgba(17, 24, 39, 0.7);
    padding: 25px;
    border-radius: 16px;
    border: 1px solid rgba(0, 255, 102, 0.15);
    box-shadow: 0px 8px 32px rgba(0, 0, 0, 0.5);
    margin-bottom: 20px;
}
.stButton>button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    background: #00ff66;
    color: #090d16;
    font-size: 20px;
    font-weight: bold;
    border: none;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(0, 255, 102, 0.2);
}
.stButton>button:hover {
    background: #00cc52;
    color: #ffffff;
    box-shadow: 0 4px 25px rgba(0, 255, 102, 0.4);
    transform: translateY(-2px);
}
.threat-badge {
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin-top: 15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">🛡️ CyberGuard Phishing Detector</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-title">Check if a Website is Safe or Fake</p>', unsafe_allow_html=True)

st.sidebar.title("⚡ Model Information")
st.sidebar.success("Algorithm: Decision Tree")
st.sidebar.metric("Accuracy", "94.66%")
st.sidebar.metric("Cross Validation", "94.32%")
st.sidebar.divider()
st.sidebar.info(
    """
    **Dataset Info:**
    - Source: Phishing Website Dataset
    """
)

left, right = st.columns(2)

with left:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("<h3 style='color:#00ff66;margin-top:0;'>🔒 Link & Domain Security</h3>", unsafe_allow_html=True)
    
    ssl = st.selectbox(
        "SSL Certificate Status (HTTPS)",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 No SSL / Untrusted Site (-1)" if x == -1 else ("🟡 Suspicious Certificate (0)" if x == 0 else "🟢 Valid HTTPS / Trusted Site (1)"),
        index=2
    )
    
    prefix_suffix = st.selectbox(
        "Has Dash/Hyphen (-) in Domain Name?",
        options=[-1, 1],
        format_func=lambda x: "🔴 Yes: Fake Website Trick (-1)" if x == -1 else "🟢 No: Normal Domain Format (1)",
        index=1
    )
    
    sub_domain = st.selectbox(
        "Number of Subdomains",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 Too Many Subdomains / High Risk (-1)" if x == -1 else ("🟡 Normal Subdomain Count (0)" if x == 0 else "🟢 Clean Single Domain (1)"),
        index=2
    )
    
    domain_len = st.selectbox(
        "Domain Registration Period",
        options=[-1, 1],
        format_func=lambda x: "🔴 Short-Term: Expires in ≤ 1 Year (-1)" if x == -1 else "🟢 Long-Term: Valid for > 1 Year (1)",
        index=1
    )
    
    google_index = st.selectbox(
        "Is Webpage Indexed on Google?",
        options=[-1, 1],
        format_func=lambda x: "🔴 No: Website is Hidden From Google (-1)" if x == -1 else "🟢 Yes: Verified by Google Crawler (1)",
        index=1
    )
    st.markdown('</div>', unsafe_allow_html=True)

with right:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("<h3 style='color:#00ff66;margin-top:0;'>🌐 Content & Traffic Analytics</h3>", unsafe_allow_html=True)
    
    anchor = st.selectbox(
        "Unsafe Links inside Webpage (Anchor Tags)",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 High Risk: Most Links are Unsafe (-1)" if x == -1 else ("🟡 Medium Risk: Some Unsafe Links (0)" if x == 0 else "🟢 Low Risk: Safe Links Layout (1)"),
        index=2
    )
    
    traffic = st.selectbox(
        "Global Web Traffic Rank (Alexa)",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 No Traffic: Unknown / Brand New Site (-1)" if x == -1 else ("🟡 Medium Traffic Rank (0)" if x == 0 else "🟢 High Traffic: Very Popular Site (1)"),
        index=2
    )
    
    links_tags = st.selectbox(
        "External Link References (Meta / Scripts)",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 Suspicious: Too Many External Links (-1)" if x == -1 else ("🟡 Normal External Link Count (0)" if x == 0 else "🟢 Safe: Clean Local Codebase (1)"),
        index=2
    )
    
    links_pointing = st.selectbox(
        "Number of Backlinks Pointing to Page",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 Isolated: 0 External Sites Trust This Page (-1)" if x == -1 else ("🟡 Low Authority: 1 - 2 Backlinks (0)" if x == 0 else "🟢 Safe Node: Many Trusted Backlinks (1)"),
        index=2
    )
    
    sfh = st.selectbox(
        "Server Form Handler (SFH) Behaviour",
        options=[-1, 0, 1],
        format_func=lambda x: "🔴 Danger: Submits Data to Blank or External Links (-1)" if x == -1 else ("🟡 Warning: Submits Data to Different Domain (0)" if x == 0 else "🟢 Safe: Submits Data Privately on Same Site (1)"),
        index=2
    )
    st.markdown('</div>', unsafe_allow_html=True)

predict_btn = st.button("🛡️ Scan Website Security")

if predict_btn:
    input_vector = np.array([[ssl, anchor, traffic, links_tags, prefix_suffix, sub_domain, links_pointing, sfh, google_index, domain_len]])
    
    prediction = model.predict(input_vector)[0]
    probabilities = model.predict_proba(input_vector)[0]
    
    st.markdown("<h2 style='color:#ffffff;'>📊 Scan Results</h2>", unsafe_allow_html=True)
    
    phishing_probability = probabilities[0]
    
    if prediction == -1:
        st.error("🚨 ALERT: Phishing Website Detected!")
        
        if phishing_probability >= 0.85:
            threat_level = "HIGH THREAT"
            badge_color = "#7f1d1d"
            text_color = "#f87171"
        else:
            threat_level = "MEDIUM THREAT"
            badge_color = "#b45309"
            text_color = "#fbbf24"
            
        st.markdown(f"""
        <div class="threat-badge" style="background:{badge_color}; color:{text_color}; border: 1px solid {text_color}44;">
            ⚠️ THREAT LEVEL: {threat_level}
        </div>
        """, unsafe_allow_html=True)
        
    else:
        st.success("✅ SAFE: Legitimate Website Verified!")
        
        st.markdown("""
        <div class="threat-badge" style="background:#14532d; color:#4ade80; border: 1px solid #4ade8044;">
            🛡️ THREAT LEVEL: LOW (Safe Site)
        </div>
        """, unsafe_allow_html=True)

st.divider()
st.caption("Developed using Streamlit ❤️")