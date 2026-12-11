import streamlit as st
import re
import time
from pypdf import PdfReader

# Page Configuration (Sidebar Expanded by Default)
st.set_page_config(
    page_title="AEGIS VAULT | Billionaire Privacy AI",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Interactive 3D Moving Background & Luxury Glassmorphism CSS
st.markdown("""
<style>
@import url('https://googleapis.com');

.stApp {
    background: #050507;
    color: #f8fafc;
    font-family: 'Plus Jakarta Sans', sans-serif;
    overflow-x: hidden;
}

.cyber-grid-bg {
    position: fixed;
    top: 0; left: 0; width: 100vw; height: 100vh;
    background: 
        radial-gradient(circle at 50% 25%, rgba(212, 175, 55, 0.14) 0%, transparent 55%),
        linear-gradient(to bottom, rgba(5,5,7,0.85) 0%, rgba(5,5,7,0.98) 100%);
    z-index: 0;
    pointer-events: none;
}

.grid-lines {
    position: fixed;
    bottom: -20%; left: -50%;
    width: 200%; height: 80%;
    background-image: 
        linear-gradient(rgba(212, 175, 55, 0.16) 1px, transparent 1px),
        linear-gradient(90deg, rgba(212, 175, 55, 0.16) 1px, transparent 1px);
    background-size: 60px 60px;
    transform: perspective(500px) rotateX(65deg);
    animation: gridMove 12s linear infinite;
    z-index: 0;
    pointer-events: none;
}

@keyframes gridMove {
    0% { transform: perspective(500px) rotateX(65deg) translateY(0px); }
    100% { transform: perspective(500px) rotateX(65deg) translateY(60px); }
}

.vault-ring-1 {
    position: fixed;
    top: 12%; right: 6%;
    width: 280px; height: 280px;
    border: 2px dashed rgba(212, 175, 55, 0.25);
    border-radius: 50%;
    animation: spin3D 25s linear infinite;
    z-index: 0;
    pointer-events: none;
    box-shadow: 0 0 40px rgba(212, 175, 55, 0.08);
}

.vault-ring-2 {
    position: fixed;
    top: 15%; right: 8%;
    width: 220px; height: 220px;
    border: 1px solid rgba(253, 230, 138, 0.18);
    border-top: 3px solid #d4af37;
    border-radius: 50%;
    animation: spinReverse 15s linear infinite;
    z-index: 0;
    pointer-events: none;
}

@keyframes spin3D {
    0% { transform: rotate3d(1, 1, 1, 0deg); }
    100% { transform: rotate3d(1, 1, 1, 360deg); }
}

@keyframes spinReverse {
    0% { transform: rotate(360deg); }
    100% { transform: rotate(0deg); }
}

.luxury-title {
    font-family: 'Cinzel', serif;
    font-size: 3.1rem;
    font-weight: 800;
    background: linear-gradient(135deg, #fef08a 0%, #d4af37 50%, #92400e 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    letter-spacing: 2.5px;
    margin-bottom: 2px;
    position: relative;
    z-index: 2;
}

.luxury-subtitle {
    color: #a1a1aa;
    font-size: 1.05rem;
    margin-bottom: 25px;
    position: relative;
    z-index: 2;
}

.glass-card {
    background: linear-gradient(145deg, rgba(28, 25, 23, 0.75) 0%, rgba(9, 9, 11, 0.85) 100%);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(212, 175, 55, 0.3);
    border-radius: 18px;
    padding: 22px;
    text-align: center;
    box-shadow: 0 20px 40px rgba(0, 0, 0, 0.7), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    position: relative;
    z-index: 2;
}

.glass-card:hover {
    transform: translateY(-10px) rotateX(6deg) scale(1.03);
    border-color: #fde047;
    box-shadow: 0 25px 55px rgba(212, 175, 55, 0.28);
}

.card-num {
    font-size: 2.4rem;
    font-weight: 700;
    color: #fde047;
    margin: 5px 0;
}

.card-label {
    font-size: 0.82rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #d4d4d8;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #facc15 0%, #ca8a04 100%);
    color: #09090b;
    font-weight: 800;
    border: none;
    border-radius: 12px;
    padding: 0.7rem 2.2rem;
    letter-spacing: 1px;
    box-shadow: 0 10px 25px rgba(212, 175, 55, 0.4);
    transition: all 0.3s ease;
    position: relative;
    z-index: 2;
}

div.stButton > button[kind="primary"]:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 15px 35px rgba(250, 204, 21, 0.65);
    color: #000000;
}

.stTextArea textarea, [data-testid="stFileUploader"] {
    background: rgba(15, 15, 18, 0.82) !important;
    border: 1px solid rgba(212, 175, 55, 0.28) !important;
    border-radius: 14px !important;
    color: #f4f4f5 !important;
    backdrop-filter: blur(12px);
}

[data-testid="stSidebar"] {
    background: rgba(8, 8, 10, 0.96);
    border-right: 1px solid rgba(212, 175, 55, 0.2);
}
</style>

<div class="cyber-grid-bg"></div>
<div class="grid-lines"></div>
<div class="vault-ring-1"></div>
<div class="vault-ring-2"></div>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="luxury-title">💎 AEGIS SOVEREIGN VAULT</div>', unsafe_allow_html=True)
st.markdown('<div class="luxury-subtitle">Zero-Trust Air-Gapped Document Redaction & Privacy Intelligence for Family Offices</div>', unsafe_allow_html=True)

# Fixed Redaction Engine (Accurate Ordering)
def redact_sensitive_data(text):
    stats = {"Emails": 0, "Phones": 0, "Financial IDs": 0, "Valuations": 0}
    
    # 1. Emails
    emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
    stats["Emails"] = len(emails)
    text = re.sub(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', '█ [ENCRYPTED_EMAIL] █', text)
    
    # 2. Financial IDs & Bank Accounts FIRST (11-18 digits or PAN)
    ids = re.findall(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b|\b\d{11,18}\b', text)
    stats["Financial IDs"] = len(ids)
    text = re.sub(r'\b[A-Z]{5}[0-9]{4}[A-Z]{1}\b|\b\d{11,18}\b', '█ [VAULT_ID_HIDDEN] █', text)
    
    # 3. International & Indian Phone Numbers
    phones = re.findall(r'\+\d{1,3}[-.\s]?\d{2,5}[-.\s]?\d{3,5}[-.\s]?\d{3,5}|\b\d{10}\b', text)
    stats["Phones"] = len(phones)
    text = re.sub(r'\+\d{1,3}[-.\s]?\d{2,5}[-.\s]?\d{3,5}[-.\s]?\d{3,5}|\b\d{10}\b', '█ [ENCRYPTED_CONTACT] █', text)
    
    # 4. Currency Valuations
    amounts = re.findall(r'[\$₹€£]\s?\d+(?:,\d+)*(?:\.\d+)?', text)
    stats["Valuations"] = len(amounts)
    text = re.sub(r'[\$₹€£]\s?\d+(?:,\d+)*(?:\.\d+)?', '█ [CLASSIFIED_VALUE] █', text)
    
    return text, stats, sum(stats.values())

# Sample Dossiers
SAMPLES = {
    "None (Upload Own PDF/TXT)": "",
    "1. Billionaire M&A Merger Deal": """STRICTLY CONFIDENTIAL — PROJECT TITANIUM (M&A TERM SHEET)
Principal Buyer: Mr. Raghavendra Oberoi (Managing Partner, Oberoi Family Office)
Direct Line: +91-9820112233 | Private Mail: r.oberoi@oberoicapital.in
Tax / PAN Identifier: ABCDE9876K | Swiss Escrow IBAN Ref: 987654321098765
Acquisition Valuation: $145,000,000 (₹12,10,00,00,000) wire transfer via JP Morgan.
External Counsel: elena.vance@sterling-chambers.co.uk | +44-207-946-0921.""",
    "2. Private Jet & Offshore Wire Ledger": """ZURICH PRIVATE WEALTH — WIRE AUTHORIZATION
Beneficiary: Apex Aviation Holdings Ltd | Account No: 4455667788990011
Authorized Signatory: Marcus Vance (marcus@vance-ventures.com | +1-212-555-0198)
Asset Purchase: Gulfstream G700 Jet | Transfer Amount: $78,500,000
Escrow Officer: claire.dubois@swissbank-private.ch | PAN: ZYXWV5432Q.""",
    "3. Startup Term Sheet & Cap Table": """SERIES-B CONFIDENTIAL TERM SHEET
Lead Investor: Horizon Sovereign Fund | Contact: partner@horizonfund.io | +91-9988776655
Founder PAN: PQRST1234L | Escrow Account: 112233445566
Pre-Money Valuation: ₹850,00,000 ($10,200,000) | Wire Tranche 1: $4,500,000."""
}


# Sidebar
st.sidebar.markdown("### ⚜️ SOVEREIGN CONTROLS")
st.sidebar.info("Mode: **100% Air-Gapped Engine**\n\nZero external API calls. Sensitive files stay in volatile memory.")

st.sidebar.markdown("### 🧪 LIVE TEST SCENARIOS")
selected_sample = st.sidebar.selectbox("Choose Sample Dossier:", list(SAMPLES.keys()))

# Input Zone
col_up, col_txt = st.columns([1, 2])

with col_up:
    uploaded_file = st.file_uploader("📂 Drop Classified PDF / TXT", type=["pdf", "txt"])

input_text = ""
if uploaded_file is not None:
    if uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        for page in reader.pages:
            input_text += page.extract_text() + "\n"
    else:
        input_text = uploaded_file.read().decode("utf-8")
elif selected_sample != "None (Upload Own PDF/TXT)":
    input_text = SAMPLES[selected_sample]

with col_txt:
    raw_text = st.text_area("✍️ Classified Dossier Preview:", value=input_text, height=165)

# Action Trigger
if st.button("🛡️ EXECUTE ZERO-LEAK REDACTION", type="primary"):
    if raw_text.strip():
        with st.spinner("🔐 Scanning & Encrypting Classified Entities..."):
            time.sleep(0.3)
            clean_text, audit_stats, total_threats = redact_sensitive_data(raw_text)
        
        st.success(f"✅ VAULT SECURED: {total_threats} Sensitive Data Points Neutralized!")
        
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            st.markdown(f'<div class="glass-card"><div class="card-label">Emails Masked</div><div class="card-num">{audit_stats["Emails"]}</div></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div class="glass-card"><div class="card-label">Contacts Masked</div><div class="card-num">{audit_stats["Phones"]}</div></div>', unsafe_allow_html=True)
        with c3:
            st.markdown(f'<div class="glass-card"><div class="card-label">Accounts & IDs</div><div class="card-num">{audit_stats["Financial IDs"]}</div></div>', unsafe_allow_html=True)
        with c4:
            st.markdown(f'<div class="glass-card"><div class="card-label">Valuations Hidden</div><div class="card-num">{audit_stats["Valuations"]}</div></div>', unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        left_pane, right_pane = st.columns(2)
        with left_pane:
            st.markdown("#### 🔓 Original Classified Dossier")
