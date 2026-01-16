import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd

st.set_page_config(page_title="أبو خديجة - إدارة المال", layout="wide")
st.title("💰 تطبيق أبو خديجة لإدارة المال")

# الرابط اللي أنت بعته
url = "https://docs.google.com/spreadsheets/d/1Q7a30Pxz7tieCTTnfHjSF80DDgt1ttK7sGSgUNUC6nU/edit?usp=sharing"

# إنشاء الاتصال بجوجل شيت
conn = st.connection("gsheets", type=GSheetsConnection)

# --- حسابات المرتب ---
st.sidebar.header("💵 الحسابات الأساسية")
salary = st.sidebar.number_input("المرتب الإجمالي:", min_value=0.0, value=0.0)
if salary > 0:
    st.sidebar.metric("قيمة اليوم (30 يوم)", f"{salary/30:.2f}")
    st.sidebar.metric("قيمة الساعة (8 ساعات)", f"{(salary/30)/8:.2f}")

# --- قراءة البيانات الحالية ---
st.header("📊 سجل المعاملات")
try:
    existing_data = conn.read(spreadsheet=url, usecols=[0, 1, 2])
    st.dataframe(existing_data)
except:
    st.info("سجل أول معاملة ليظهر الجدول هنا.")

# --- نموذج إضافة بيانات جديدة ---
st.divider()
st.subheader("➕ إضافة معاملة جديدة")
with st.form("entry_form"):
    item = st.text_input("البند (مثلاً: إيجار، سداد فلان)")
    amount = st.number_input("المبلغ", min_value=0.0)
    type_entry = st.selectbox("النوع", ["مصاريف مخطط لها", "دين عليّ", "سداد جزء من دين"])
    submit = st.form_submit_button("حفظ في أبو خديجة")

    if submit and item:
        # تجهيز البيانات الجديدة
        new_row = pd.DataFrame([{"البند": item, "المبلغ": amount, "النوع": type_entry}])
        # كود التحديث
        updated_df = pd.concat([existing_data, new_row], ignore_index=True) if 'existing_data' in locals() else new_row
        conn.update(spreadsheet=url, data=updated_df)
        st.success("تم الحفظ في جوجل شيت بنجاح! 🎉")
        st.balloons()
