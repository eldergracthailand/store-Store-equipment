
import streamlit as st
import pandas as pd
import html

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="STORE EQUIPMENT",
    page_icon="📦",
    layout="wide"
)

SHEET_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSutaIbSQGZFtuj7el4sar2_iFPnD7jL1x2UAPxduc4YyD1Gw3UCY1SWUpQDbgEqoglU7a8Rk3iLj3s/pub?output=csv"


# =====================================
# CUSTOM CSS
# =====================================
st.markdown("""
<style>
.stApp {
    background: #F3F6FA;
    color: #172033;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    background: linear-gradient(135deg, #142B45, #28618A);
    padding: 38px 20px;
    border-radius: 18px;
    text-align: center;
    margin-bottom: 28px;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 34px;
    font-weight: 900;
    letter-spacing: 1px;
}

.hero-subtitle {
    color: #FFFFFF !important;
    font-size: 17px;
    margin-top: 12px;
    font-weight: 600;
}

.section-title {
    color: #142B45;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 12px;
}

.stTextInput input {
    background: #FFFFFF !important;
    color: #111827 !important;
    border: 1px solid #64748B !important;
    border-radius: 9px !important;
    font-size: 17px !important;
    min-height: 48px;
}

.stTextInput label {
    color: #172033 !important;
    font-weight: 700 !important;
}

.stButton button {
    background: #174E7A !important;
    color: #FFFFFF !important;
    font-size: 17px !important;
    font-weight: 800 !important;
    border-radius: 9px !important;
    min-height: 48px;
    border: none !important;
}

.stButton button p {
    color: #FFFFFF !important;
}

.result-card {
    background: #FFFFFF;
    border: 1px solid #D5DEE8;
    border-radius: 14px;
    padding: 18px;
    margin: 14px 0;
}

.product-name {
    color: #102A43;
    font-size: 22px;
    font-weight: 800;
    margin-bottom: 10px;
}

.product-detail {
    color: #334155;
    font-size: 16px;
    line-height: 1.8;
}

.product-quantity {
    color: #075985;
    font-size: 25px;
    font-weight: 900;
    margin-top: 12px;
}

@media(max-width: 768px) {
    .block-container {
        padding: 1rem 0.8rem 2rem 0.8rem;
    }

    .hero {
        padding: 30px 12px;
    }

    .hero-title {
        font-size: 27px;
    }

    .hero-subtitle {
        font-size: 15px;
    }

    .product-name {
        font-size: 19px;
    }

    .product-detail {
        font-size: 16px;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================
# LOAD GOOGLE SHEETS
# =====================================
@st.cache_data(ttl=60)
def load_data():
    df = pd.read_csv(SHEET_URL)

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

    df = df.fillna("")

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    ).fillna(0).apply(lambda x: int(x))

    return df


# =====================================
# HEADER / COVER
# =====================================
st.markdown("""
<div class="hero">
    <div class="hero-title">📦 STORE EQUIPMENT</div>
    <div class="hero-subtitle">
        ระบบค้นหาและตรวจสอบอุปกรณ์ภายใน Store
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================
# SEARCH AREA
# =====================================
st.markdown(
    '<div class="section-title">🔍 ค้นหาอุปกรณ์</div>',
    unsafe_allow_html=True
)

keyword = st.text_input(
    "ค้นหาจากชื่อหรือรหัสอุปกรณ์",
    placeholder="กรอกรหัสหรือชื่ออุปกรณ์ที่ต้องการค้นหา...",
    key="search_input"
)

search_clicked = st.button(
    "🔍 ค้นหา",
    use_container_width=True
)

# เก็บสถานะคำค้นหา เพื่อไม่ให้รายการแสดงก่อนกดค้นหา
if "searched" not in st.session_state:
    st.session_state.searched = False

if search_clicked:
    st.session_state.searched = True
    st.session_state.last_keyword = keyword.strip()


# =====================================
# SEARCH RESULTS
# =====================================
if st.session_state.searched:

    search_text = st.session_state.get("last_keyword", "")

    if not search_text:
        st.warning("กรุณากรอกชื่อหรือรหัสอุปกรณ์ก่อนค้นหา")

    else:
        try:
            df = load_data()

            search_text = search_text.lower()

            mask = (
                df["code"].astype(str).str.lower().str.contains(
                    search_text, na=False
                )
                |
                df["name"].astype(str).str.lower().str.contains(
                    search_text, na=False
                )
                |
                df["detail"].astype(str).str.lower().str.contains(
                    search_text, na=False
                )
            )

            results = df[mask]

            st.markdown("---")

            if results.empty:
                st.warning("ไม่พบอุปกรณ์ที่ค้นหา")

            else:
                st.success(
                    f"พบอุปกรณ์ทั้งหมด {len(results)} รายการ"
                )

                for _, item in results.iterrows():

                    st.markdown(
                        '<div class="result-card">',
                        unsafe_allow_html=True
                    )

                    col1, col2 = st.columns([1, 2])

                    with col1:
                        image_url = str(item["image_url"]).strip()

                        if image_url.startswith(("http://", "https://")):
                            st.image(
                                image_url,
                                use_container_width=True
                            )
                        else:
                            st.markdown(
                                "📦 ไม่มีรูปภาพ",
                                unsafe_allow_html=True
                            )

                    with col2:
                        name = html.escape(str(item["name"]))
                        code = html.escape(str(item["code"]))
                        detail = html.escape(str(item["detail"]))
                        unit = html.escape(str(item["unit"]))
                        quantity = int(item["quantity"])

                        st.markdown(
                            f'<div class="product-name">{name}</div>',
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f'<div class="product-detail">'
                            f'รหัสอุปกรณ์: {code}<br>'
                            f'รายละเอียด: {detail}'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f'<div class="product-quantity">'
                            f'{quantity:,} {unit}'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                    st.markdown("</div>", unsafe_allow_html=True)

        except Exception as e:
            st.error("ไม่สามารถโหลดข้อมูลจาก Google Sheets ได้")
            st.caption(str(e))
