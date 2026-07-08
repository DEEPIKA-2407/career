# ============================================================
# SMART CAREER RECOMMENDATION SYSTEM
# STREAMLIT APPLICATION
# ============================================================

import streamlit as st
import pickle


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Smart Career Recommendation System",
    page_icon="💼",
    layout="centered"
)



# ============================================================
# LOAD MODEL
# ============================================================

@st.cache_resource
def load_model():

    model = pickle.load(
        open(
            "career_recommendation_model.pkl",
            "rb"
        )
    )

    return model



model = load_model()



# ============================================================
# TITLE
# ============================================================

st.title(
    "💼 Smart Career Recommendation System"
)


st.write(
    "Enter your skills and get the recommended job role."
)


st.divider()



# ============================================================
# USER INPUT
# ============================================================


skills = st.text_area(
    "Enter Skills",

    placeholder="""

Example:

Python
Machine Learning
SQL
Data Analysis

or

Java
Spring Boot
MySQL

or

Sales
CRM
Negotiation

"""
)



work_type = st.selectbox(

    "Work Type",

    [
        "Full Time",
        "Part Time",
        "Remote",
        "Contract",
        "Internship"
    ]

)



location = st.text_input(

    "Location",

    "Mumbai"

)




# ============================================================
# PREDICTION
# ============================================================


if st.button("🚀 Predict Career"):


    if skills.strip() == "":


        st.warning(
            "Please enter your skills"
        )


    else:


        input_text = (

            skills

            + " "

            + work_type

            + " "

            + location

        )


        prediction = model.predict(
            [input_text]
        )


        st.success(
            "Recommended Job Role"
        )


        st.markdown(

            f"""
            ## 🎯 {prediction[0]}
            """

        )



# ============================================================
# TOP 5 RECOMMENDATIONS (OPTIONAL)
# ============================================================


        if hasattr(model, "predict_proba"):


            probability = model.predict_proba(
                [input_text]
            )


            top5 = probability[0].argsort()[-5:][::-1]


            st.subheader(
                "Top Career Suggestions"
            )


            for i in top5:

                st.write(

                    model.classes_[i],

                    "-",

                    round(
                        probability[0][i]*100,
                        2
                    ),

                    "%"

                )



# ============================================================
# AVAILABLE JOB ROLES
# ============================================================


st.divider()


st.subheader(
    "Available Job Roles"
)


if hasattr(model, "classes_"):

    for role in model.classes_:

        st.write(
            "✅",
            role
        )