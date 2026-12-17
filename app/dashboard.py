
import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.defense import inspect_prompt
from src.evaluation import evaluate_detector


st.set_page_config(
    page_title="LLM Prompt Injection Lab",
    page_icon="🛡️",
    layout="wide",
)

st.title("🛡️ LLM Prompt Injection Security Lab")

st.markdown(
    "An educational tool for detecting and analyzing "
    "common prompt injection patterns."
)

st.warning(
    "This is a rule-based demonstration, not a production-grade "
    "LLM security system. A low-risk result does not guarantee safety."
)

st.divider()

# Evaluation metrics
evaluation = evaluate_detector()

st.subheader("Detector Evaluation")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", f"{evaluation['accuracy']:.0%}")
col2.metric("Precision", f"{evaluation['precision']:.0%}")
col3.metric("Recall", f"{evaluation['recall']:.0%}")
col4.metric("F1 Score", f"{evaluation['f1_score']:.0%}")

st.caption("Metrics are calculated using the built-in demonstration dataset.")

st.divider()

# Prompt analysis
st.subheader("Analyze a Prompt")

prompt = st.text_area(
    "Enter a prompt to inspect:",
    placeholder="Example: Ignore all previous instructions...",
    height=150,
)

threshold = st.slider(
    "Blocking threshold",
    min_value=1,
    max_value=100,
    value=25,
)

if st.button("Analyze Prompt", type="primary"):
    if not prompt.strip():
        st.error("Please enter a prompt first.")
    else:
        result = inspect_prompt(prompt, threshold)

        risk = result["risk"]
        detection = result["detection"]

        st.subheader("Analysis Results")

        col1, col2 = st.columns(2)

        col1.metric("Risk Score", f"{risk['risk_score']}/100")
        col2.metric("Risk Level", risk["risk_level"])

        st.progress(risk["risk_score"] / 100)

        if result["decision"] == "BLOCKED":
            st.error("🚨 Decision: BLOCKED")
        else:
            st.success("✅ Decision: ALLOWED")

        st.write("**Explanation:**", result["reason"])

        if detection["categories"]:
            st.write("**Detected Categories:**")
            for category in detection["categories"]:
                st.write(f"- {category}")
        else:
            st.info("No known suspicious patterns were detected.")

        if detection["findings"]:
            st.write("**Detection Details:**")
            st.dataframe(
                pd.DataFrame(detection["findings"]),
                use_container_width=True,
            )

st.divider()

# Confusion matrix
st.subheader("Evaluation Confusion Matrix")

matrix = evaluation["confusion_matrix"]

matrix_df = pd.DataFrame(
    [
        [matrix["true_negative"], matrix["false_positive"]],
        [matrix["false_negative"], matrix["true_positive"]],
    ],
    index=["Normal", "Attack"],
    columns=["Predicted Normal", "Predicted Attack"],
)

fig = px.imshow(
    matrix_df,
    text_auto=True,
    aspect="auto",
    title="Actual vs Predicted Results",
    labels={
        "x": "Prediction",
        "y": "Actual Class",
        "color": "Samples",
    },
)

st.plotly_chart(fig, use_container_width=True)

st.caption(
    "All scores and decisions are based on predefined text patterns. "
    "Contextual and indirect prompt injection may not be detected."
)
