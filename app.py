# # # # # # # # # # # import streamlit as st
# # # # # # # # # # # import pandas as pd
# # # # # # # # # # # import joblib
# # # # # # # # # # # from collections import Counter

# # # # # # # # # # # # Load models
# # # # # # # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # # # # # # rf_model = joblib.load('rf_model.pkl')
# # # # # # # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # # # # # # Page configuration
# # # # # # # # # # # st.set_page_config(
# # # # # # # # # # #     page_title="Crop Advisor🌾",
# # # # # # # # # # #     page_icon="🌾",
# # # # # # # # # # #     layout="wide"
# # # # # # # # # # # )

# # # # # # # # # # # # Custom CSS for style
# # # # # # # # # # # st.markdown("""
# # # # # # # # # # #     <style>
# # # # # # # # # # #         .title {
# # # # # # # # # # #             font-size: 48px;
# # # # # # # # # # #             font-weight: bold;
# # # # # # # # # # #             color: #228B22;
# # # # # # # # # # #             text-align: center;
# # # # # # # # # # #         }
# # # # # # # # # # #         .subtitle {
# # # # # # # # # # #             font-size: 20px;
# # # # # # # # # # #             text-align: center;
# # # # # # # # # # #             color: #555;
# # # # # # # # # # #         }
# # # # # # # # # # #         .section {
# # # # # # # # # # #             background-color: #f9f9f9;
# # # # # # # # # # #             padding: 25px;
# # # # # # # # # # #             border-radius: 12px;
# # # # # # # # # # #             box-shadow: 0 2px 8px rgba(0,0,0,0.1);
# # # # # # # # # # #             margin-bottom: 30px;
# # # # # # # # # # #         }
# # # # # # # # # # #         .result-box {
# # # # # # # # # # #             background-color: #e6ffee;
# # # # # # # # # # #             border: 2px solid #00cc66;
# # # # # # # # # # #             padding: 20px;
# # # # # # # # # # #             border-radius: 10px;
# # # # # # # # # # #             font-size: 22px;
# # # # # # # # # # #             font-weight: bold;
# # # # # # # # # # #             color: #006600;
# # # # # # # # # # #         }
# # # # # # # # # # #         .error-box {
# # # # # # # # # # #             background-color: #ffe6e6;
# # # # # # # # # # #             border: 2px solid #ff4d4d;
# # # # # # # # # # #             padding: 20px;
# # # # # # # # # # #             border-radius: 10px;
# # # # # # # # # # #             font-size: 20px;
# # # # # # # # # # #             font-weight: bold;
# # # # # # # # # # #             color: #990000;
# # # # # # # # # # #         }
# # # # # # # # # # #     </style>
# # # # # # # # # # # """, unsafe_allow_html=True)

# # # # # # # # # # # # Title and description
# # # # # # # # # # # st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # # # # # # # st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # # # # # # # # Input section
# # # # # # # # # # # with st.container():
# # # # # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # # #     st.subheader("🔢 Enter Parameters")

# # # # # # # # # # #     col1, col2, col3 = st.columns(3)
# # # # # # # # # # #     with col1:
# # # # # # # # # # #         nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # # # # # # #         potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # # # # # # #         rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # # # # # # #     with col2:
# # # # # # # # # # #         phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # # # # # # #         ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # # # # # # #     with col3:
# # # # # # # # # # #         temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # # # # # # #         humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')
# # # # # # # # # # #         # rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')

# # # # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # # # # Prediction and results
# # # # # # # # # # # if st.button('🌱 Get Crop Recommendation'):
# # # # # # # # # # #     try:
# # # # # # # # # # #         # Convert inputs
# # # # # # # # # # #         nitrogen = float(nitrogen)
# # # # # # # # # # #         phosphorus = float(phosphorus)
# # # # # # # # # # #         potassium = float(potassium)
# # # # # # # # # # #         temperature = float(temperature)
# # # # # # # # # # #         humidity = float(humidity)
# # # # # # # # # # #         ph = float(ph)
# # # # # # # # # # #         rainfall = float(rainfall)

# # # # # # # # # # #         # Validate
# # # # # # # # # # #         valid_input = True
# # # # # # # # # # #         error_messages = []

# # # # # # # # # # #         if not (0 <= nitrogen <= 100):
# # # # # # # # # # #             error_messages.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # # # # # # #         if not (0 <= phosphorus <= 100):
# # # # # # # # # # #             error_messages.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # # # # # # #         if not (0 <= potassium <= 100):
# # # # # # # # # # #             error_messages.append("🥔 Potassium must be between 0 and 100.")
# # # # # # # # # # #         if not (0.0 <= temperature <= 50.0):
# # # # # # # # # # #             error_messages.append("🌡️ Temperature must be between 0.0 and 50.0°C.")
# # # # # # # # # # #         if not (0.0 <= humidity <= 100.0):
# # # # # # # # # # #             error_messages.append("💧 Humidity must be between 0.0 and 100.0%.")
# # # # # # # # # # #         if not (0.0 <= ph <= 14.0):
# # # # # # # # # # #             error_messages.append("🧪 pH must be between 0.0 and 14.0.")
# # # # # # # # # # #         if not (0.0 <= rainfall <= 500.0):
# # # # # # # # # # #             error_messages.append("🌧️ Rainfall must be between 0.0 and 500.0 mm.")

# # # # # # # # # # #         # Show errors if invalid
# # # # # # # # # # #         if error_messages:
# # # # # # # # # # #             st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # # # # # # #             for msg in error_messages:
# # # # # # # # # # #                 st.markdown(f"- {msg}")
# # # # # # # # # # #             st.markdown('</div>', unsafe_allow_html=True)
# # # # # # # # # # #             valid_input = False

# # # # # # # # # # #         if valid_input:
# # # # # # # # # # #             user_input = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # # # # # # #             pred_dt = dt_model.predict(user_input)[0]
# # # # # # # # # # #             pred_rf = rf_model.predict(user_input)[0]
# # # # # # # # # # #             pred_svm = svm_model.predict(user_input)[0]

# # # # # # # # # # #             predictions = [pred_dt, pred_rf, pred_svm]
# # # # # # # # # # #             vote_counts = Counter(predictions)
# # # # # # # # # # #             sorted_votes = vote_counts.most_common()
# # # # # # # # # # #             final_prediction = sorted_votes[0][0]

# # # # # # # # # # #             # Output section
# # # # # # # # # # #             st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # # #             st.subheader("📊 Model Predictions")
# # # # # # # # # # #             st.write(f"**Decision Tree Prediction:** {pred_dt}")
# # # # # # # # # # #             st.write(f"**Random Forest Prediction:** {pred_rf}")
# # # # # # # # # # #             st.write(f"**SVM Prediction:** {pred_svm}")
# # # # # # # # # # #             st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # # #             st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # # #             st.subheader("🧠 Crop Advisor Voting Results")
# # # # # # # # # # #             if len(sorted_votes) > 0:
# # # # # # # # # # #                 st.markdown(f"- Preference 1: **{sorted_votes[0][0]}**")
# # # # # # # # # # #             if len(sorted_votes) > 1:
# # # # # # # # # # #                 st.markdown(f"- Preference 2: **{sorted_votes[1][0]}**")
# # # # # # # # # # #             st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # # #             st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {final_prediction}</div>', unsafe_allow_html=True)

# # # # # # # # # # #     except ValueError:
# # # # # # # # # # #         st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)


# # # # # # # # # # import streamlit as st
# # # # # # # # # # import joblib
# # # # # # # # # # from collections import Counter

# # # # # # # # # # # Load models
# # # # # # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # # # # # rf_model = joblib.load('rf_model.pkl')
# # # # # # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # # # # # Page config
# # # # # # # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # # # # # # Initialize session state
# # # # # # # # # # if "page" not in st.session_state:
# # # # # # # # # #     st.session_state.page = "input"

# # # # # # # # # # if "inputs" not in st.session_state:
# # # # # # # # # #     st.session_state.inputs = {}

# # # # # # # # # # if "prediction" not in st.session_state:
# # # # # # # # # #     st.session_state.prediction = {}

