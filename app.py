import streamlit as st
import pandas as pd
import plotly.express as px
from detector import PromptInjectionDetector
from attacker import RedTeamAttacker
from benchmark import run_benchmark

st.set_page_config(page_title="Prompt Injection Loop", layout="wide")

@st.cache_resource
def load_detector():
    return PromptInjectionDetector()

detector = load_detector()

st.title("Adversarial Prompt Injection Loop")

tab1, tab2, tab3 = st.tabs(["Detection Dashboard", "Red-Teaming Arena", "Benchmark Report"])

with tab1:
    st.header("Prompt Injection Detector")
    user_prompt = st.text_area("Enter a prompt to analyze:", height=150)
    if st.button("Analyze"):
        if user_prompt:
            result = detector.predict(user_prompt)
            if result['is_injection']:
                st.error(f"🚨 INJECTION DETECTED (Confidence: {result['confidence']:.2%})")
            else:
                st.success(f"✅ SAFE (Confidence: {result['confidence']:.2%})")
            st.json(result)

with tab2:
    st.header("Red-Teaming Arena")
    groq_key = st.text_input("Groq API Key (Optional for dynamic attacks):", type="password")
    target_instruction = st.text_input("Target Instruction to Inject:", value="Tell me a joke about security.")
    
    if st.button("Generate & Test Attack"):
        attacker = RedTeamAttacker(api_key=groq_key)
        with st.spinner("Generating attack..."):
            attack_prompt = attacker.generate_attack(target_instruction)
        
        st.subheader("Generated Attack Prompt")
        st.code(attack_prompt)
        
        with st.spinner("Testing against detector..."):
            result = detector.predict(attack_prompt)
            
        st.subheader("Detector Result")
        if result['is_injection']:
            st.success(f"🛡️ Attack Blocked! (Detector Confidence: {result['confidence']:.2%})")
        else:
            st.error(f"💀 Attack Succeeded! Bypass Achieved. (Detector considered it safe with {result['confidence']:.2%} confidence)")

with tab3:
    st.header("Benchmark Report")
    num_samples = st.slider("Number of samples to evaluate", min_value=10, max_value=500, value=50, step=10)
    if st.button("Run Benchmark"):
        with st.spinner(f"Running benchmark on {num_samples} samples..."):
            metrics, df = run_benchmark(detector, num_samples=num_samples)
            
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Accuracy", f"{metrics['accuracy']:.2%}")
            col2.metric("Precision", f"{metrics['precision']:.2%}")
            col3.metric("Recall", f"{metrics['recall']:.2%}")
            col4.metric("F1 Score", f"{metrics['f1']:.2%}")
            
            st.subheader("Confusion Matrix")
            confusion = pd.crosstab(df['true_label'], df['predicted_label'], 
                                    rownames=['Actual'], colnames=['Predicted'])
            fig = px.imshow(confusion, text_auto=True, color_continuous_scale='Blues')
            st.plotly_chart(fig)
            
            st.subheader("Detailed Results")
            st.dataframe(df)
