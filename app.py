import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from src.predict import predict_toxicity

# =====================================
# PAGE CONFIGURATION
# =====================================
st.set_page_config(
    page_title="Toxic Comment Detector",
    page_icon="⚠",
    layout="centered"
)

# =====================================
# SIDEBAR
# =====================================
st.sidebar.header("🧠 About Project")

st.sidebar.write("🚀 Toxic Comment Detection using Deep Learning (LSTM)")
st.sidebar.write("📌 NLP + TensorFlow + Streamlit")

st.sidebar.markdown("---")

st.sidebar.write("📊 Model Info")
st.sidebar.write("• Architecture: LSTM")
st.sidebar.write("• Type: Binary Classification")

st.sidebar.success("Status: Model Ready ✅")

# =====================================
# TITLE
# =====================================
st.title("⚠ Toxic Comment Detection App")
st.write("Enter a comment to check whether it is toxic or not.")

# =====================================
# METRICS
# =====================================
st.subheader("📊 Model Performance Metrics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Accuracy", "94%")
col2.metric("Precision", "92%")
col3.metric("Recall", "90%")
col4.metric("F1 Score", "91%")

st.markdown("---")

# =====================================
# SAMPLE COMMENTS
# =====================================
st.subheader("🧪 Sample Comments")

st.code("I hate you")
st.code("Have a nice day")
st.code("You are useless")

# =====================================
# SINGLE PREDICTION
# =====================================
st.subheader("✍ Single Comment Prediction")

user_input = st.text_area("Enter Comment")

if st.button("Predict"):

    if user_input.strip() == "":
        st.warning("Please enter some text.")

    else:
        with st.spinner("Analyzing comment..."):
            prediction = predict_toxicity(user_input)

        # =====================================
        # LOGIC
        # =====================================
        confidence = prediction * 100

        if prediction >= 0.5:
            label = "⚠ Toxic Comment Detected"
            st.error(label)
        else:
            label = "✅ Non-Toxic Comment"
            st.success(label)

        # =====================================
        # DISPLAY RESULTS
        # =====================================
        #st.metric("Confidence Score", f"{confidence:.2f}%")

        #st.progress(int(confidence))

        st.write(f"Prediction Probability: {prediction:.4f}")

# =====================================
# CSV UPLOAD
# =====================================
st.subheader("📂 Bulk Prediction using CSV")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.write("📄 Uploaded Data")
    st.dataframe(df.head())

    if "comment" not in df.columns:
        st.error("CSV must contain a column named 'comment'")

    else:

        predictions = []
        confidence_scores = []

        progress = st.progress(0)
        status = st.empty()

        comments = df["comment"].fillna("").astype(str)

        for i, text in enumerate(comments):

            status.text(f"Processing {i+1}/{len(comments)}")

            score = predict_toxicity(text)

            confidence_scores.append(round(score * 100, 2))

            if score >= 0.5:
                predictions.append("Toxic")
            else:
                predictions.append("Non-Toxic")

            progress.progress((i + 1) / len(comments))

        df["Prediction"] = predictions
        df["Confidence (%)"] = confidence_scores

        st.success("Prediction Completed ✅")
        st.dataframe(df)

        # =====================================
        # DOWNLOAD BUTTON
        # =====================================
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "📥 Download Results",
            data=csv,
            file_name="toxicity_results.csv",
            mime="text/csv"
        )

        # =====================================
        # PIE CHART
        # =====================================
        st.subheader("📈 Prediction Distribution")

        counts = df["Prediction"].value_counts()

        fig, ax = plt.subplots()
        ax.pie(counts, labels=counts.index, autopct="%1.1f%%")

        st.pyplot(fig)

# =====================================
# FOOTER
# =====================================
st.markdown("---")

st.caption("🚀 Developed using Deep Learning, NLP, TensorFlow and Streamlit")