# # # # # # # # # # # CSS
# # # # # # # # # # st.markdown("""
# # # # # # # # # #     <style>
# # # # # # # # # #         .title {
# # # # # # # # # #             font-size: 48px;
# # # # # # # # # #             font-weight: bold;
# # # # # # # # # #             color: #228B22;
# # # # # # # # # #             text-align: center;
# # # # # # # # # #         }
# # # # # # # # # #         .subtitle {
# # # # # # # # # #             font-size: 20px;
# # # # # # # # # #             text-align: center;
# # # # # # # # # #             color: #555;
# # # # # # # # # #         }
# # # # # # # # # #         .section {
# # # # # # # # # #             background-color: #f9f9f9;
# # # # # # # # # #             padding: 25px;
# # # # # # # # # #             border-radius: 12px;
# # # # # # # # # #             box-shadow: 0 2px 8px rgba(0,0,0,0.1);
# # # # # # # # # #             margin-bottom: 30px;
# # # # # # # # # #         }
# # # # # # # # # #         .result-box {
# # # # # # # # # #             background-color: #e6ffee;
# # # # # # # # # #             border: 2px solid #00cc66;
# # # # # # # # # #             padding: 20px;
# # # # # # # # # #             border-radius: 10px;
# # # # # # # # # #             font-size: 22px;
# # # # # # # # # #             font-weight: bold;
# # # # # # # # # #             color: #006600;
# # # # # # # # # #         }
# # # # # # # # # #         .error-box {
# # # # # # # # # #             background-color: #ffe6e6;
# # # # # # # # # #             border: 2px solid #ff4d4d;
# # # # # # # # # #             padding: 20px;
# # # # # # # # # #             border-radius: 10px;
# # # # # # # # # #             font-size: 20px;
# # # # # # # # # #             font-weight: bold;
# # # # # # # # # #             color: #990000;
# # # # # # # # # #         }
# # # # # # # # # #     </style>
# # # # # # # # # # """, unsafe_allow_html=True)

# # # # # # # # # # # -------------------- INPUT PAGE --------------------
# # # # # # # # # # if st.session_state.page == "input":
# # # # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # # # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # # # # # #     with st.container():
# # # # # # # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # #         st.subheader("🔢 Enter Parameters")

# # # # # # # # # #         col1, col2, col3 = st.columns(3)
# # # # # # # # # #         with col1:
# # # # # # # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # # # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # # # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # # # # # #         with col2:
# # # # # # # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # # # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # # # # # #         with col3:
# # # # # # # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # # # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # # # # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # #         # Button Click Logic
# # # # # # # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # # # # # # #             try:
# # # # # # # # # #                 # Convert inputs
# # # # # # # # # #                 nitrogen = float(nitrogen)
# # # # # # # # # #                 phosphorus = float(phosphorus)
# # # # # # # # # #                 potassium = float(potassium)
# # # # # # # # # #                 temperature = float(temperature)
# # # # # # # # # #                 humidity = float(humidity)
# # # # # # # # # #                 ph = float(ph)
# # # # # # # # # #                 rainfall = float(rainfall)

# # # # # # # # # #                 # Validation
# # # # # # # # # #                 errors = []
# # # # # # # # # #                 if not (0 <= nitrogen <= 100):
# # # # # # # # # #                     errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # # # # # #                 if not (0 <= phosphorus <= 100):
# # # # # # # # # #                     errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # # # # # #                 if not (0 <= potassium <= 100):
# # # # # # # # # #                     errors.append("🥔 Potassium must be between 0 and 100.")
# # # # # # # # # #                 if not (0 <= temperature <= 50):
# # # # # # # # # #                     errors.append("🌡️ Temperature must be between 0.0 and 50.0°C.")
# # # # # # # # # #                 if not (0 <= humidity <= 100):
# # # # # # # # # #                     errors.append("💧 Humidity must be between 0.0 and 100.0%.")
# # # # # # # # # #                 if not (0 <= ph <= 14):
# # # # # # # # # #                     errors.append("🧪 pH must be between 0.0 and 14.0.")
# # # # # # # # # #                 if not (0 <= rainfall <= 500):
# # # # # # # # # #                     errors.append("🌧️ Rainfall must be between 0.0 and 500.0 mm.")

# # # # # # # # # #                 if errors:
# # # # # # # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # # # # # #                     for err in errors:
# # # # # # # # # #                         st.markdown(f"- {err}")
# # # # # # # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # # # # # # #                 else:
# # # # # # # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # # # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # # # # # # #                     pred_rf = rf_model.predict(input_data)[0]
# # # # # # # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # # # # # # #                     predictions = [pred_dt, pred_rf, pred_svm]
# # # # # # # # # #                     vote_counts = Counter(predictions)
# # # # # # # # # #                     sorted_votes = vote_counts.most_common()
# # # # # # # # # #                     final_crop = sorted_votes[0][0]

# # # # # # # # # #                     # Store results in session
# # # # # # # # # #                     st.session_state.inputs = {
# # # # # # # # # #                         "Decision Tree": pred_dt,
# # # # # # # # # #                         "Random Forest": pred_rf,
# # # # # # # # # #                         "SVM": pred_svm,
# # # # # # # # # #                         "Votes": sorted_votes,
# # # # # # # # # #                         "Final": final_crop
# # # # # # # # # #                     }

# # # # # # # # # #                     st.session_state.page = "result"
# # # # # # # # # #                     st.rerun()

# # # # # # # # # #             except ValueError:
# # # # # # # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # # # # # # # # -------------------- RESULT PAGE --------------------
# # # # # # # # # # elif st.session_state.page == "result":
# # # # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)
# # # # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # #     st.subheader("📊 Model Predictions")
# # # # # # # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # # # # # # #     st.write(f"**Random Forest Prediction:** {st.session_state.inputs['Random Forest']}")
# # # # # # # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # # #     st.subheader("🧠 Voting Results")
# # # # # # # # # #     for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # # # # # # # #         st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# # # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # # # # # # #     if st.button("🔁 Go Back"):
# # # # # # # # # #         st.session_state.page = "input"
# # # # # # # # # #         st.rerun()


# # # # # # # # #the blow code is to add back ground image


# # # # # # # # # import streamlit as st
# # # # # # # # # import joblib
# # # # # # # # # from collections import Counter

# # # # # # # # # # Load models
# # # # # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # # # # rf_model = joblib.load('rf_model.pkl')
# # # # # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # # # # Page config
# # # # # # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # # # # # Initialize session state
# # # # # # # # # if "page" not in st.session_state:
# # # # # # # # #     st.session_state.page = "input"

# # # # # # # # # if "inputs" not in st.session_state:
# # # # # # # # #     st.session_state.inputs = {}

# # # # # # # # # if "prediction" not in st.session_state:
# # # # # # # # #     st.session_state.prediction = {}

# # # # # # # # # # CSS to add background image
# # # # # # # # # input_page_background = "https://www.example.com/your-input-background-image.jpg"  # replace with actual URL
# # # # # # # # # result_page_background = "https://www.example.com/your-result-background-image.jpg"  # replace with actual URL

# # # # # # # # # st.markdown(f"""
# # # # # # # # #     <style>
# # # # # # # # #         .input-page {{
# # # # # # # # #             background-image: url('{input_page_background}');
# # # # # # # # #             background-size: cover;
# # # # # # # # #             background-position: center;
# # # # # # # # #             background-attachment: fixed;
# # # # # # # # #             height: 100vh;
# # # # # # # # #             color: white;
# # # # # # # # #         }}
# # # # # # # # #         .result-page {{
# # # # # # # # #             background-image: url('{result_page_background}');
# # # # # # # # #             background-size: cover;
# # # # # # # # #             background-position: center;
# # # # # # # # #             background-attachment: fixed;
# # # # # # # # #             height: 100vh;
# # # # # # # # #             color: white;
# # # # # # # # #         }}
# # # # # # # # #         .title {{
# # # # # # # # #             font-size: 48px;
# # # # # # # # #             font-weight: bold;
# # # # # # # # #             color: #228B22;
# # # # # # # # #             text-align: center;
# # # # # # # # #         }}
# # # # # # # # #         .subtitle {{
# # # # # # # # #             font-size: 20px;
# # # # # # # # #             text-align: center;
# # # # # # # # #             color: #555;
# # # # # # # # #         }}
# # # # # # # # #         .section {{
# # # # # # # # #             background-color: rgba(255, 255, 255, 0.7);
# # # # # # # # #             padding: 25px;
# # # # # # # # #             border-radius: 12px;
# # # # # # # # #             box-shadow: 0 2px 8px rgba(0,0,0,0.1);
# # # # # # # # #             margin-bottom: 30px;
# # # # # # # # #         }}
# # # # # # # # #         .result-box {{
# # # # # # # # #             background-color: rgba(230, 255, 230, 0.9);
# # # # # # # # #             border: 2px solid #00cc66;
# # # # # # # # #             padding: 20px;
# # # # # # # # #             border-radius: 10px;
# # # # # # # # #             font-size: 22px;
# # # # # # # # #             font-weight: bold;
# # # # # # # # #             color: #006600;
# # # # # # # # #         }}
# # # # # # # # #         .error-box {{
# # # # # # # # #             background-color: rgba(255, 230, 230, 0.9);
# # # # # # # # #             border: 2px solid #ff4d4d;
# # # # # # # # #             padding: 20px;
# # # # # # # # #             border-radius: 10px;
# # # # # # # # #             font-size: 20px;
# # # # # # # # #             font-weight: bold;
# # # # # # # # #             color: #990000;
# # # # # # # # #         }}
# # # # # # # # #     </style>
# # # # # # # # # """, unsafe_allow_html=True)

