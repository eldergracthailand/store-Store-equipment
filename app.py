
import streamlit as st
import pandas as pd

# -----------------------------
# ตั้งค่าหน้าเว็บ
# -----------------------------
st.set_page_config(
    page_title="STORE EQUIPMENT",
    page_icon="📦",
    layout="wide"
)

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSutaIbSQGZFtuj7el4sar2_iFPnD7jL1x2UAPxduc4YyD1Gw3UCY1SWUpQDbgEqoglU7a8Rk3iLj3s/pub?output=csv"

# -----------------------------
# ปรับแต่งตัวอักษรและสี
# -----------------------------
st.markdown("""
<style>
html, body, [class*="css"] {
    color: #172033 !important;
    font-family: Arial, sans-serif;
}

.stApp {
    background-color: #F4F6F9;
}

p, label, span, div {
    color: #172033;
}

h1, h2, h3 {
    color: #142B45 !important;
    font-weight: 800 !important;
}

.stTextInput input {
    color: #111827 !important;
    background-color: #FFFFFF !important;
    border: 1px solid #64748B !important;
    font-size: 17px !important;
}

.stButton button {
    background-color: #174E7A !important;
    color: #FFFFFF !important;
    border-radius: 8px;
    font-size: 17px !important;
    font-weight: 700 !important;
    min-height: 45px;
    border: none;
}

.stButton button p {
    color: #FFFFFF !important;
}

.card {
    background: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #D5DCE5;
    margin-bottom: 14px;
}

.card-title {
    color: #102A43;
    font-size: 21px;
    font-weight: 800;
}

.card-detail {
    color: #334155;
    font-size: 16px;
    line-height: 1.7;
}

.card-quantity {
    color: #075985;
    font-size: 25px;
    font-weight: 800;
}

@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    h1 {
        font-size: 27px !important;
    }
    h2 {
        font-size: 22px !important;
    }
    .card-title {
        font-size: 19px;
    }
    .card-detail {
        font-size: 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# -----------------------------
# โหลดข้อมูลจาก Google Sheets
# -----------------------------
@st.cache_data(ttl=60)
def load_data():
    df = pd.read_csv(SHEET_URL)

    # ใช้ข้อมูล 6 คอลัมน์แรกตามลำดับใน Google Sheets
    df = df.iloc[:, :6].copy()

    df.columns = [
        "code",
        "name",
        "quantity",
        "unit",
        "detail",
        "image_url"
    ]

    df = df.fillna("")

    # แปลงจำนวนเป็นตัวเลข ไม่มีทศนิยม
    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    ).fillna(0).apply(lambda x: int(x))

    return df


# -----------------------------
# เมนูหลัก
# -----------------------------
st.sidebar.title("📦 STORE EQUIPMENT")

page = st.sidebar.radio(
    "เมนู",
    ["หน้าปก", "ค้นหาอุปกรณ์"]
)

# -----------------------------
# หน้าปก
# -----------------------------
if page == "หน้าปก":

    st.markdown("""
    <div style="
        background: linear-gradient(135deg,#142B45,#24577D);
        padding: 55px 20px;
        border-radius: 18px;
        text-align: center;
        margin-top: 35px;
    ">
        <div style="
            font-size: 42px;
            font-weight: 900;
            color: white;
        ">
            📦 STORE EQUIPMENT
        </div>
        <div style="
            font-size: 19px;
            color: white;
            margin-top: 18px;
            font-weight: 600;
        ">
            ระบบค้นหาและตรวจสอบอุปกรณ์ภายใน Store
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.info("เลือกเมนู 'ค้นหาอุปกรณ์' เพื่อเริ่มค้นหารายการ")

# -----------------------------
# หน้าค้นหาอุปกรณ์
# -----------------------------
elif page == "ค้นหาอุปกรณ์":

    st.title("🔍 ค้นหาอุปกรณ์")
    st.write("ค้นหาด้วยรหัสอุปกรณ์ หรือชื่ออุปกรณ์")

    keyword = st.text_input(
        "ค้นหา",
        placeholder="กรอกรหัสหรือชื่ออุปกรณ์..."
    )

    search_clicked = st.button(
        "🔍 ค้นหา",
        use_container_width=True
    )

    if search_clicked:

        if not keyword.strip():
            st.warning("กรุณากรอกชื่อหรือรหัสอุปกรณ์ก่อนค้นหา")

        else:
            try:
                df = load_data()

                # ค้นหาจากรหัส ชื่อ และรายละเอียด
                mask = (
                    df["code"].astype(str).str.contains(
                        keyword, case=False, na=False
                    )
                    |
                    df["name"].astype(str).str.contains(
                        keyword, case=False, na=False
                    )
                    |
                    df["detail"].astype(str).str.contains(
                        keyword, case=False, na=False
                    )
                )

                results = df[mask]

                if len(results) == 0:
                    st.warning("ไม่พบอุปกรณ์ที่ค้นหา")

                else:
                    st.success(
                        f"พบอุปกรณ์ทั้งหมด {len(results)} รายการ"
                    )

                    for _, item in results.iterrows():

                        st.markdown('<div class="card">',
                                    unsafe_allow_html=True)

                        col1, col2 = st.columns([1, 2])

                        with col1:
                            image_url = str(item["image_url"]).strip()

                            if image_url.startswith(("http://", "https://")):
                                st.image(
                                    image_url,
                                    use_container_width=True
                                )
                            else:
                                st.write("📦 ไม่มีรูปภาพ")

                        with col2:
                            st.markdown(
                                f'<div class="card-title">{item["name"]}</div>',
                                unsafe_allow_html=True
                            )

                            st.markdown(
                                f'<div class="card-detail">'
                                f'รหัสอุปกรณ์: {item["code"]}<br>'
                                f'รายละเอียด: {item["detail"]}'
                                f'</div>',
                                unsafe_allow_html=True
                            )

                            st.markdown(
                                f'<div class="card-quantity">'
                                f'{item["quantity"]:,} '
                                f'{item["unit"]}'
                                f'</div>',
                                unsafe_allow_html=True
                            )

                        st.markdown('</div>', unsafe_allow_html=True)

            except Exception as e:
                st.error("ไม่สามารถโหลดข้อมูลได้ กรุณาตรวจสอบ Google Sheets")
                st.caption(str(e))
