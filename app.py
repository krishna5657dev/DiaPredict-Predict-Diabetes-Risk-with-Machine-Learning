import streamlit as st
import pickle

# ---------------------- HOME PAGE ----------------------
def home():
    st.markdown("<h1 style='text-align: center; color: #4CAF50;'>🏠 AI Job Salary Predictor</h1>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align: center; font-size: 18px; color: #555;'>
        <b>Welcome!</b>  
        This application predicts the <b>estimated salary</b> for professionals in AI, Data Science, and related fields.  
        Just fill in a few details on the prediction page to see your estimated salary instantly!
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    ### 💼 **Features Considered**
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - 🧠 Job Title  
        - 🎓 Experience Level  
        - 💼 Employment Type  
        - 🌍 Company Location  
        - 🏢 Company Size  
        """)

    with col2:
        st.markdown("""
        - 🏡 Employee Residence  
        - 🎯 Education Level  
        - 🧮 Years of Experience  
        - 💻 Remote Ratio  
        - 💰 Benefits Score  
        """)

    st.markdown("---")
    st.markdown("<p style='text-align: center; color: gray;'>Turning data into decisions — built with Python & Streamlit</p>", unsafe_allow_html=True)



# ---------------------- ABOUT PAGE ----------------------
def about():
    st.markdown("<h1 style='text-align: center; color: #1E90FF;'>ℹ️ About the Model</h1>", unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align: center; font-size: 18px; color: #555;'>
        This application leverages <b>Machine Learning</b> to estimate salaries for AI and Data-related roles across the world.  
        The model was trained using real-world job market data to help users understand salary trends and make informed career decisions.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    ### ⚙️ **Technical Overview**
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        - 🤖 **Model:** Trained using scikit-learn  
        - 🧮 **Scaler:** MinMaxScaler  
        - 🌍 **Dataset:** Global AI & Data Science job listings  
        """)

    with col2:
        st.markdown("""
        - 🎯 **Target Variable:** Estimated Salary (INR)  
        - 📊 **Features:** Experience, Role, Education, Industry, Location  
        - 🧠 **Goal:** Predict fair market salary for a given job profile  
        """)

    st.markdown("---")

    st.markdown("<p style='text-align: center; color: gray;'>Built with ❤️ using <b>Python</b>, <b>Streamlit</b>, and <b>Scikit-learn</b></p>", unsafe_allow_html=True)