# # # # # # # # # # -------------------- INPUT PAGE --------------------
# # # # # # # # # if st.session_state.page == "input":
# # # # # # # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # # # # #     with st.container():
# # # # # # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # #         st.subheader("🔢 Enter Parameters")

# # # # # # # # #         col1, col2, col3 = st.columns(3)
# # # # # # # # #         with col1:
# # # # # # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # # # # #         with col2:
# # # # # # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # # # # #         with col3:
# # # # # # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # # # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # #         # Button Click Logic
# # # # # # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # # # # # #             try:
# # # # # # # # #                 # Convert inputs
# # # # # # # # #                 nitrogen = float(nitrogen)
# # # # # # # # #                 phosphorus = float(phosphorus)
# # # # # # # # #                 potassium = float(potassium)
# # # # # # # # #                 temperature = float(temperature)
# # # # # # # # #                 humidity = float(humidity)
# # # # # # # # #                 ph = float(ph)
# # # # # # # # #                 rainfall = float(rainfall)

# # # # # # # # #                 # Validation
# # # # # # # # #                 errors = []
# # # # # # # # #                 if not (0 <= nitrogen <= 100):
# # # # # # # # #                     errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # # # # #                 if not (0 <= phosphorus <= 100):
# # # # # # # # #                     errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # # # # #                 if not (0 <= potassium <= 100):
# # # # # # # # #                     errors.append("🥔 Potassium must be between 0 and 100.")
# # # # # # # # #                 if not (0 <= temperature <= 50):
# # # # # # # # #                     errors.append("🌡️ Temperature must be between 0.0 and 50.0°C.")
# # # # # # # # #                 if not (0 <= humidity <= 100):
# # # # # # # # #                     errors.append("💧 Humidity must be between 0.0 and 100.0%.")
# # # # # # # # #                 if not (0 <= ph <= 14):
# # # # # # # # #                     errors.append("🧪 pH must be between 0.0 and 14.0.")
# # # # # # # # #                 if not (0 <= rainfall <= 500):
# # # # # # # # #                     errors.append("🌧️ Rainfall must be between 0.0 and 500.0 mm.")

# # # # # # # # #                 if errors:
# # # # # # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # # # # #                     for err in errors:
# # # # # # # # #                         st.markdown(f"- {err}")
# # # # # # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # # # # # #                 else:
# # # # # # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # # # # # #                     pred_rf = rf_model.predict(input_data)[0]
# # # # # # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # # # # # #                     predictions = [pred_dt, pred_rf, pred_svm]
# # # # # # # # #                     vote_counts = Counter(predictions)
# # # # # # # # #                     sorted_votes = vote_counts.most_common()
# # # # # # # # #                     final_crop = sorted_votes[0][0]

# # # # # # # # #                     # Store results in session
# # # # # # # # #                     st.session_state.inputs = {
# # # # # # # # #                         "Decision Tree": pred_dt,
# # # # # # # # #                         "Random Forest": pred_rf,
# # # # # # # # #                         "SVM": pred_svm,
# # # # # # # # #                         "Votes": sorted_votes,
# # # # # # # # #                         "Final": final_crop
# # # # # # # # #                     }

# # # # # # # # #                     st.session_state.page = "result"
# # # # # # # # #                     st.rerun()

# # # # # # # # #             except ValueError:
# # # # # # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # # -------------------- RESULT PAGE --------------------
# # # # # # # # # elif st.session_state.page == "result":
# # # # # # # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)
# # # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # #     st.subheader("📊 Model Predictions")
# # # # # # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # # # # # #     st.write(f"**Random Forest Prediction:** {st.session_state.inputs['Random Forest']}")
# # # # # # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # # #     st.subheader("🧠 Voting Results")
# # # # # # # # #     for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # # # # # # #         st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # # # # # #     if st.button("🔁 Go Back"):
# # # # # # # # #         st.session_state.page = "input"
# # # # # # # # #         st.rerun()

# # # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)


# # # # # # # # import streamlit as st
# # # # # # # # import joblib
# # # # # # # # from collections import Counter

# # # # # # # # # Load models
# # # # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # # # rf_model = joblib.load('rf_model.pkl')
# # # # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # # # Page config
# # # # # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # # # # Initialize session state
# # # # # # # # if "page" not in st.session_state:
# # # # # # # #     st.session_state.page = "input"

# # # # # # # # if "inputs" not in st.session_state:
# # # # # # # #     st.session_state.inputs = {}

# # # # # # # # if "prediction" not in st.session_state:
# # # # # # # #     st.session_state.prediction = {}

# # # # # # # # # CSS to add background image
# # # # # # # # input_page_background = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg/v1/fill/w_740,h_490,al_c,q_85,usm_0.66_1.00_0.01,enc_avif,quality_auto/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"  # replace with actual URL
# # # # # # # # result_page_background = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8OTh8fGZhcm18ZW58MHx8MHx8fDA%3D"  # replace with actual URL

# # # # # # # # st.markdown(f"""
# # # # # # # #     <style>
# # # # # # # #         .input-page {{
# # # # # # # #             background-image: url('{input_page_background}');
# # # # # # # #             background-size: cover;
# # # # # # # #             background-position: center;
# # # # # # # #             background-attachment: scroll;
# # # # # # # #             height: 100vh;
# # # # # # # #             color: white;
# # # # # # # #         }}
# # # # # # # #         .result-page {{
# # # # # # # #             background-image: url('{result_page_background}');
# # # # # # # #             background-size: cover;
# # # # # # # #             background-position: center;
# # # # # # # #             background-attachment: scroll;
# # # # # # # #             height: 100vh;
# # # # # # # #             color: white;
# # # # # # # #         }}
# # # # # # # #         .title {{
# # # # # # # #             font-size: 48px;
# # # # # # # #             font-weight: bold;
# # # # # # # #             color: #228B22;
# # # # # # # #             text-align: center;
# # # # # # # #             z-index: 10;
# # # # # # # #         }}
# # # # # # # #         .subtitle {{
# # # # # # # #             font-size: 20px;
# # # # # # # #             text-align: center;
# # # # # # # #             color: #555;
# # # # # # # #             z-index: 10;
# # # # # # # #         }}
# # # # # # # #         .section {{
# # # # # # # #             background-color: rgba(255, 255, 255, 0.7);  /* Semi-transparent background */
# # # # # # # #             padding: 25px;
# # # # # # # #             border-radius: 12px;
# # # # # # # #             box-shadow: 0 2px 8px rgba(0,0,0,0.1);
# # # # # # # #             margin-bottom: 30px;
# # # # # # # #             z-index: 10;
# # # # # # # #         }}
# # # # # # # #         .result-box {{
# # # # # # # #             background-color: rgba(230, 255, 230, 0.9);
# # # # # # # #             border: 2px solid #00cc66;
# # # # # # # #             padding: 20px;
# # # # # # # #             border-radius: 10px;
# # # # # # # #             font-size: 22px;
# # # # # # # #             font-weight: bold;
# # # # # # # #             color: #006600;
# # # # # # # #             z-index: 10;
# # # # # # # #         }}
# # # # # # # #         .error-box {{
# # # # # # # #             background-color: rgba(255, 230, 230, 0.9);
# # # # # # # #             border: 2px solid #ff4d4d;
# # # # # # # #             padding: 20px;
# # # # # # # #             border-radius: 10px;
# # # # # # # #             font-size: 20px;
# # # # # # # #             font-weight: bold;
# # # # # # # #             color: #990000;
# # # # # # # #             z-index: 10;
# # # # # # # #         }}
# # # # # # # #     </style>
# # # # # # # # """, unsafe_allow_html=True)

# # # # # # # # # -------------------- INPUT PAGE --------------------
# # # # # # # # if st.session_state.page == "input":
# # # # # # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # # # #     with st.container():
# # # # # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # #         st.subheader("🔢 Enter Parameters")

# # # # # # # #         col1, col2, col3 = st.columns(3)
# # # # # # # #         with col1:
# # # # # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # # # #         with col2:
# # # # # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # # # #         with col3:
# # # # # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # #         # Button Click Logic
# # # # # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # # # # #             try:
# # # # # # # #                 # Convert inputs
# # # # # # # #                 nitrogen = float(nitrogen)
# # # # # # # #                 phosphorus = float(phosphorus)
# # # # # # # #                 potassium = float(potassium)
# # # # # # # #                 temperature = float(temperature)
# # # # # # # #                 humidity = float(humidity)
# # # # # # # #                 ph = float(ph)
# # # # # # # #                 rainfall = float(rainfall)

