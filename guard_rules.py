import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Smart Study & Daily Budget Guard",
    layout="wide",
)

st.title("Smart Study & Daily Budget Guard")
st.write("बजट उपयोग (`used_pct`), उछाल अनुपात (`jump_ratio`), स्टेटस और सुरक्षित सीमा (`Safe Cap`) जाँचें।")

with st.sidebar:
    st.header("नियम और थ्रेशोल्ड (Rules)")
    budget = st.number_input("मासिक बजट (₹)", min_value=100.0, value=10000.0, step=500.0)
    spent = st.number_input("अब तक कुल खर्च (₹)", min_value=0.0, value=8200.0, step=200.0)
    expense = st.number_input("नया खर्च (₹)", min_value=0.0, value=1500.0, step=100.0)
    avg_expense = st.number_input("श्रेणी का औसत खर्च (₹)", min_value=1.0, value=600.0, step=50.0)
    safe_factor = st.slider("Safe Cap Multiplier", min_value=1.0, max_value=2.0, value=1.25, step=0.05)

used_pct = round((spent / budget) * 100, 2)
jump_ratio = round(expense / avg_expense, 2)
remaining = round(budget - spent, 2)
safe_cap = round(avg_expense * safe_factor, 2)

if jump_ratio >= 2.0 and used_pct >= 80.0:
    status = "HIGH_ALERT"
    advice = f"अतिरिक्त खर्च तुरंत रोकें और आगे के खर्च ₹{safe_cap:.2f} की सुरक्षित सीमा के अंदर रखें।"
elif jump_ratio >= 1.5 or used_pct >= 85.0:
    status = "WATCH_CLOSELY"
    advice = f"खर्च पर करीबी नज़र रखें और सुरक्षित सीमा ₹{safe_cap:.2f} से ऊपर न जाने दें।"
else:
    status = "SAFE"
    advice = f"स्थिति सामान्य और सुरक्षित है। अगली सुरक्षित सीमा ₹{safe_cap:.2f} है।"

col1, col2, col3, col4 = st.columns(4)
col1.metric("Status", status)
col2.metric("Used %", f"{used_pct}%", f"Remaining: ₹{remaining:.2f}")
col3.metric("Jump Ratio", f"{jump_ratio}x", f"Avg: ₹{avg_expense:.2f}")
col4.metric("Safe Cap", f"₹{safe_cap:.2f}")

if status == "HIGH_ALERT":
    st.error(f"**{status}:** {advice}")
elif status == "WATCH_CLOSELY":
    st.warning(f"**{status}:** {advice}")
else:
    st.success(f"**{status}:** {advice}")

sample_rows = [
    {"Case": "Normal Expense", "Budget": 10000, "Spent": 3500, "Expense": 550, "Avg": 600},
    {"Case": "High Spike Near Limit", "Budget": 10000, "Spent": 8200, "Expense": 1500, "Avg": 600},
    {"Case": "Budget Near Limit", "Budget": 10000, "Spent": 8800, "Expense": 500, "Avg": 600},
    {"Case": "Moderate Jump", "Budget": 10000, "Spent": 4500, "Expense": 960, "Avg": 600},
]

table_data = []
for row in sample_rows:
    u_pct = round((row["Spent"] / row["Budget"]) * 100, 2)
    j_rat = round(row["Expense"] / row["Avg"], 2)
    if j_rat >= 2.0 and u_pct >= 80.0:
        st_label = "HIGH_ALERT"
    elif j_rat >= 1.5 or u_pct >= 85.0:
        st_label = "WATCH_CLOSELY"
    else:
        st_label = "SAFE"
    table_data.append(
        {
            "Case": row["Case"],
            "Used %": f"{u_pct}%",
            "Jump Ratio": f"{j_rat}x",
            "Status": st_label,
            "Safe Cap": f"₹{round(row['Avg'] * safe_factor, 2):.2f}",
        }
    )

st.subheader("सैंपल टेस्ट केसेस")
st.dataframe(pd.DataFrame(table_data), use_container_width=True)
