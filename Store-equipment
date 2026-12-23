
import streamlit as st
import pandas as pd

# ==================================
# CONFIGURATION
# ==================================

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSutaIbSQGZFtuj7el4sar2_iFPnD7jL1x2UAPxduc4YyD1Gw3UCY1SWUpQDbgEqoglU7a8Rk3iLj3s/pub?output=csv"

st.set_page_config(
    page_title="STORE EQUIPMENT",
    page_icon="📦",
    layout="wide"
)

# ==================================
# DESIGN
# ==================================

st.markdown("""
<style>
.stApp {
    background-color: #f4f6f9;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    color: #183153;
}
</style>
""", unsafe_allow_html=True)

# ==================================
# LOAD GOOGLE SHEETS
# ==================================

@st.cache_data(ttl=60)
def load_data():

    df = pd.read_csv(SHEET_URL)

    # ใช้หัวตารางตามลำดับ A-F
    if len(df.columns) < 6:
        raise ValueError("Google Sheets ต้องมีข้อมูลอย่างน้อย 6 คอลัมน์")

    df = df.iloc[:, :6].copy()

    df.columns = [
        "code",
        "name",
        "quantity",
        "unit",
        "detail",
        "image_url"
    ]

    return df.fillna("")


# ==================================
# HEADER
# ==================================

st.title("📦 STORE EQUIPMENT")
st.caption("ระบบค้นหาและตรวจสอบอุปกรณ์ภายใน Store")

st.divider()

# ==================================
# DATA
# ==================================

try:
    df = load_data()

except Exception as e:
    st.error("ไม่สามารถเชื่อมต่อ Google Sheets ได้")
    st.code(str(e))
    st.stop()

# ==================================
# SUMMARY
# ==================================

total_items = len(df)

total_quantity = pd.to_numeric(
    df["quantity"], errors="coerce"
).fillna(0).sum()

col1, col2 = st.columns(2)

col1.metric("📋 รายการอุปกรณ์", total_items)

col2.metric("📦 จำนวนรวม", f"{total_quantity:,.0f}")

st.divider()

# ==================================
# SEARCH
# ==================================

st.subheader("🔎 ค้นหาอุปกรณ์")

keyword = st.text_input(
    "ค้นหาสิ่งของ",
    placeholder="ค้นหาด้วยชื่อสินค้า หรือ Code..."
)

# ==================================
# FILTER
# ==================================

result = df.copy()

if keyword.strip():

    mask = result.astype(str).apply(
        lambda col: col.str.contains(
            keyword.strip(),
            case=False,
            regex=False,
            na=False
        )
    ).any(axis=1)

    result = result[mask]

# ==================================
# DISPLAY
# ==================================

st.subheader("รายการอุปกรณ์ใน Store")

st.caption(f"พบทั้งหมด {len(result)} รายการ")

if result.empty:

    st.info("ไม่พบรายการอุปกรณ์")

else:

    for _, item in result.iterrows():

        with st.container(border=True):

            left, right = st.columns([1, 3])

            with left:

                img = str(item["image_url"]).strip()

                if img.startswith(("https://", "http://")):

                    st.image(
                        img,
                        use_container_width=True
                    )

                else:
                    st.markdown("# 📦")

            with right:

                st.subheader(str(item["name"]))

                st.caption(f"CODE: {item['code']}")

                st.markdown(
                    f"**จำนวน:** {item['quantity']} {item['unit']}"
                )

                if str(item["detail"]).strip():

                    with st.expander("ดูรายละเอียด"):
                        st.write(item["detail"])

# ==================================
# REFRESH
# ==================================

st.divider()

if st.button("🔄 รีเฟรชข้อมูล"):

    load_data.clear()
    st.rerun()

st.caption("STORE EQUIPMENT | Inventory System")
