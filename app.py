import streamlit as st

st.set_page_config(
    page_title="Milo-style Caption Generator",
    page_icon="🥤",
    layout="centered"
)

st.title("🥤 Milo-style Caption Generator")
st.write("ระบบช่วยเขียนแคปชันโปรโมตร้าน Milo-style")

menu_name = st.text_input("ชื่อเมนู", placeholder="เช่น โอวัลตินภูเขาไฟ")

tone = st.selectbox(
    "สไตล์แคปชัน",
    ["น่ารัก", "วัยรุ่น", "ขายดีแบบปัง ๆ", "ตลก"]
)

if st.button("สร้างแคปชัน"):
    if menu_name == "":
        st.warning("กรุณากรอกชื่อเมนูก่อน")
    else:
        st.subheader("แคปชันที่ได้")
        st.write(f"วันนี้ต้องลอง! {menu_name} หวานมัน เข้มข้น ดื่มแล้วสดชื่นสุด ๆ 🥤✨")
        st.write(f"เมนูเด็ดจาก Milo-style มาแล้ววว~ {menu_name} ใครสายช็อกโกแลตห้ามพลาด 😋")
        st.write(f"เติมความสดชื่นให้วันของคุณด้วย {menu_name} ที่ร้าน Milo-style 💚")