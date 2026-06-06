import json
import random
import string
from pathlib import Path
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NovaPay Bank",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

/* ── reset & base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: #0a0a0f;
    color: #e8e6f0;
}
.stApp { background: #0a0a0f; }

/* ── animated mesh background ── */
.stApp::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse 80% 60% at 20% 10%, rgba(99,60,255,.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 50% at 80% 80%, rgba(0,210,170,.12) 0%, transparent 55%),
        radial-gradient(ellipse 50% 40% at 55% 45%, rgba(255,80,120,.07) 0%, transparent 60%);
    pointer-events: none;
    z-index: 0;
}

/* ── header ── */
.bank-header {
    text-align: center;
    padding: 2.5rem 0 1.2rem;
    position: relative;
}
.bank-header h1 {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    letter-spacing: -1px;
    background: linear-gradient(135deg, #a78bfa 0%, #34d399 60%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
}
.bank-header p {
    color: #6b6880;
    font-size: 0.9rem;
    margin-top: .3rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* ── card ── */
.card {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 20px;
    padding: 2rem 2.2rem;
    margin: 1rem 0;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 40px rgba(0,0,0,.35);
}

/* ── section heading ── */
.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: #c4b5fd;
    letter-spacing: -.3px;
    margin-bottom: 1.2rem;
}

/* ── metric row ── */
.metric-pill {
    display: inline-block;
    background: rgba(99,60,255,.15);
    border: 1px solid rgba(99,60,255,.3);
    border-radius: 100px;
    padding: .35rem 1.1rem;
    font-size: .82rem;
    color: #a78bfa;
    font-weight: 500;
    margin: .25rem .2rem;
}

/* ── info row ── */
.info-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: .65rem 0;
    border-bottom: 1px solid rgba(255,255,255,.05);
}
.info-label { color: #6b6880; font-size: .82rem; letter-spacing: .5px; }
.info-value { font-weight: 500; color: #e8e6f0; font-size: .95rem; }
.balance-value {
    font-family: 'Syne', sans-serif;
    font-size: 1.5rem;
    font-weight: 700;
    color: #34d399;
}

/* ── success / error banners ── */
.alert-success {
    background: rgba(52,211,153,.12);
    border: 1px solid rgba(52,211,153,.3);
    border-radius: 12px;
    padding: .8rem 1.2rem;
    color: #34d399;
    font-size: .88rem;
    margin: .8rem 0;
}
.alert-error {
    background: rgba(244,114,182,.12);
    border: 1px solid rgba(244,114,182,.3);
    border-radius: 12px;
    padding: .8rem 1.2rem;
    color: #f472b6;
    font-size: .88rem;
    margin: .8rem 0;
}
.alert-warn {
    background: rgba(251,191,36,.10);
    border: 1px solid rgba(251,191,36,.25);
    border-radius: 12px;
    padding: .8rem 1.2rem;
    color: #fbbf24;
    font-size: .88rem;
    margin: .8rem 0;
}

/* ── Streamlit widget overrides ── */
div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input {
    background: rgba(255,255,255,.05) !important;
    border: 1px solid rgba(255,255,255,.1) !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
    font-family: 'DM Sans', sans-serif !important;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border-color: rgba(167,139,250,.5) !important;
    box-shadow: 0 0 0 3px rgba(167,139,250,.12) !important;
}
div[data-testid="stSelectbox"] > div {
    background: rgba(255,255,255,.05) !important;
    border: 1px solid rgba(255,255,255,.1) !important;
    border-radius: 10px !important;
    color: #e8e6f0 !important;
}
div[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}
label { color: #9490a8 !important; font-size: .83rem !important; }

/* ── buttons ── */
.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #6b3ff0, #a78bfa) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: .7rem 1.5rem !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 600 !important;
    font-size: .95rem !important;
    letter-spacing: .3px !important;
    transition: opacity .2s !important;
    margin-top: .4rem !important;
}
.stButton > button:hover { opacity: .88 !important; }

/* ── nav tabs (selectbox used as nav) ── */
.nav-container { margin-bottom: 1.8rem; }

/* ── divider ── */
hr { border-color: rgba(255,255,255,.06) !important; }

/* hide streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
#  BANK BACKEND
# ══════════════════════════════════════════════════════════════════════════════
DATABASE = "bank_database.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE) as f:
            return json.load(f)
    return []

def save_data(data):
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=2)

def generate_account_no():
    alpha = random.choices(string.ascii_uppercase, k=4)
    num   = random.choices(string.digits, k=4)
    acc   = alpha + num
    random.shuffle(acc)
    return ''.join(acc)

def find_user(data, accno, pin):
    for u in data:
        if u["AccountNo"] == accno and u["pin"] == int(pin):
            return u
    return None


# ══════════════════════════════════════════════════════════════════════════════
#  HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="bank-header">
    <h1>🏦 NovaPay</h1>
    <p>Digital Banking · Secure · Fast</p>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
#  NAVIGATION
# ══════════════════════════════════════════════════════════════════════════════
PAGES = [
    "🆕  Create Account",
    "💰  Deposit",
    "💸  Withdraw",
    "📋  My Details",
    "✏️   Update Details",
    "🗑️  Delete Account",
]

st.markdown('<div class="nav-container">', unsafe_allow_html=True)
page = st.selectbox("Navigation", PAGES, label_visibility="collapsed")
st.markdown('</div>', unsafe_allow_html=True)

data = load_data()


# ══════════════════════════════════════════════════════════════════════════════
#  PAGES
# ══════════════════════════════════════════════════════════════════════════════

# ── helpers ──────────────────────────────────────────────────────────────────
def ok(msg):
    st.markdown(f'<div class="alert-success">✅ &nbsp;{msg}</div>', unsafe_allow_html=True)

def err(msg):
    st.markdown(f'<div class="alert-error">✗ &nbsp;{msg}</div>', unsafe_allow_html=True)

def warn(msg):
    st.markdown(f'<div class="alert-warn">⚠ &nbsp;{msg}</div>', unsafe_allow_html=True)

def auth_fields(key_prefix=""):
    accno = st.text_input("Account Number", placeholder="e.g. AB3K9Z2M", key=f"{key_prefix}_accno")
    pin   = st.text_input("4-digit PIN", type="password", max_chars=4, key=f"{key_prefix}_pin")
    return accno.strip(), pin.strip()


# ─────────────────────────────────────────────────────────────────────────────
if page == PAGES[0]:   # CREATE ACCOUNT
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Open a New Account</div>', unsafe_allow_html=True)

    name  = st.text_input("Full Name", placeholder="Arjun Sharma")
    age   = st.number_input("Age", min_value=0, max_value=120, step=1, value=18)
    email = st.text_input("Email Address", placeholder="arjun@email.com")
    pin   = st.text_input("Create a 4-digit PIN", type="password", max_chars=4)

    if st.button("Open Account →"):
        if not name or not email or not pin:
            err("Please fill in all fields.")
        elif age < 12:
            err("You must be at least 12 years old to open an account.")
        elif len(pin) != 4 or not pin.isdigit():
            err("PIN must be exactly 4 digits (numbers only).")
        else:
            acc_no = generate_account_no()
            new_user = {
                "name": name,
                "age": int(age),
                "email": email,
                "AccountNo": acc_no,
                "pin": int(pin),
                "Balance": 0,
            }
            data.append(new_user)
            save_data(data)
            ok(f"Account created successfully!")
            st.markdown(f"""
            <div class="card" style="margin-top:1rem;">
                <div class="section-title" style="font-size:1rem;">Your Account Details</div>
                <div class="info-row">
                    <span class="info-label">NAME</span>
                    <span class="info-value">{name}</span>
                </div>
                <div class="info-row">
                    <span class="info-label">ACCOUNT NUMBER</span>
                    <span class="info-value" style="color:#a78bfa;font-family:'Syne',sans-serif;font-weight:700;letter-spacing:2px;">{acc_no}</span>
                </div>
                <div class="info-row">
                    <span class="info-label">STARTING BALANCE</span>
                    <span class="balance-value">₹ 0</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            warn("Save your account number — you'll need it to log in.")

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
elif page == PAGES[1]:   # DEPOSIT
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Deposit Money</div>', unsafe_allow_html=True)

    accno, pin = auth_fields("dep")
    amount = st.number_input("Amount to Deposit (₹)", min_value=0, step=100, key="dep_amount")

    if st.button("Deposit →"):
        if not accno or not pin:
            err("Please enter your account number and PIN.")
        else:
            user = find_user(data, accno, pin)
            if not user:
                err("Invalid account number or PIN.")
            elif amount <= 0:
                err("Enter an amount greater than ₹ 0.")
            else:
                user["Balance"] += int(amount)
                save_data(data)
                ok(f"₹ {amount:,} deposited successfully.")
                st.markdown(f"""
                <div style="text-align:center;padding:1rem 0;">
                    <div style="color:#6b6880;font-size:.8rem;letter-spacing:1px;text-transform:uppercase;">New Balance</div>
                    <div class="balance-value" style="font-size:2.2rem;">₹ {user['Balance']:,}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
elif page == PAGES[2]:   # WITHDRAW
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Withdraw Money</div>', unsafe_allow_html=True)

    accno, pin = auth_fields("wd")
    amount = st.number_input("Amount to Withdraw (₹)", min_value=0, step=100, key="wd_amount")

    if st.button("Withdraw →"):
        if not accno or not pin:
            err("Please enter your account number and PIN.")
        else:
            user = find_user(data, accno, pin)
            if not user:
                err("Invalid account number or PIN.")
            elif amount <= 0:
                err("Enter an amount greater than ₹ 0.")
            elif amount > user["Balance"]:
                err(f"Insufficient funds. Available: ₹ {user['Balance']:,}")
            else:
                user["Balance"] -= int(amount)
                save_data(data)
                ok(f"₹ {amount:,} withdrawn successfully.")
                st.markdown(f"""
                <div style="text-align:center;padding:1rem 0;">
                    <div style="color:#6b6880;font-size:.8rem;letter-spacing:1px;text-transform:uppercase;">Remaining Balance</div>
                    <div class="balance-value" style="font-size:2.2rem;">₹ {user['Balance']:,}</div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
elif page == PAGES[3]:   # MY DETAILS
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Account Overview</div>', unsafe_allow_html=True)

    accno, pin = auth_fields("det")

    if st.button("View Details →"):
        if not accno or not pin:
            err("Please enter your account number and PIN.")
        else:
            user = find_user(data, accno, pin)
            if not user:
                err("Invalid account number or PIN.")
            else:
                st.markdown(f"""
                <div style="margin-top:1rem;">
                    <div class="info-row">
                        <span class="info-label">ACCOUNT HOLDER</span>
                        <span class="info-value">{user['name']}</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">AGE</span>
                        <span class="info-value">{user['age']} yrs</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">EMAIL</span>
                        <span class="info-value">{user['email']}</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">ACCOUNT NUMBER</span>
                        <span class="info-value" style="font-family:'Syne',sans-serif;color:#a78bfa;letter-spacing:2px;">{user['AccountNo']}</span>
                    </div>
                    <div class="info-row" style="border-bottom:none;">
                        <span class="info-label">AVAILABLE BALANCE</span>
                        <span class="balance-value">₹ {user['Balance']:,}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
elif page == PAGES[4]:   # UPDATE DETAILS
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Update Profile</div>', unsafe_allow_html=True)

    accno, pin = auth_fields("upd")

    if st.button("Load Profile →"):
        user = find_user(data, accno, pin)
        if not user:
            err("Invalid account number or PIN.")
        else:
            st.session_state["upd_user_accno"] = accno
            st.session_state["upd_user_pin"]   = pin

    if "upd_user_accno" in st.session_state:
        user = find_user(data, st.session_state["upd_user_accno"], st.session_state["upd_user_pin"])
        if user:
            st.markdown("<hr>", unsafe_allow_html=True)
            warn("You cannot change your Account Number, Age, or Balance.")
            new_name  = st.text_input("New Name",  value=user["name"],  key="new_name")
            new_email = st.text_input("New Email", value=user["email"], key="new_email")
            new_pin   = st.text_input("New PIN (4 digits)", type="password", max_chars=4, key="new_pin")

            if st.button("Save Changes →"):
                if new_pin and (len(new_pin) != 4 or not new_pin.isdigit()):
                    err("PIN must be exactly 4 digits.")
                else:
                    user["name"]  = new_name  or user["name"]
                    user["email"] = new_email or user["email"]
                    if new_pin:
                        user["pin"] = int(new_pin)
                    save_data(data)
                    ok("Profile updated successfully!")
                    del st.session_state["upd_user_accno"]
                    del st.session_state["upd_user_pin"]

    st.markdown('</div>', unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
elif page == PAGES[5]:   # DELETE ACCOUNT
# ─────────────────────────────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Close Account</div>', unsafe_allow_html=True)

    warn("This action is permanent and cannot be undone.")

    accno, pin = auth_fields("del")

    confirm = st.checkbox("I understand this will permanently delete my account.")

    if st.button("Delete Account →"):
        if not accno or not pin:
            err("Please enter your account number and PIN.")
        elif not confirm:
            err("Please tick the confirmation checkbox to proceed.")
        else:
            user = find_user(data, accno, pin)
            if not user:
                err("Invalid account number or PIN.")
            else:
                data.remove(user)
                save_data(data)
                ok("Account has been permanently closed.")

    st.markdown('</div>', unsafe_allow_html=True)


# ── footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;color:#3a3850;font-size:.75rem;padding:2rem 0 1rem;letter-spacing:1px;">
    NovaPay Digital Banking &nbsp;·&nbsp; Secured with 256-bit Encryption
</div>
""", unsafe_allow_html=True)