أنا

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# إعدادات الصفحة
st.set_page_config(page_title="SIGMA AI Runtime OS", layout="wide")

st.title("🧠 SIGMA AI Cognitive Operating System")
st.markdown("---")

# القائمة الجانبية للتحكم (Control Panel)
st.sidebar.header("⚙️ إعدادات النظام (Parameters)")
p_input = st.sidebar.slider("المدخلات البشرية (Human Perception - P)", 0.0, 1.0, 0.7)
steps = st.sidebar.slider("عدد الدورات الحسابية (Cycles)", 50, 500, 200)

st.sidebar.subheader("المعاملات المتقدمة")
alpha = st.sidebar.slider("Alpha (Decay)", 0.1, 1.0, 0.4)
beta = st.sidebar.slider("Beta (Chaos)", 1.0, 4.0, 2.8)

# نظام التشغيل
class SigmaEngine:
    def __init__(self, p, alpha, beta):
        self.x1, self.x2, self.x3 = 0.5, 0.3, 0.2
        self.p = p
        self.alpha = alpha
        self.beta = beta
        self.lambda_h, self.mu_ai, self.gamma = 0.6, 0.4, 0.3
        self.history = []

    def run(self):
        for _ in range(steps):
            e_p = np.tanh(self.p)
            x2_new = np.tanh(self.x1 - self.x3 + self.lambda_h * e_p)
            x1_new = -self.alpha * self.x1 + self.mu_ai * x2_new
            x3_new = self.beta * x2_new * (1 - x2_new) - self.gamma * self.x3
           
            self.x1, self.x2, self.x3 = x1_new, x2_new, x3_new
           
            decision = "EXECUTE ✅" if x2_new > 0.5 else "REVIEW ⚠️" if x2_new > 0.2 else "BLOCK 🚫"
            self.history.append({"x1": self.x1, "x2": self.x2, "x3": self.x3, "Decision": decision})
        return pd.DataFrame(self.history)

# التشغيل والمعالجة
engine = SigmaEngine(p_input, alpha, beta)
df = engine.run()

# عرض النتائج في الواجهة
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 مراقبة النواة (Kernel Dynamics)")
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(df['x1'], label='Cognitive (x1)', color='#3498db')
    ax.plot(df['x2'], label='Decision (x2)', color='#e74c3c', linewidth=2)
    ax.plot(df['x3'], label='Stability (x3)', color='#2ecc71')
    ax.legend()
    st.pyplot(fig)

with col2:
    st.subheader("🤖 حالة الحوكمة الحالية")
    latest_decision = df['Decision'].iloc[-1]
    st.metric(label="Decision Engine", value=latest_decision)
    st.write("القيم اللحظية:")
    st.json({
        "Cognitive Flow": round(df['x1'].iloc[-1], 3),
        "AI Energy": round(df['x2'].iloc[-1], 3),
        "Entropy": round(df['x3'].iloc[-1], 3)
    })

st.markdown("---")
st.subheader("📋 سجل العمليات (Process Logs)")
st.dataframe(df.tail(10), use_container_width=True)

