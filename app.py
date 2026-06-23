import streamlit as st
import numpy as np
import plotly.graph_objects as go

# ตั้งค่าหน้าจอ
st.set_page_config(page_title="Break-Even Analysis", layout="wide")
st.title("โปรแกรมคำนวณจุดคุ้มทุน (Break-Even Point) เปรียบเทียบ 2 ทางเลือก")

# ส่วนรับค่าตัวแปร
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("ข้อมูลรายได้")
    P = st.number_input("ราคาขายต่อชิ้น (Price)", min_value=1.0, value=50.0, step=1.0)

with col2:
    st.subheader("ทางเลือกที่ 1: เครื่องบรรจุ 1 เครื่อง")
    FC1 = st.number_input("ราคาเครื่องจักร 1 เครื่อง (FC1)", min_value=0.0, value=150000.0, step=1000.0)
    VC1 = st.number_input("ต้นทุนผันแปรต่อชิ้น (VC1)", min_value=0.0, value=25.0, step=1.0)

with col3:
    st.subheader("ทางเลือกที่ 2: เครื่องบรรจุ 3 เครื่อง")
    FC2 = st.number_input("ราคาเครื่องจักร 3 เครื่อง (FC2)", min_value=0.0, value=400000.0, step=1000.0)
    VC2 = st.number_input("ต้นทุนผันแปรต่อชิ้น (VC2)", min_value=0.0, value=15.0, step=1.0)

# ส่วนคำนวณสมการ
def calc_bep(fc, p, vc):
    return fc / (p - vc) if (p - vc) > 0 else float('inf')

BEP1 = calc_bep(FC1, P, VC1)
BEP2 = calc_bep(FC2, P, VC2)
Indifference_Point = (FC2 - FC1) / (VC1 - VC2) if (VC1 - VC2) > 0 else float('inf')

# แสดงผลลัพธ์แบบตัวเลข
st.markdown("---")
scol1, scol2, scol3 = st.columns(3)

def format_metric(val):
    return f"{val:,.0f} ชิ้น" if val != float('inf') and val > 0 else "N/A"

scol1.metric("จุดคุ้มทุน ทางเลือกที่ 1 (BEP1)", format_metric(BEP1))
scol2.metric("จุดคุ้มทุน ทางเลือกที่ 2 (BEP2)", format_metric(BEP2))
scol3.metric("จุดตัดความคุ้มค่า (Indifference Point)", format_metric(Indifference_Point))

# สร้างกราฟเปรียบเทียบ
valid_points = [val for val in [BEP1, BEP2, Indifference_Point] if val != float('inf') and val > 0]
max_x = max(valid_points) * 1.5 if valid_points else 10000

x = np.linspace(0, max_x, 500)
revenue = P * x
total_cost1 = FC1 + (VC1 * x)
total_cost2 = FC2 + (VC2 * x)

fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=revenue, mode='lines', name='รายได้รวม', line=dict(color='green', width=3)))
fig.add_trace(go.Scatter(x=x, y=total_cost1, mode='lines', name='ต้นทุนรวม ทางเลือก 1', line=dict(color='orange', width=2)))
fig.add_trace(go.Scatter(x=x, y=total_cost2, mode='lines', name='ต้นทุนรวม ทางเลือก 2', line=dict(color='blue', width=2)))

fig.update_layout(
    title='กราฟจุดคุ้มทุน (Break-Even Chart)',
    xaxis_title='ปริมาณการผลิต (ชิ้น)',
    yaxis_title='จำนวนเงิน (บาท)',
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)