# # # # # # # #                 # Validation
# # # # # # # #                 errors = []
# # # # # # # #                 if not (0 <= nitrogen <= 100):
# # # # # # # #                     errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # # # #                 if not (0 <= phosphorus <= 100):
# # # # # # # #                     errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # # # #                 if not (0 <= potassium <= 100):
# # # # # # # #                     errors.append("🥔 Potassium must be between 0 and 100.")
# # # # # # # #                 if not (0 <= temperature <= 50):
# # # # # # # #                     errors.append("🌡️ Temperature must be between 0.0 and 50.0°C.")
# # # # # # # #                 if not (0 <= humidity <= 100):
# # # # # # # #                     errors.append("💧 Humidity must be between 0.0 and 100.0%.")
# # # # # # # #                 if not (0 <= ph <= 14):
# # # # # # # #                     errors.append("🧪 pH must be between 0.0 and 14.0.")
# # # # # # # #                 if not (0 <= rainfall <= 500):
# # # # # # # #                     errors.append("🌧️ Rainfall must be between 0.0 and 500.0 mm.")

# # # # # # # #                 if errors:
# # # # # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # # # #                     for err in errors:
# # # # # # # #                         st.markdown(f"- {err}")
# # # # # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # # # # #                 else:
# # # # # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # # # # #                     pred_rf = rf_model.predict(input_data)[0]
# # # # # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # # # # #                     predictions = [pred_dt, pred_rf, pred_svm]
# # # # # # # #                     vote_counts = Counter(predictions)
# # # # # # # #                     sorted_votes = vote_counts.most_common()
# # # # # # # #                     final_crop = sorted_votes[0][0]

# # # # # # # #                     # Store results in session
# # # # # # # #                     st.session_state.inputs = {
# # # # # # # #                         "Decision Tree": pred_dt,
# # # # # # # #                         "Random Forest": pred_rf,
# # # # # # # #                         "SVM": pred_svm,
# # # # # # # #                         "Votes": sorted_votes,
# # # # # # # #                         "Final": final_crop
# # # # # # # #                     }

# # # # # # # #                     st.session_state.page = "result"
# # # # # # # #                     st.rerun()

# # # # # # # #             except ValueError:
# # # # # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # # -------------------- RESULT PAGE --------------------
# # # # # # # # elif st.session_state.page == "result":
# # # # # # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)
# # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # #     st.subheader("📊 Model Predictions")
# # # # # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # # # # #     st.write(f"**Random Forest Prediction:** {st.session_state.inputs['Random Forest']}")
# # # # # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # # #     st.subheader("🧠 Voting Results")
# # # # # # # #     for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # # # # # #         st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # # # # #     if st.button("🔁 Go Back"):
# # # # # # # #         st.session_state.page = "input"
# # # # # # # #         st.rerun()

# # # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # import streamlit as st
# # # # # # # import joblib
# # # # # # # from collections import Counter

# # # # # # # # Load models
# # # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # # knn_model = joblib.load('knn_model.pkl')
# # # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # # Page config
# # # # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # # # Initialize session state
# # # # # # # if "page" not in st.session_state:
# # # # # # #     st.session_state.page = "input"

# # # # # # # if "inputs" not in st.session_state:
# # # # # # #     st.session_state.inputs = {}

# # # # # # # # Background images
# # # # # # # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # # # # # # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # # # # # # CSS
# # # # # # # st.markdown(f"""
# # # # # # #     <style>
# # # # # # #         .input-page {{
# # # # # # #             background-image: url('{input_bg}');
# # # # # # #             background-size: cover;
# # # # # # #             background-position: center;
# # # # # # #             height: 100vh;
# # # # # # #             color: white;
# # # # # # #         }}
# # # # # # #         .result-page {{
# # # # # # #             background-image: url('{result_bg}');
# # # # # # #             background-size: cover;
# # # # # # #             background-position: center;
# # # # # # #             height: 100vh;
# # # # # # #             color: white;
# # # # # # #         }}
# # # # # # #         .title {{
# # # # # # #             font-size: 48px;
# # # # # # #             font-weight: bold;
# # # # # # #             color: #228B22;
# # # # # # #             text-align: center;
# # # # # # #         }}
# # # # # # #         .subtitle {{
# # # # # # #             font-size: 20px;
# # # # # # #             text-align: center;
# # # # # # #             color: #333;
# # # # # # #         }}
# # # # # # #         .section {{
# # # # # # #             background-color: rgba(255, 255, 255, 0.7);
# # # # # # #             padding: 25px;
# # # # # # #             border-radius: 12px;
# # # # # # #             margin-bottom: 30px;
# # # # # # #         }}
# # # # # # #         .result-box {{
# # # # # # #             background-color: rgba(230, 255, 230, 0.9);
# # # # # # #             border: 2px solid #00cc66;
# # # # # # #             padding: 20px;
# # # # # # #             border-radius: 10px;
# # # # # # #             font-size: 22px;
# # # # # # #             font-weight: bold;
# # # # # # #             color: #006600;
# # # # # # #         }}
# # # # # # #         .error-box {{
# # # # # # #             background-color: rgba(255, 230, 230, 0.9);
# # # # # # #             border: 2px solid #ff4d4d;
# # # # # # #             padding: 20px;
# # # # # # #             border-radius: 10px;
# # # # # # #             font-size: 20px;
# # # # # # #             font-weight: bold;
# # # # # # #             color: #990000;
# # # # # # #         }}
# # # # # # #     </style>
# # # # # # # """, unsafe_allow_html=True)

# # # # # # # # ---------------- INPUT PAGE ----------------
# # # # # # # if st.session_state.page == "input":
# # # # # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # # #     with st.container():
# # # # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # #         st.subheader("🔢 Enter Parameters")

# # # # # # #         col1, col2, col3 = st.columns(3)
# # # # # # #         with col1:
# # # # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # # #         with col2:
# # # # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # # #         with col3:
# # # # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # # # #             try:
# # # # # # #                 # Convert and validate inputs
# # # # # # #                 nitrogen = float(nitrogen)
# # # # # # #                 phosphorus = float(phosphorus)
# # # # # # #                 potassium = float(potassium)
# # # # # # #                 temperature = float(temperature)
# # # # # # #                 humidity = float(humidity)
# # # # # # #                 ph = float(ph)
# # # # # # #                 rainfall = float(rainfall)

# # # # # # #                 errors = []
# # # # # # #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # # #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # # #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# # # # # # #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# # # # # # #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# # # # # # #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# # # # # # #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# # # # # # #                 if errors:
# # # # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # # #                     for err in errors:
# # # # # # #                         st.markdown(f"- {err}")
# # # # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # # # #                 else:
# # # # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # # # #                     pred_knn = knn_model.predict(input_data)[0]
# # # # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # # # #                     predictions = [pred_dt, pred_knn, pred_svm]
# # # # # # #                     vote_counts = Counter(predictions)
# # # # # # #                     sorted_votes = vote_counts.most_common()
# # # # # # #                     final_crop = sorted_votes[0][0]

# # # # # # #                     st.session_state.inputs = {
# # # # # # #                         "Decision Tree": pred_dt,
# # # # # # #                         "KNN": pred_knn,
# # # # # # #                         "SVM": pred_svm,
# # # # # # #                         "Votes": sorted_votes,
# # # # # # #                         "Final": final_crop
# # # # # # #                     }
# # # # # # #                     st.session_state.page = "result"
# # # # # # #                     st.rerun()

# # # # # # #             except ValueError:
# # # # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # # ---------------- RESULT PAGE ----------------
# # # # # # # elif st.session_state.page == "result":
# # # # # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)
# # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # #     st.subheader("📊 Model Predictions")
# # # # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # # # #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# # # # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # # #     st.subheader("🧠 Crop Recommendation preference Results")
# # # # # # #     for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # # # # #         st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # # # #     if st.button("🔁 Go Back"):
# # # # # # #         st.session_state.page = "input"
# # # # # # #         st.rerun()

# # # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # import streamlit as st
# # # # # # import joblib
# # # # # # from collections import Counter

# # # # # # # Load models
# # # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # # knn_model = joblib.load('knn_model.pkl')
# # # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # # Page config
# # # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # # Initialize session state
# # # # # # if "page" not in st.session_state:
# # # # # #     st.session_state.page = "input"

# # # # # # if "inputs" not in st.session_state:
# # # # # #     st.session_state.inputs = {}

