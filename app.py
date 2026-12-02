import streamlit as st

st.set_page_config(page_title="Customer Churn Prediction", layout="wide")

CSS = "<" + "style>" + """
html, body, [class*="css"] { font-size: 18px; }
.block-container { padding: 2rem 3rem; max-width: 100%; }
label p { font-size: 1.25rem !important; font-weight: 600; }
input, [data-baseweb="select"] div, [data-baseweb="select"] span, [data-testid="stRadio"] label p,
[data-testid="stFormSubmitButton"] button p { font-size: 1.15rem !important; }[role="tab"], [data-testid="stTabs"] > div:first-child button { flex: 1 1 0 !important; justify-content: center !important; padding: 0.9rem 0 !important; }
[role="tab"] *, [data-testid="stTabs"] > div:first-child button * { font-size: 1.4rem !important; font-weight: 700 !important; }
.hero {
    height: 140px; display: flex; align-items: center;
    padding: 0 1.8rem; border-radius: 18px;
    background: linear-gradient(120deg, rgba(255,75,75,0.18), rgba(99,102,241,0.18));
    border: 1px solid rgba(255,255,255,0.08);
}
.hero h1 { margin: 0; font-size: 2.4rem; }
.stat-card {
    padding: 1.1rem 1.3rem; border-radius: 16px;
    background: rgba(128,128,128,0.08);
    border-left: 6px solid var(--accent);
}
.stat-card .value { font-size: 2rem; font-weight: 700; color: var(--accent); }
.stat-card .label { font-size: 1rem; opacity: 0.8; }
""" + "</" + "style>"
st.markdown(CSS, unsafe_allow_html=True)

# 1. Logo and title
logo_col, title_col = st.columns([1, 9], vertical_alignment="center")
with logo_col:
    st.image("assets/project-logo.jpg", width=140)
with title_col:
    st.markdown(
        '<div class="hero"><h1>E-Commerce Customer Churn Prediction</h1></div>',
        unsafe_allow_html=True,
    )

st.write("")

# 2. Key statistics
stats = [
    ("5,630", "Total Customers", "#6366F1"),
    ("948", "Churned Customers", "#FF4B4B"),
    ("16.84%", "Churn Rate", "#F59E0B"),
    ("4,504 / 1,126", "Train / Test Split", "#10B981"),
]
for col, (value, label, color) in zip(st.columns(4), stats):
    col.markdown(
        f'<div class="stat-card" style="--accent:{color}">'
        f'<div class="value">{value}</div><div class="label">{label}</div></div>',
        unsafe_allow_html=True,
    )

st.write("")
st.write("")
# ---------------------------------------------------------------------------
# 3. Customer information (left)  +  result & insights (right)
# ---------------------------------------------------------------------------
form_col, side_col = st.columns(2, gap="large")

with form_col:
    st.subheader("Customer Information")

    with st.form("customer_form", border=True):
        tab1, tab2, tab3 = st.tabs(["Profile", "Orders", "App & Experience"])

        with tab1:
            a, b = st.columns(2)
            gender = a.selectbox("Gender", ["Female", "Male"])
            marital_status = b.selectbox("Marital Status", ["Divorced", "Married", "Single"])
            city_tier = a.selectbox("City Tier", [1, 2, 3])
            tenure = b.number_input("Tenure (months)", min_value=0, max_value=61, value=9)
            number_of_address = a.number_input("Number of Addresses", min_value=1, max_value=22, value=3)
            warehouse_to_home = b.number_input("Warehouse to Home Distance", min_value=5, max_value=127, value=14)

        with tab2:
            a, b = st.columns(2)
            prefered_order_cat = a.selectbox(
                "Preferred Order Category",
                ["Fashion", "Grocery", "Laptop & Accessory", "Mobile Phone", "Others"],
            )
            order_count = b.number_input("Order Count", min_value=1, max_value=16, value=2)
            coupon_used = a.number_input("Coupons Used", min_value=0, max_value=16, value=1)
            order_amount_hike = b.number_input(
                "Order Amount Hike From Last Year (%)", min_value=11, max_value=26, value=15
            )
            cashback_amount = a.number_input(
                "Cashback Amount", min_value=0.0, max_value=324.99, value=163.76, step=0.01
            )
            day_since_last_order = b.number_input(
                "Days Since Last Order (optional)", min_value=0, max_value=46, value=None
            )

        with tab3:
            a, b = st.columns(2)
            preferred_login_device = a.selectbox("Preferred Login Device", ["Computer", "Mobile Phone"])
            preferred_payment_mode = b.selectbox(
                "Preferred Payment Mode",
                ["Cash on Delivery", "Credit Card", "Debit Card", "E wallet", "UPI"],
            )
            number_of_device_registered = a.number_input(
                "Number of Devices Registered", min_value=1, max_value=6, value=4
            )
            hour_spend_on_app = b.number_input(
                "Hours Spent on App (optional)", min_value=0, max_value=5, value=None
            )
            satisfaction_score = a.slider("Satisfaction Score", min_value=1, max_value=5, value=3)
            complain = b.radio("Complained Recently?", ["No", "Yes"], horizontal=True)

        predict_button = st.form_submit_button("Predict Churn", type="primary", width="stretch")

# All 18 inputs, named exactly as in input_spec.csv (ready for Task 4)
customer_data = {
    "Tenure": tenure,
    "CityTier": city_tier,
    "WarehouseToHome": warehouse_to_home,
    "HourSpendOnApp": hour_spend_on_app,
    "NumberOfDeviceRegistered": number_of_device_registered,
    "SatisfactionScore": satisfaction_score,
    "NumberOfAddress": number_of_address,
    "Complain": 1 if complain == "Yes" else 0,
    "OrderAmountHikeFromlastYear": order_amount_hike,
    "CouponUsed": coupon_used,
    "OrderCount": order_count,
    "DaySinceLastOrder": day_since_last_order,
    "CashbackAmount": cashback_amount,
    "PreferredLoginDevice": preferred_login_device,
    "PreferredPaymentMode": preferred_payment_mode,
    "Gender": gender,
    "PreferedOrderCat": prefered_order_cat,
    "MaritalStatus": marital_status,
}

with side_col:
    # -----------------------------------------------------------------------
    # 4. Prediction result area
    # -----------------------------------------------------------------------
    st.subheader("Prediction Result")
    with st.container(border=True):
        if predict_button:
            # Task 4: connect preprocessing.py + models/final_model.joblib here
            st.info("Customer details received. The prediction will appear here once the model is connected.")
        else:
            st.write("Fill in the customer information and press **Predict Churn**.")

    # -----------------------------------------------------------------------
    # 5. Analysis charts
    # -----------------------------------------------------------------------
    st.subheader("Analysis Insights")
    with st.container(border=True):
        chart1, chart2 = st.tabs(["Tenure", "Complaints"])
        with chart1:
            st.image("figures/tenure_vs_churn.png", width="stretch")
            st.caption("Churned customers have much shorter tenure.")
        with chart2:
            st.image("figures/complaints_vs_churn.png", width="stretch")
            st.caption("Customers who complained churn almost 3x more.")