# ---------------------- PREDICTION PAGE ----------------------
def prediction():
    st.markdown("""
    <h1 style='text-align:center;
               color:#3F51B5;
               font-weight:850;
               font-size:38px;
               letter-spacing:1px;'>
    💰 AI Job Salary Prediction
    </h1>
    """, unsafe_allow_html=True)

    # Job Title
    job_title = st.selectbox("Select Job Title",
                             options=['AI Architect', 'AI Consultant', 'AI Product Manager', 'AI Research Scientist',
                                      'AI Software Engineer', 'AI Specialist', 'Autonomous Systems Engineer',
                                      'Computer Vision Engineer', 'Data Analyst', 'Data Engineer', 'Data Scientist',
                                      'Deep Learning Engineer', 'Head of AI', 'ML Ops Engineer',
                                      'Machine Learning Engineer', 'Machine Learning Researcher', 'NLP Engineer',
                                      'Principal Data Scientist', 'Research Scientist', 'Robotics Engineer'])
    job_title = ['AI Architect', 'AI Consultant', 'AI Product Manager', 'AI Research Scientist',
                 'AI Software Engineer', 'AI Specialist', 'Autonomous Systems Engineer',
                 'Computer Vision Engineer', 'Data Analyst', 'Data Engineer', 'Data Scientist',
                 'Deep Learning Engineer', 'Head of AI', 'ML Ops Engineer',
                 'Machine Learning Engineer', 'Machine Learning Researcher', 'NLP Engineer',
                 'Principal Data Scientist', 'Research Scientist', 'Robotics Engineer'].index(job_title)

    # Experience Level
    experience_level = st.selectbox("Select Experience Level ( EN = Entry level , EX = Executive, MI = Mid level,SE = Senior level )", options=['EN', 'EX', 'MI', 'SE'])
    experience_level = ['EN', 'EX', 'MI', 'SE'].index(experience_level)

    # Employment Type
    employment_type = st.selectbox("Select Employment Type ( CT = Contract, FL = Freelance, FT = Full-time, PT = Part-time )", options=['CT', 'FL', 'FT', 'PT'])
    employment_type = ['CT', 'FL', 'FT', 'PT'].index(employment_type)

    # Company Location
    company_location = st.selectbox("Select Company Location",
                                    options=['Australia', 'Austria', 'Canada', 'China', 'Denmark', 'Finland', 'France',
                                             'Germany', 'India', 'Ireland', 'Israel', 'Japan', 'Netherlands', 'Norway',
                                             'Singapore', 'South Korea', 'Sweden', 'Switzerland', 'United Kingdom',
                                             'United States'])
    company_location = ['Australia', 'Austria', 'Canada', 'China', 'Denmark', 'Finland', 'France',
                        'Germany', 'India', 'Ireland', 'Israel', 'Japan', 'Netherlands', 'Norway',
                        'Singapore', 'South Korea', 'Sweden', 'Switzerland', 'United Kingdom',
                        'United States'].index(company_location)

    # Company Size
    company_size = st.selectbox("Select Company Size ( L = Large, M = Medium, S = Small )", options=['L', 'M', 'S'])
    company_size = ['L', 'M', 'S'].index(company_size)

    # Employee Residence
    employee_residence = st.selectbox("Select Employee Residence",
                                      options=['Australia', 'Austria', 'Canada', 'China', 'Denmark', 'Finland', 'France',
                                               'Germany', 'India', 'Ireland', 'Israel', 'Japan', 'Netherlands', 'Norway',
                                               'Singapore', 'South Korea', 'Sweden', 'Switzerland', 'United Kingdom',
                                               'United States'])
    employee_residence = ['Australia', 'Austria', 'Canada', 'China', 'Denmark', 'Finland', 'France',
                          'Germany', 'India', 'Ireland', 'Israel', 'Japan', 'Netherlands', 'Norway',
                          'Singapore', 'South Korea', 'Sweden', 'Switzerland', 'United Kingdom',
                          'United States'].index(employee_residence)

    # Education Required
    education_required = st.selectbox("Select Education Level", options=['Associate', 'Bachelor', 'Master', 'PhD'])
    education_required = ['Associate', 'Bachelor', 'Master', 'PhD'].index(education_required)

    # Industry
    industry = st.selectbox("Select Industry",
                            options=['Automotive', 'Consulting', 'Education', 'Energy', 'Finance', 'Gaming',
                                     'Government', 'Healthcare', 'Manufacturing', 'Media', 'Real Estate', 'Retail',
                                     'Technology', 'Telecommunications', 'Transportation'])
    industry = ['Automotive', 'Consulting', 'Education', 'Energy', 'Finance', 'Gaming',
                'Government', 'Healthcare', 'Manufacturing', 'Media', 'Real Estate', 'Retail',
                'Technology', 'Telecommunications', 'Transportation'].index(industry)

    # Remote Ratio
    remote_ratio = st.slider("Remote Ratio (%)", min_value=0, max_value=100, step=10)

    # Years of Experience
    years_experience = st.number_input("Enter Years of Experience", min_value=0.0, max_value=50.0, step=0.5)

    # Benefits Score
    benefits_score = st.slider("Benefits Score", min_value=0.0, max_value=10.0, step=0.1)

    # Combine features
    features = [
        job_title,
        experience_level,
        employment_type,
        company_location,
        company_size,
        employee_residence,
        remote_ratio,
        education_required,
        years_experience,
        industry,
        benefits_score
    ]

    model = pickle.load(open('model.sav', 'rb'))
    scaler = pickle.load(open('sc.sav', 'rb'))

    if st.button("🔍 Predict Salary"):
        scaled_features = scaler.transform([features])
        result = model.predict(scaled_features)
        salary = round(result.item(), 2)
        inr_salary = salary * 83.2  # conversion rate (you can update it)
        inr_salary = salary * 70

        st.markdown(
            f"""
            <div style='text-align:center; font-size:18px; background-color:#f9f9f9; 
                        padding:15px; border-radius:12px; box-shadow:0 0 10px rgba(0,0,0,0.1);'>
                💰 <b>Estimated Annual Salary:</b><br><br>
                <span style='font-size:22px; color:#1E88E5;'>${salary:,.2f} USD / year</span><br>
                <span style='font-size:20px; color:#43A047;'>₹{inr_salary:,.2f} INR / year</span><br>
            </div>
            """,
            unsafe_allow_html=True
        )


# ---------------------- SIDEBAR NAVIGATION ----------------------
page = st.sidebar.selectbox("Navigate", ["Home", "About", "Prediction"])

if page == "Home":
    home()
elif page == "About":
    about()
else:
    prediction()
