import streamlit as st
import pandas as pd

st.set_page_config(page_title="أبو خديجة - إدارة المال", layout="wide")

st.title("💰 تطبيق أبو خديجة لإدارة المال")

# --- الجزء الأول: المرتب والحسابات الأساسية ---
st.header("💵 الدخل والتحليل")
salary = st.number_input("أدخل المرتب الإجمالي:", min_value=0.0, step=100.0)

if salary > 0:
    day_rate = salary / 30
    hour_rate = day_rate / 8
    
    col1, col2, col3 = st.columns(3)
    col1.metric("قيمة اليوم (30 يوم)", f"{day_rate:.2f}")
    col2.metric("قيمة الساعة (8 ساعات)", f"{hour_rate:.2f}")

# --- الجزء الثاني: النفقات المخططة ---
st.header("📝 النفقات المخططة")
if 'expenses' not in st.session_state:
    st.session_state.expenses = []

with st.form("expense_form"):
    exp_name = st.text_input("اسم البند (مثلاً: إيجار)")
    exp_amount = st.number_input("المبلغ:", min_value=0.0)
    if st.form_submit_button("إضافة نفقة"):
        st.session_state.expenses.append({"البند": exp_name, "المبلغ": exp_amount})

if st.session_state.expenses:
    df_exp = pd.DataFrame(st.session_state.expenses)
    st.table(df_exp)
    total_exp = df_exp["المبلغ"].sum()
    remaining = salary - total_exp
    st.error(f"إجمالي المصاريف: {total_exp:.2f}")
    st.success(f"الرصيد المتبقي: {remaining:.2f}")

# --- الجزء الثالث: حصر الديون ---
st.header("📉 إدارة الديون")
if 'debts' not in st.session_state:
    st.session_state.debts = {}

with st.form("debt_form"):
    d_name = st.text_input("اسم الدائن (صاحب الدين)")
    d_total = st.number_input("إجمالي الدين الأصلي:", min_value=0.0)
    if st.form_submit_button("إضافة دين جديد"):
        st.session_state.debts[d_name] = {"total": d_total, "paid": 0.0}

st.subheader("سداد جزء من دين")
if st.session_state.debts:
    d_select = st.selectbox("اختر الاسم للسداد له:", list(st.session_state.debts.keys()))
    pay_amount = st.number_input("المبلغ المدفوع الآن:", min_value=0.0)
    if st.button("تحديث السداد"):
        st.session_state.debts[d_select]["paid"] += pay_amount
        st.success(f"تم خصم {pay_amount} من دين {d_select}")

    # عرض جدول الديون
    debt_list = []
    for name, data in st.session_state.debts.items():
        debt_list.append({
            "الاسم": name,
            "الدين الكلي": data["total"],
            "تم سداده": data["paid"],
            "المتبقي": data["total"] - data["paid"]
        })
    st.dataframe(pd.DataFrame(debt_list))