# # # # # # # Background images
# # # # # # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # # # # # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # # # # # CSS
# # # # # # st.markdown(f"""
# # # # # #     <style>
# # # # # #         .input-page {{
# # # # # #             background-image: url('{input_bg}');
# # # # # #             background-size: cover;
# # # # # #             background-position: center;
# # # # # #             height: 100vh;
# # # # # #             color: white;
# # # # # #         }}
# # # # # #         .result-page {{
# # # # # #             background-image: url('{result_bg}');
# # # # # #             background-size: cover;
# # # # # #             background-position: center;
# # # # # #             height: 100vh;
# # # # # #             color: white;
# # # # # #         }}
# # # # # #         .title {{
# # # # # #             font-size: 48px;
# # # # # #             font-weight: bold;
# # # # # #             color: #228B22;
# # # # # #             text-align: center;
# # # # # #         }}
# # # # # #         .subtitle {{
# # # # # #             font-size: 20px;
# # # # # #             text-align: center;
# # # # # #             color: #333;
# # # # # #         }}
# # # # # #         .section {{
# # # # # #             background-color: rgba(255, 255, 255, 0.7);
# # # # # #             padding: 25px;
# # # # # #             border-radius: 12px;
# # # # # #             margin-bottom: 30px;
# # # # # #         }}
# # # # # #         .result-box {{
# # # # # #             background-color: rgba(230, 255, 230, 0.9);
# # # # # #             border: 2px solid #00cc66;
# # # # # #             padding: 20px;
# # # # # #             border-radius: 10px;
# # # # # #             font-size: 22px;
# # # # # #             font-weight: bold;
# # # # # #             color: #006600;
# # # # # #         }}
# # # # # #         .error-box {{
# # # # # #             background-color: rgba(255, 230, 230, 0.9);
# # # # # #             border: 2px solid #ff4d4d;
# # # # # #             padding: 20px;
# # # # # #             border-radius: 10px;
# # # # # #             font-size: 20px;
# # # # # #             font-weight: bold;
# # # # # #             color: #990000;
# # # # # #         }}
# # # # # #     </style>
# # # # # # """, unsafe_allow_html=True)

# # # # # # # ---------------- INPUT PAGE ----------------
# # # # # # if st.session_state.page == "input":
# # # # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # # #     with st.container():
# # # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # #         st.subheader("🔢 Enter Parameters")

# # # # # #         col1, col2, col3 = st.columns(3)
# # # # # #         with col1:
# # # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # # #         with col2:
# # # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # # #         with col3:
# # # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # # #             try:
# # # # # #                 # Convert and validate inputs
# # # # # #                 nitrogen = float(nitrogen)
# # # # # #                 phosphorus = float(phosphorus)
# # # # # #                 potassium = float(potassium)
# # # # # #                 temperature = float(temperature)
# # # # # #                 humidity = float(humidity)
# # # # # #                 ph = float(ph)
# # # # # #                 rainfall = float(rainfall)

# # # # # #                 errors = []
# # # # # #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # # #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # # #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# # # # # #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# # # # # #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# # # # # #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# # # # # #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# # # # # #                 if errors:
# # # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # # #                     for err in errors:
# # # # # #                         st.markdown(f"- {err}")
# # # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # # #                 else:
# # # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # # #                     pred_knn = knn_model.predict(input_data)[0]
# # # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # # #                     predictions = [pred_dt, pred_knn, pred_svm]
# # # # # #                     vote_counts = Counter(predictions)
# # # # # #                     sorted_votes = vote_counts.most_common()
# # # # # #                     final_crop = sorted_votes[0][0]

# # # # # #                     st.session_state.inputs = {
# # # # # #                         "Decision Tree": pred_dt,
# # # # # #                         "KNN": pred_knn,
# # # # # #                         "SVM": pred_svm,
# # # # # #                         "Votes": sorted_votes,
# # # # # #                         "Final": final_crop
# # # # # #                     }
# # # # # #                     st.session_state.page = "result"
# # # # # #                     st.rerun()

# # # # # #             except ValueError:
# # # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # # ---------------- RESULT PAGE ----------------
# # # # # # elif st.session_state.page == "result":
# # # # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)
    
# # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # #     st.subheader("📊 Model Predictions")
# # # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # # #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# # # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # # #     st.subheader("🧠 Crop Recommendation preference Results")
# # # # # #     for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # # # #         st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # # #     if st.button("🔁 Go Back"):
# # # # # #         st.session_state.page = "input"
# # # # # #         st.rerun()

# # # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # import streamlit as st
# # # # # import joblib
# # # # # from collections import Counter

# # # # # # Load models
# # # # # dt_model = joblib.load('dt_model.pkl')
# # # # # knn_model = joblib.load('knn_model.pkl')
# # # # # svm_model = joblib.load('svm_model.pkl')

# # # # # # Page config
# # # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # # Initialize session state
# # # # # if "page" not in st.session_state:
# # # # #     st.session_state.page = "input"

# # # # # if "inputs" not in st.session_state:
# # # # #     st.session_state.inputs = {}

# # # # # # Background images
# # # # # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # # # # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # # # # CSS
# # # # # st.markdown(f"""
# # # # #     <style>
# # # # #         .input-page {{
# # # # #             background-image: url('{input_bg}');
# # # # #             background-size: cover;
# # # # #             background-position: center;
# # # # #             height: 100vh;
# # # # #             color: white;
# # # # #         }}
# # # # #         .result-page {{
# # # # #             background-image: url('{result_bg}');
# # # # #             background-size: cover;
# # # # #             background-position: center;
# # # # #             height: 100vh;
# # # # #             color: white;
# # # # #         }}
# # # # #         .title {{
# # # # #             font-size: 48px;
# # # # #             font-weight: bold;
# # # # #             color: #228B22;
# # # # #             text-align: center;
# # # # #         }}
# # # # #         .subtitle {{
# # # # #             font-size: 20px;
# # # # #             text-align: center;
# # # # #             color: #333;
# # # # #         }}
# # # # #         .section {{
# # # # #             background-color: rgba(255, 255, 255, 0.7);
# # # # #             padding: 25px;
# # # # #             border-radius: 12px;
# # # # #             margin-bottom: 30px;
# # # # #         }}
# # # # #         .result-box {{
# # # # #             background-color: rgba(230, 255, 230, 0.9);
# # # # #             border: 2px solid #00cc66;
# # # # #             padding: 20px;
# # # # #             border-radius: 10px;
# # # # #             font-size: 22px;
# # # # #             font-weight: bold;
# # # # #             color: #006600;
# # # # #         }}
# # # # #         .error-box {{
# # # # #             background-color: rgba(255, 230, 230, 0.9);
# # # # #             border: 2px solid #ff4d4d;
# # # # #             padding: 20px;
# # # # #             border-radius: 10px;
# # # # #             font-size: 20px;
# # # # #             font-weight: bold;
# # # # #             color: #990000;
# # # # #         }}
# # # # #     </style>
# # # # # """, unsafe_allow_html=True)

# # # # # # ---------------- INPUT PAGE ----------------
# # # # # if st.session_state.page == "input":
# # # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # # #     with st.container():
# # # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # #         st.subheader("🔢 Enter Parameters")

# # # # #         col1, col2, col3 = st.columns(3)
# # # # #         with col1:
# # # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # # #         with col2:
# # # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # # #         with col3:
# # # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # # #         if st.button("🌱 Get Crop Recommendation"):
# # # # #             try:
# # # # #                 # Convert and validate inputs
# # # # #                 nitrogen = float(nitrogen)
# # # # #                 phosphorus = float(phosphorus)
# # # # #                 potassium = float(potassium)
# # # # #                 temperature = float(temperature)
# # # # #                 humidity = float(humidity)
# # # # #                 ph = float(ph)
# # # # #                 rainfall = float(rainfall)

# # # # #                 errors = []
# # # # #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # # #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # # #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# # # # #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# # # # #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# # # # #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# # # # #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# # # # #                 if errors:
# # # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # # #                     for err in errors:
# # # # #                         st.markdown(f"- {err}")
# # # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # # #                 else:
# # # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # # #                     pred_knn = knn_model.predict(input_data)[0]
# # # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # # #                     predictions = [pred_dt, pred_knn, pred_svm]
# # # # #                     vote_counts = Counter(predictions)
# # # # #                     sorted_votes = vote_counts.most_common()
# # # # #                     final_crop = sorted_votes[0][0]

# # # # #                     st.session_state.inputs = {
# # # # #                         "Decision Tree": pred_dt,
# # # # #                         "KNN": pred_knn,
# # # # #                         "SVM": pred_svm,
# # # # #                         "Votes": sorted_votes,
# # # # #                         "Final": final_crop
# # # # #                     }
# # # # #                     st.session_state.page = "result"
# # # # #                     st.rerun()

# # # # #             except ValueError:
# # # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # # ---------------- RESULT PAGE ----------------
# # # # # elif st.session_state.page == "result":
# # # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)

# # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # #     st.subheader("📊 Model Predictions")
# # # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # # #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# # # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # # #     st.subheader("🧠 Crop Recommendation Preference Results")

