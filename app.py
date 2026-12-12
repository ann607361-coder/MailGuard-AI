"""MailGuard AI - Streamlit interface."""

import streamlit as st
from model.predict import predict_email, get_model_info

st.set_page_config(page_title="MailGuard AI", page_icon="📧")

st.title("MailGuard AI")
st.write("Check whether an email looks like **spam** or **ham** (a legitimate email).")


with st.form("email_form"):
    subject = st.text_input("Email subject")
    body = st.text_area("Email body", height=220)

    submitted = st.form_submit_button("Classify email")


if submitted:
    try:
        result = predict_email(subject, body)

        if result.label == "spam":
            st.error("Prediction: **Spam**")
        else:
            st.success("Prediction: **Ham** (legitimate)")

        if result.confidence is not None:
            st.metric("Model confidence", f"{result.confidence:.1%}")

        st.caption(
            "Confidence is the model's own estimate, not a guarantee. "
            "Always use your own judgement with important emails."
        )

    except (TypeError, ValueError) as error:
        st.warning(str(error))

    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))


with st.sidebar:
    st.header("About the model")

    st.write(
        "Uses only the subject and body text. The training dataset has no "
        "sender information, so sender details are not used."
    )

    try:
        info = get_model_info()

        if info.get("model_name"):
            st.write(f"**Model:** {info['model_name']}")

        if info.get("dataset"):
            st.write(f"**Trained on:** {info['dataset']}")

    except (FileNotFoundError, RuntimeError) as error:
        st.error(str(error))