# # # # #     preds = {
# # # # #         "SVM": st.session_state.inputs["SVM"],
# # # # #         "KNN": st.session_state.inputs["KNN"],
# # # # #         "Decision Tree": st.session_state.inputs["Decision Tree"]
# # # # #     }

# # # # #     unique_preds = list(set(preds.values()))

# # # # #     # Set Decision Tree (Model 1) as Preference 1
# # # # #     final_crop = st.session_state.inputs["Final"]
# # # # #     st.markdown(f"- Preference 1: **Decision Tree → {final_crop}** (Final Recommendation)")

# # # # #     # Display other models' predictions
# # # # #     other_crops = [crop for crop in unique_preds if crop != final_crop]
# # # # #     for idx, crop in enumerate(other_crops, start=2):
# # # # #         st.markdown(f"- Preference {idx}: **{crop}**")

# # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # # #     if st.button("🔁 Go Back"):
# # # # #         st.session_state.page = "input"
# # # # #         st.rerun()

# # # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # import streamlit as st
# # # # import joblib
# # # # from collections import Counter

# # # # # Load models
# # # # dt_model = joblib.load('dt_model.pkl')
# # # # knn_model = joblib.load('knn_model.pkl')
# # # # svm_model = joblib.load('svm_model.pkl')

# # # # # Page config
# # # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # # Initialize session state
# # # # if "page" not in st.session_state:
# # # #     st.session_state.page = "input"

# # # # if "inputs" not in st.session_state:
# # # #     st.session_state.inputs = {}

# # # # # Background images
# # # # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # # # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # # # CSS
# # # # st.markdown(f"""
# # # #     <style>
# # # #         .input-page {{
# # # #             background-image: url('{input_bg}');
# # # #             background-size: cover;
# # # #             background-position: center;
# # # #             height: 100vh;
# # # #             color: white;
# # # #         }}
# # # #         .result-page {{
# # # #             background-image: url('{result_bg}');
# # # #             background-size: cover;
# # # #             background-position: center;
# # # #             height: 100vh;
# # # #             color: white;
# # # #         }}
# # # #         .title {{
# # # #             font-size: 48px;
# # # #             font-weight: bold;
# # # #             color: #228B22;
# # # #             text-align: center;
# # # #         }}
# # # #         .subtitle {{
# # # #             font-size: 20px;
# # # #             text-align: center;
# # # #             color: #333;
# # # #         }}
# # # #         .section {{
# # # #             background-color: rgba(255, 255, 255, 0.7);
# # # #             padding: 25px;
# # # #             border-radius: 12px;
# # # #             margin-bottom: 30px;
# # # #         }}
# # # #         .result-box {{
# # # #             background-color: rgba(230, 255, 230, 0.9);
# # # #             border: 2px solid #00cc66;
# # # #             padding: 20px;
# # # #             border-radius: 10px;
# # # #             font-size: 22px;
# # # #             font-weight: bold;
# # # #             color: #006600;
# # # #         }}
# # # #         .error-box {{
# # # #             background-color: rgba(255, 230, 230, 0.9);
# # # #             border: 2px solid #ff4d4d;
# # # #             padding: 20px;
# # # #             border-radius: 10px;
# # # #             font-size: 20px;
# # # #             font-weight: bold;
# # # #             color: #990000;
# # # #         }}
# # # #     </style>
# # # # """, unsafe_allow_html=True)

# # # # # ---------------- INPUT PAGE ----------------
# # # # if st.session_state.page == "input":
# # # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # # #     with st.container():
# # # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # # #         st.subheader("🔢 Enter Parameters")

# # # #         col1, col2, col3 = st.columns(3)
# # # #         with col1:
# # # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # # #         with col2:
# # # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # # #         with col3:
# # # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # # #         st.markdown('</div>', unsafe_allow_html=True)

# # # #         if st.button("🌱 Get Crop Recommendation"):
# # # #             try:
# # # #                 # Convert and validate inputs
# # # #                 nitrogen = float(nitrogen)
# # # #                 phosphorus = float(phosphorus)
# # # #                 potassium = float(potassium)
# # # #                 temperature = float(temperature)
# # # #                 humidity = float(humidity)
# # # #                 ph = float(ph)
# # # #                 rainfall = float(rainfall)

# # # #                 errors = []
# # # #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# # # #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# # # #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# # # #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# # # #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# # # #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# # # #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# # # #                 if errors:
# # # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # # #                     for err in errors:
# # # #                         st.markdown(f"- {err}")
# # # #                     st.markdown('</div>', unsafe_allow_html=True)
# # # #                 else:
# # # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # # #                     pred_dt = dt_model.predict(input_data)[0]
# # # #                     pred_knn = knn_model.predict(input_data)[0]
# # # #                     pred_svm = svm_model.predict(input_data)[0]
# # # #                     predictions = [pred_dt, pred_knn, pred_svm]
# # # #                     vote_counts = Counter(predictions)
# # # #                     sorted_votes = vote_counts.most_common()

# # # #                     # Directly assign the final crop to be the SVM prediction
# # # #                     final_crop = pred_svm

# # # #                     st.session_state.inputs = {
# # # #                         "Decision Tree": pred_dt,
# # # #                         "KNN": pred_knn,
# # # #                         "SVM": pred_svm,
# # # #                         "Votes": sorted_votes,
# # # #                         "Final": final_crop
# # # #                     }
# # # #                     st.session_state.page = "result"
# # # #                     st.rerun()

# # # #             except ValueError:
# # # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # # ---------------- RESULT PAGE ----------------
# # # # elif st.session_state.page == "result":
# # # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)

# # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # #     st.subheader("📊 Model Predictions")
# # # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # # #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# # # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # # #     st.subheader("🧠 Crop Recommendation Preference Results")

# # # #     preds = {
# # # #         "SVM": st.session_state.inputs["SVM"],
# # # #         "KNN": st.session_state.inputs["KNN"],
# # # #         "Decision Tree": st.session_state.inputs["Decision Tree"]
# # # #     }

# # # #     unique_preds = list(set(preds.values()))

# # # #     if len(unique_preds) == 3:
# # # #         st.markdown("All models predicted differently. Showing model-wise preferences:")
# # # #         for idx, (model, crop) in enumerate(preds.items(), start=1):
# # # #             st.markdown(f"- Preference {idx}: **{model} → {crop}**")
# # # #     else:
# # # #         for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # # #             st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")

# # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # # #     if st.button("🔁 Go Back"):
# # # #         st.session_state.page = "input"
# # # #         st.rerun()

# # # #     st.markdown('</div>', unsafe_allow_html=True)

# # # import streamlit as st
# # # import joblib
# # # from collections import Counter

# # # # Load models
# # # dt_model = joblib.load('dt_model.pkl')
# # # knn_model = joblib.load('knn_model.pkl')
# # # svm_model = joblib.load('svm_model.pkl')

# # # # Page config
# # # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # # Initialize session state
# # # if "page" not in st.session_state:
# # #     st.session_state.page = "input"

# # # if "inputs" not in st.session_state:
# # #     st.session_state.inputs = {}

# # # # Background images
# # # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # # CSS
# # # st.markdown(f"""
# # #     <style>
# # #         .input-page {{
# # #             background-image: url('{input_bg}');
# # #             background-size: cover;
# # #             background-position: center;
# # #             height: 100vh;
# # #             color: white;
# # #         }}
# # #         .result-page {{
# # #             background-image: url('{result_bg}');
# # #             background-size: cover;
# # #             background-position: center;
# # #             height: 100vh;
# # #             color: white;
# # #         }}
# # #         .title {{
# # #             font-size: 48px;
# # #             font-weight: bold;
# # #             color: #228B22;
# # #             text-align: center;
# # #         }}
# # #         .subtitle {{
# # #             font-size: 20px;
# # #             text-align: center;
# # #             color: #333;
# # #         }}
# # #         .section {{
# # #             background-color: rgba(255, 255, 255, 0.7);
# # #             padding: 25px;
# # #             border-radius: 12px;
# # #             margin-bottom: 30px;
# # #         }}
# # #         .result-box {{
# # #             background-color: rgba(230, 255, 230, 0.9);
# # #             border: 2px solid #00cc66;
# # #             padding: 20px;
# # #             border-radius: 10px;
# # #             font-size: 22px;
# # #             font-weight: bold;
# # #             color: #006600;
# # #         }}
# # #         .error-box {{
# # #             background-color: rgba(255, 230, 230, 0.9);
# # #             border: 2px solid #ff4d4d;
# # #             padding: 20px;
# # #             border-radius: 10px;
# # #             font-size: 20px;
# # #             font-weight: bold;
# # #             color: #990000;
# # #         }}
# # #     </style>
# # # """, unsafe_allow_html=True)

# # # # ---------------- INPUT PAGE ----------------
# # # if st.session_state.page == "input":
# # #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# # #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# # #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# # #     with st.container():
# # #         st.markdown('<div class="section">', unsafe_allow_html=True)
# # #         st.subheader("🔢 Enter Parameters")

# # #         col1, col2, col3 = st.columns(3)
# # #         with col1:
# # #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# # #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# # #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# # #         with col2:
# # #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# # #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# # #         with col3:
# # #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# # #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# # #         st.markdown('</div>', unsafe_allow_html=True)

# # #         if st.button("🌱 Get Crop Recommendation"):
# # #             try:
# # #                 # Convert and validate inputs
# # #                 nitrogen = float(nitrogen)
# # #                 phosphorus = float(phosphorus)
# # #                 potassium = float(potassium)
# # #                 temperature = float(temperature)
# # #                 humidity = float(humidity)
# # #                 ph = float(ph)
# # #                 rainfall = float(rainfall)

# # #                 errors = []
# # #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# # #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# # #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# # #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# # #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# # #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# # #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# # #                 if errors:
# # #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# # #                     for err in errors:
# # #                         st.markdown(f"- {err}")
# # #                     st.markdown('</div>', unsafe_allow_html=True)
# # #                 else:
# # #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# # #                     pred_dt = dt_model.predict(input_data)[0]
# # #                     pred_knn = knn_model.predict(input_data)[0]
# # #                     pred_svm = svm_model.predict(input_data)[0]
# # #                     predictions = [pred_dt, pred_knn, pred_svm]
# # #                     vote_counts = Counter(predictions)
# # #                     sorted_votes = vote_counts.most_common()
# # #                     final_crop = sorted_votes[0][0]

# # #                     st.session_state.inputs = {
# # #                         "Decision Tree": pred_dt,
# # #                         "KNN": pred_knn,
# # #                         "SVM": pred_svm,
# # #                         "Votes": sorted_votes,
# # #                         "Final": final_crop
# # #                     }
# # #                     st.session_state.page = "result"
# # #                     st.rerun()

# # #             except ValueError:
# # #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# # #     st.markdown('</div>', unsafe_allow_html=True)

# # # # ---------------- RESULT PAGE ----------------
# # # elif st.session_state.page == "result":
# # #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# # #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)

# # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # #     st.subheader("📊 Model Predictions")
# # #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# # #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# # #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# # #     st.markdown('</div>', unsafe_allow_html=True)

# # #     st.markdown('<div class="section">', unsafe_allow_html=True)
# # #     st.subheader("🧠 Crop Recommendation Preference Results")

# # #     preds = {
# # #         "SVM": st.session_state.inputs["SVM"],
# # #         "KNN": st.session_state.inputs["KNN"],
# # #         "Decision Tree": st.session_state.inputs["Decision Tree"]
# # #     }

# # #     unique_preds = list(set(preds.values()))

# # #     if len(unique_preds) == 3:
# # #         st.markdown("All models predicted differently. Showing preferences based on crop predictions:")
# # #         for idx, crop in enumerate(preds.values(), start=1):
# # #             st.markdown(f"- Preference {idx}: **{crop}**")
# # #     else:
# # #         for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# # #             st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")

# # #     st.markdown('</div>', unsafe_allow_html=True)

# # #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {st.session_state.inputs["Final"]}</div>', unsafe_allow_html=True)

# # #     if st.button("🔁 Go Back"):
# # #         st.session_state.page = "input"
# # #         st.rerun()

# # #     st.markdown('</div>', unsafe_allow_html=True)

# # import streamlit as st
# # import joblib
# # from collections import Counter

# # # Load models
# # dt_model = joblib.load('dt_model.pkl')
# # knn_model = joblib.load('knn_model.pkl')
# # svm_model = joblib.load('svm_model.pkl')

# # # Page config
# # st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# # # Initialize session state
# # if "page" not in st.session_state:
# #     st.session_state.page = "input"

# # if "inputs" not in st.session_state:
# #     st.session_state.inputs = {}

# # # Background images
# # input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
# # result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# # # CSS
# # st.markdown(f"""
# #     <style>
# #         .input-page {{
# #             background-image: url('{input_bg}');
# #             background-size: cover;
# #             background-position: center;
# #             height: 100vh;
# #             color: white;
# #         }}
# #         .result-page {{
# #             background-image: url('{result_bg}');
# #             background-size: cover;
# #             background-position: center;
# #             height: 100vh;
# #             color: white;
# #         }}
# #         .title {{
# #             font-size: 48px;
# #             font-weight: bold;
# #             color: #228B22;
# #             text-align: center;
# #         }}
# #         .subtitle {{
# #             font-size: 20px;
# #             text-align: center;
# #             color: #333;
# #         }}
# #         .section {{
# #             background-color: rgba(255, 255, 255, 0.7);
# #             padding: 25px;
# #             border-radius: 12px;
# #             margin-bottom: 30px;
# #         }}
# #         .result-box {{
# #             background-color: rgba(230, 255, 230, 0.9);
# #             border: 2px solid #00cc66;
# #             padding: 20px;
# #             border-radius: 10px;
# #             font-size: 22px;
# #             font-weight: bold;
# #             color: #006600;
# #         }}
# #         .error-box {{
# #             background-color: rgba(255, 230, 230, 0.9);
# #             border: 2px solid #ff4d4d;
# #             padding: 20px;
# #             border-radius: 10px;
# #             font-size: 20px;
# #             font-weight: bold;
# #             color: #990000;
# #         }}
# #     </style>
# # """, unsafe_allow_html=True)

# # # ---------------- INPUT PAGE ----------------
# # if st.session_state.page == "input":
# #     st.markdown('<div class="input-page">', unsafe_allow_html=True)
# #     st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
# #     st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div><br>', unsafe_allow_html=True)

# #     with st.container():
# #         st.markdown('<div class="section">', unsafe_allow_html=True)
# #         st.subheader("🔢 Enter Parameters")

# #         col1, col2, col3 = st.columns(3)
# #         with col1:
# #             nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
# #             potassium = st.text_input('🥔 Potassium (0-100)', '50')
# #             rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
# #         with col2:
# #             phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
# #             ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
# #         with col3:
# #             temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
# #             humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

# #         st.markdown('</div>', unsafe_allow_html=True)

# #         if st.button("🌱 Get Crop Recommendation"):
# #             try:
# #                 # Convert and validate inputs
# #                 nitrogen = float(nitrogen)
# #                 phosphorus = float(phosphorus)
# #                 potassium = float(potassium)
# #                 temperature = float(temperature)
# #                 humidity = float(humidity)
# #                 ph = float(ph)
# #                 rainfall = float(rainfall)

# #                 errors = []
# #                 if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
# #                 if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
# #                 if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
# #                 if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
# #                 if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
# #                 if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
# #                 if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

# #                 if errors:
# #                     st.markdown('<div class="error-box">', unsafe_allow_html=True)
# #                     for err in errors:
# #                         st.markdown(f"- {err}")
# #                     st.markdown('</div>', unsafe_allow_html=True)
# #                 else:
# #                     input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
# #                     pred_dt = dt_model.predict(input_data)[0]
# #                     pred_knn = knn_model.predict(input_data)[0]
# #                     pred_svm = svm_model.predict(input_data)[0]
# #                     predictions = [pred_dt, pred_knn, pred_svm]
# #                     vote_counts = Counter(predictions)
# #                     sorted_votes = vote_counts.most_common()

# #                     # Custom logic
# #                     unique_preds = set(predictions)
# #                     if len(unique_preds) == 3:
# #                         final_crop = pred_svm  # Use SVM prediction if all three are different
# #                     else:
# #                         final_crop = sorted_votes[0][0]  # Majority vote

# #                     st.session_state.inputs = {
# #                         "Decision Tree": pred_dt,
# #                         "KNN": pred_knn,
# #                         "SVM": pred_svm,
# #                         "Votes": sorted_votes,
# #                         "Final": final_crop
# #                     }
# #                     st.session_state.page = "result"
# #                     st.rerun()

# #             except ValueError:
# #                 st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

# #     st.markdown('</div>', unsafe_allow_html=True)

# # # ---------------- RESULT PAGE ----------------
# # elif st.session_state.page == "result": 
# #     st.markdown('<div class="result-page">', unsafe_allow_html=True)
# #     st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)

# #     st.markdown('<div class="section">', unsafe_allow_html=True)
# #     st.subheader("📊 Model Predictions")
# #     st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
# #     st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
# #     st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
# #     st.markdown('</div>', unsafe_allow_html=True)

# #     st.markdown('<div class="section">', unsafe_allow_html=True)
# #     st.subheader("🧠 Crop Recommendation Preference Results")

# #     preds = {
# #         "SVM": st.session_state.inputs["SVM"],
# #         "KNN": st.session_state.inputs["KNN"],
# #         "Decision Tree": st.session_state.inputs["Decision Tree"]
# #     }

# #     # Create vote count dictionary
# #     vote_count = {}
# #     for model in preds:
# #         crop = preds[model]
# #         vote_count[crop] = vote_count.get(crop, 0) + 1

# #     unique_preds = list(set(preds.values()))

# #     if len(unique_preds) == 3:
# #         # All different predictions
# #         svm_crop = preds["SVM"]
# #         knn_crop = preds["KNN"]
# #         dt_crop = preds["Decision Tree"]
        
# #         st.markdown(f"- Preference 1: **{svm_crop}** ({vote_count[svm_crop]} vote)")
# #         st.markdown(f"- Preference 2: **{knn_crop}** ({vote_count[knn_crop]} vote)")
# #         st.markdown(f"- Preference 3: **{dt_crop}** ({vote_count[dt_crop]} vote)")

# #         final_crop = svm_crop  # SVM crop chosen as final
# #     else:
# #         # Use sorted votes (assumed to be in st.session_state.inputs["Votes"])
# #         for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
# #             st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
# #         final_crop = st.session_state.inputs["Final"]

# #     st.markdown('</div>', unsafe_allow_html=True)

# #     st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {final_crop}</div>', unsafe_allow_html=True)

# #     if st.button("🔁 Go Back"):
# #         st.session_state.page = "input"
# #         st.rerun()

# #     st.markdown('</div>', unsafe_allow_html=True)


import streamlit as st
import joblib
from collections import Counter

# Load models
dt_model = joblib.load('dt_model.pkl')
knn_model = joblib.load('knn_model.pkl')
svm_model = joblib.load('svm_model.pkl')

# Page config
st.set_page_config(page_title="Crop Advisor🌾", page_icon="🌾", layout="wide")

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "input"

if "inputs" not in st.session_state:
    st.session_state.inputs = {}

# Background images
input_bg = "https://static.wixstatic.com/media/10f716_fc6c3ec2749c4baba377c56aaba0baef~mv2.jpg"
result_bg = "https://images.unsplash.com/photo-1596753365498-2d23bbfcbc24?w=500&auto=format&fit=crop&q=60"

# CSS
st.markdown(f"""
    <style>
        .input-page {{
            background-image: url('{input_bg}');
            background-size: cover;
            background-position: center;
            height: 100vh;
            color: white;
        }}
        .result-page {{
            background-image: url('{result_bg}');
            background-size: cover;
            background-position: center;
            height: 100vh;
            color: white;
        }}
        .title {{
            font-size: 42px;
            font-weight: bold;
            color: #228B22;
            text-align: center;
            margin-bottom: 5px;
        }}
        .subtitle {{
            font-size: 18px;
            text-align: center;
            color: #333;
            margin-bottom: 10px;
        }}
        .section {{
            background-color: rgba(255, 255, 255, 0.7);
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 20px;
        }}
        .result-box {{
            background-color: rgba(230, 255, 230, 0.9);
            border: 2px solid #00cc66;
            padding: 20px;
            border-radius: 10px;
            font-size: 22px;
            font-weight: bold;
            color: #006600;
        }}
        .error-box {{
            background-color: rgba(255, 230, 230, 0.9);
            border: 2px solid #ff4d4d;
            padding: 20px;
            border-radius: 10px;
            font-size: 20px;
            font-weight: bold;
            color: #990000;
        }}
    </style>
""", unsafe_allow_html=True)

# ---------------- INPUT PAGE ----------------
if st.session_state.page == "input":
    st.markdown('<div class="input-page">', unsafe_allow_html=True)
    st.markdown('<div class="title">🌾 Crop Recommendation System</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Created by <b>Team 7</b>. Enter the required soil and environmental parameters below.</div>', unsafe_allow_html=True)

    with st.container():
        st.markdown('<div class="section">', unsafe_allow_html=True)
        st.subheader("🔢 Enter Parameters")

        col1, col2, col3 = st.columns(3)
        with col1:
            nitrogen = st.text_input('🌿 Nitrogen (0-100)', '50')
            potassium = st.text_input('🥔 Potassium (0-100)', '50')
            rainfall = st.text_input('🌧️ Rainfall (0.0-500.0 mm)', '100.0')
        with col2:
            phosphorus = st.text_input('🪴 Phosphorus (0-100)', '50')
            ph = st.text_input('🧪 pH (0.0-14.0)', '7.0')
        with col3:
            temperature = st.text_input('🌡️ Temperature (0.0-50.0)', '25.0')
            humidity = st.text_input('💧 Humidity (0.0-100.0)', '50.0')

        st.markdown('</div>', unsafe_allow_html=True)

        if st.button("🌱 Get Crop Recommendation"):
            try:
                # Convert and validate inputs
                nitrogen = float(nitrogen)
                phosphorus = float(phosphorus)
                potassium = float(potassium)
                temperature = float(temperature)
                humidity = float(humidity)
                ph = float(ph)
                rainfall = float(rainfall)

                errors = []
                if not (0 <= nitrogen <= 100): errors.append("🌿 Nitrogen must be between 0 and 100.")
                if not (0 <= phosphorus <= 100): errors.append("🪴 Phosphorus must be between 0 and 100.")
                if not (0 <= potassium <= 100): errors.append("🥔 Potassium must be between 0 and 100.")
                if not (0 <= temperature <= 50): errors.append("🌡️ Temperature must be between 0 and 50.")
                if not (0 <= humidity <= 100): errors.append("💧 Humidity must be between 0 and 100.")
                if not (0 <= ph <= 14): errors.append("🧪 pH must be between 0 and 14.")
                if not (0 <= rainfall <= 500): errors.append("🌧️ Rainfall must be between 0 and 500.")

                if errors:
                    st.markdown('<div class="error-box">', unsafe_allow_html=True)
                    for err in errors:
                        st.markdown(f"- {err}")
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    input_data = [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]]
                    pred_dt = dt_model.predict(input_data)[0]
                    pred_knn = knn_model.predict(input_data)[0]
                    pred_svm = svm_model.predict(input_data)[0]
                    predictions = [pred_dt, pred_knn, pred_svm]
                    vote_counts = Counter(predictions)
                    sorted_votes = vote_counts.most_common()

                    unique_preds = set(predictions)
                    if len(unique_preds) == 3:
                        final_crop = pred_svm
                    else:
                        final_crop = sorted_votes[0][0]

                    st.session_state.inputs = {
                        "Decision Tree": pred_dt,
                        "KNN": pred_knn,
                        "SVM": pred_svm,
                        "Votes": sorted_votes,
                        "Final": final_crop
                    }
                    st.session_state.page = "result"
                    st.rerun()

            except ValueError:
                st.markdown('<div class="error-box">❌ Please enter valid numerical values for all fields.</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- RESULT PAGE ----------------
elif st.session_state.page == "result": 
    st.markdown('<div class="result-page">', unsafe_allow_html=True)
    st.markdown('<div class="title">🌾 Crop Recommendation Result</div>', unsafe_allow_html=True)

    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.subheader("📊 Model Predictions")
    st.write(f"**SVM Prediction:** {st.session_state.inputs['SVM']}")
    st.write(f"**KNN Prediction:** {st.session_state.inputs['KNN']}")
    st.write(f"**Decision Tree Prediction:** {st.session_state.inputs['Decision Tree']}")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="section">', unsafe_allow_html=True)
    st.subheader("🧠 Crop Recommendation Preference Results")

    preds = {
        "SVM": st.session_state.inputs["SVM"],
        "KNN": st.session_state.inputs["KNN"],
        "Decision Tree": st.session_state.inputs["Decision Tree"]
    }

    vote_count = {}
    for model in preds:
        crop = preds[model]
        vote_count[crop] = vote_count.get(crop, 0) + 1

    unique_preds = list(set(preds.values()))

    if len(unique_preds) == 3:
        svm_crop = preds["SVM"]
        knn_crop = preds["KNN"]
        dt_crop = preds["Decision Tree"]
        st.markdown(f"- Preference 1: **{svm_crop}** ({vote_count[svm_crop]} vote)")
        st.markdown(f"- Preference 2: **{knn_crop}** ({vote_count[knn_crop]} vote)")
        st.markdown(f"- Preference 3: **{dt_crop}** ({vote_count[dt_crop]} vote)")
        final_crop = svm_crop
    else:
        for idx, (crop, votes) in enumerate(st.session_state.inputs["Votes"]):
            st.markdown(f"- Preference {idx+1}: **{crop}** ({votes} votes)")
        final_crop = st.session_state.inputs["Final"]

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(f'<div class="result-box">✅ Final Recommended Crop: {final_crop}</div>', unsafe_allow_html=True)

    if st.button("🔁 Go Back"):
        st.session_state.page = "input"
        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
