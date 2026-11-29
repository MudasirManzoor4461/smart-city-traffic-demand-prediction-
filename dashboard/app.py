# from ui_style import inject_modern_css
# import streamlit as st
# import requests
# import pandas as pd
# import plotly.express as px
# import json

# # ==========================================
# # PAGE CONFIGURATION
# # ==========================================

# st.set_page_config(
#     page_title="Smart City Traffic Intelligence",
#     page_icon="🚕",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# API_URL = "http://127.0.0.1:8000"


# # ==========================================
# # SESSION STATE
# # ==========================================

# if "dashboard_theme" not in st.session_state:
#     st.session_state.dashboard_theme = "Light"

# if "ai_enabled" not in st.session_state:
#     st.session_state.ai_enabled = False

# if "ai_chat_history" not in st.session_state:
#     st.session_state.ai_chat_history = []


# # ==========================================
# # THEME SETTINGS
# # ==========================================

# theme = st.session_state.dashboard_theme

# if theme == "Dark":

#     BG = "#0B1120"
#     SIDEBAR = "#111827"
#     CARD = "#172235"
#     TEXT = "#F1F5F9"
#     MUTED = "#94A3B8"
#     BORDER = "#263449"
#     ACCENT = "#38BDF8"
#     INPUT_BG = "#172235"
#     CHART_TEMPLATE = "plotly_dark"

# else:

#     BG = "#F5F7FB"
#     SIDEBAR = "#FFFFFF"
#     CARD = "#FFFFFF"
#     TEXT = "#172033"
#     MUTED = "#64748B"
#     BORDER = "#E7EBF2"
#     ACCENT = "#2563EB"
#     INPUT_BG = "#FFFFFF"
#     CHART_TEMPLATE = "plotly_white"


# # ==========================================
# # CUSTOM CSS - COMPLETE LIGHT / DARK THEME
# # ==========================================

# st.markdown(
#     f"""
#     <style>
#     :root {{
#         --bg: {BG};
#         --sidebar: {SIDEBAR};
#         --card: {CARD};
#         --text: {TEXT};
#         --muted: {MUTED};
#         --border: {BORDER};
#         --accent: {ACCENT};
#         --input-bg: {INPUT_BG};
#     }}

#     /* App background and page width */
#     .stApp {{
#         background: var(--bg);
#         color: var(--text);
#     }}
#     [data-testid="stHeader"] {{
#         background: transparent;
#     }}
#     .main .block-container {{
#         max-width: 1500px;
#         padding-top: 1.6rem;
#         padding-bottom: 2.5rem;
#     }}

#     /* Global typography */
#     html, body, [class*="css"], .stApp,
#     .stApp p, .stApp label, .stApp li,
#     .stApp span, .stApp div {{
#         color: var(--text);
#     }}
#     h1, h2, h3, h4, h5, h6,
#     [data-testid="stMarkdownContainer"] h1,
#     [data-testid="stMarkdownContainer"] h2,
#     [data-testid="stMarkdownContainer"] h3 {{
#         color: var(--text) !important;
#         font-weight: 750 !important;
#         letter-spacing: -0.35px;
#     }}
#     .stCaption, [data-testid="stCaptionContainer"],
#     [data-testid="stCaptionContainer"] p,
#     .section-caption {{
#         color: var(--muted) !important;
#     }}

#     /* Sidebar */
#     section[data-testid="stSidebar"] {{
#         background: var(--sidebar);
#         border-right: 1px solid var(--border);
#     }}
#     section[data-testid="stSidebar"] > div {{
#         background: var(--sidebar);
#     }}
#     section[data-testid="stSidebar"] * {{
#         color: var(--text);
#     }}
#     section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
#         color: var(--muted);
#     }}
#     section[data-testid="stSidebar"] [data-testid="stRadio"] label {{
#         border-radius: 9px;
#         padding: 5px 8px;
#     }}

#     /* Hero banner */
#     .hero {{
#         position: relative;
#         overflow: hidden;
#         background: linear-gradient(125deg, {CARD} 0%, {BG} 100%);
#         border: 1px solid var(--border);
#         border-radius: 20px;
#         padding: 28px 32px;
#         margin-bottom: 22px;
#         box-shadow: 0 8px 28px rgba(15, 23, 42, 0.07);
#     }}
#     .hero:after {{
#         content: "";
#         position: absolute;
#         width: 190px;
#         height: 190px;
#         right: -55px;
#         top: -75px;
#         border-radius: 50%;
#         background: {ACCENT};
#         opacity: 0.10;
#     }}
#     .hero-title {{
#         font-size: clamp(23px, 3vw, 32px);
#         line-height: 1.25;
#         font-weight: 850;
#         color: var(--text) !important;
#         margin-bottom: 8px;
#     }}
#     .hero-subtitle {{
#         font-size: 14px;
#         line-height: 1.7;
#         color: var(--muted) !important;
#     }}
#     .section-caption {{
#         font-size: 13px;
#         margin-top: -8px;
#         margin-bottom: 18px;
#         line-height: 1.6;
#     }}

#     /* Metric cards */
#     div[data-testid="stMetric"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 16px;
#         padding: 18px 20px;
#         box-shadow: 0 5px 18px rgba(15, 23, 42, 0.055);
#         min-height: 112px;
#     }}
#     div[data-testid="stMetricLabel"],
#     div[data-testid="stMetricLabel"] * {{
#         color: var(--muted) !important;
#         font-size: 13px;
#     }}
#     div[data-testid="stMetricValue"],
#     div[data-testid="stMetricValue"] * {{
#         color: var(--text) !important;
#         font-weight: 800 !important;
#     }}
#     div[data-testid="stMetricDelta"] {{
#         font-weight: 650;
#     }}

#     /* Cards and bordered containers */
#     div[data-testid="stVerticalBlockBorderWrapper"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 16px;
#     }}
#     div[data-testid="stExpander"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 12px;
#     }}

#     /* Buttons */
#     .stButton > button,
#     .stDownloadButton > button {{
#         min-height: 42px;
#         border-radius: 10px;
#         border: 1px solid var(--border);
#         background: var(--card);
#         color: var(--text) !important;
#         font-weight: 650;
#         transition: all .18s ease;
#     }}
#     .stButton > button:hover,
#     .stDownloadButton > button:hover {{
#         border-color: var(--accent);
#         color: var(--accent) !important;
#         transform: translateY(-1px);
#     }}
#     .stButton > button[kind="primary"] {{
#         background: {ACCENT};
#         border-color: {ACCENT};
#         color: #FFFFFF !important;
#     }}
#     .stButton > button[kind="primary"]:hover {{
#         background: {ACCENT};
#         border-color: {ACCENT};
#         color: #FFFFFF !important;
#         filter: brightness(1.08);
#     }}

#     /* Text, number, select and date inputs */
#     .stTextInput input,
#     .stNumberInput input,
#     .stTextArea textarea,
#     .stDateInput input,
#     .stTimeInput input {{
#         background: var(--input-bg) !important;
#         color: var(--text) !important;
#         border: 1px solid var(--border) !important;
#         border-radius: 10px !important;
#         caret-color: var(--accent);
#     }}
#     div[data-baseweb="select"] > div {{
#         background: var(--input-bg) !important;
#         border-color: var(--border) !important;
#         border-radius: 10px !important;
#     }}
#     div[data-baseweb="select"] * {{
#         color: var(--text) !important;
#     }}
#     [data-baseweb="popover"],
#     [data-baseweb="menu"],
#     [role="listbox"] {{
#         background: var(--card) !important;
#         border: 1px solid var(--border) !important;
#     }}
#     [role="option"] {{
#         background: var(--card) !important;
#         color: var(--text) !important;
#     }}
#     [role="option"]:hover {{
#         background: {BG} !important;
#     }}
#     input::placeholder, textarea::placeholder {{
#         color: var(--muted) !important;
#         opacity: 1;
#     }}

#     /* Checkbox, radio and slider labels */
#     [data-testid="stCheckbox"] label,
#     [data-testid="stRadio"] label,
#     [data-testid="stSlider"] label {{
#         color: var(--text) !important;
#     }}
#     [data-testid="stSlider"] [role="slider"] {{
#         border-color: var(--accent);
#     }}

#     /* Tables */
#     div[data-testid="stDataFrame"],
#     div[data-testid="stTable"] {{
#         border: 1px solid var(--border);
#         border-radius: 12px;
#         overflow: hidden;
#     }}

#     /* Chat interface */
#     [data-testid="stChatMessage"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 15px;
#         padding: 13px 15px;
#         margin-bottom: 10px;
#     }}
#     [data-testid="stChatMessage"] p,
#     [data-testid="stChatMessage"] li {{
#         color: var(--text) !important;
#         line-height: 1.65;
#     }}
#     [data-testid="stChatInput"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 14px;
#     }}
#     [data-testid="stChatInput"] textarea {{
#         color: var(--text) !important;
#     }}

#     /* Alerts and status */
#     [data-testid="stAlert"] {{
#         border-radius: 12px;
#     }}
#     .status-pill {{
#         display: inline-block;
#         background: {CARD};
#         border: 1px solid {BORDER};
#         color: {ACCENT} !important;
#         border-radius: 30px;
#         padding: 7px 13px;
#         font-size: 12px;
#         font-weight: 750;
#     }}
#     .info-card {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 16px;
#         padding: 20px;
#         margin-bottom: 15px;
#     }}

#     /* Dividers and charts */
#     hr {{
#         border-color: var(--border) !important;
#     }}
#     [data-testid="stPlotlyChart"] {{
#         background: var(--card);
#         border: 1px solid var(--border);
#         border-radius: 15px;
#         padding: 8px;
#     }}

#     /* Footer */
#     footer {{
#         visibility: hidden;
#     }}

#     @media (max-width: 768px) {{
#         .main .block-container {{
#             padding: 1rem 1rem 2rem;
#         }}
#         .hero {{
#             padding: 22px 20px;
#         }}
#     }}
#     </style>
#     """,
#     unsafe_allow_html=True
# )


# # ==========================================
# # Additional contrast fixes for Streamlit's current widget DOM.
# st.markdown(
#     """
#     <style>

# /* Strong theme-aware overrides: target actual Streamlit text/widget elements.
#    Avoid setting color on every div/span, which can hide nested widget text. */
# .stApp, .stApp [data-testid="stAppViewContainer"] {
#     background-color: var(--bg) !important;
# }
# .stApp [data-testid="stMarkdownContainer"],
# .stApp [data-testid="stMarkdownContainer"] p,
# .stApp [data-testid="stMarkdownContainer"] li,
# .stApp [data-testid="stMarkdownContainer"] blockquote,
# .stApp [data-testid="stText"],
# .stApp [data-testid="stCaptionContainer"],
# .stApp [data-testid="stCaptionContainer"] p,
# .stApp label,
# .stApp legend,
# .stApp [data-testid="stWidgetLabel"] p,
# .stApp [data-testid="stWidgetLabel"] label {
#     color: var(--text) !important;
# }
# .stApp [data-testid="stCaptionContainer"],
# .stApp [data-testid="stCaptionContainer"] p,
# .stApp .section-caption {
#     color: var(--muted) !important;
# }
# .stApp input,
# .stApp textarea,
# .stApp [data-baseweb="input"] input,
# .stApp [data-baseweb="textarea"] textarea {
#     background: var(--input-bg) !important;
#     color: var(--text) !important;
#     -webkit-text-fill-color: var(--text) !important;
#     caret-color: var(--accent) !important;
# }
# .stApp input::placeholder,
# .stApp textarea::placeholder {
#     color: var(--muted) !important;
#     -webkit-text-fill-color: var(--muted) !important;
#     opacity: 1 !important;
# }
# .stApp [data-testid="stChatMessage"] {
#     background: var(--card) !important;
#     border: 1px solid var(--border) !important;
#     border-radius: 14px !important;
# }
# .stApp [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
# .stApp [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] * {
#     color: var(--text) !important;
# }
# .stApp [data-testid="stChatInput"] > div,
# .stApp [data-testid="stChatInput"] textarea {
#     background: var(--input-bg) !important;
#     color: var(--text) !important;
#     -webkit-text-fill-color: var(--text) !important;
# }
# .stApp [data-testid="stDataFrame"],
# .stApp [data-testid="stTable"] {
#     color: var(--text) !important;
# }
# .stApp [data-testid="stExpander"],
# .stApp [data-testid="stVerticalBlockBorderWrapper"] {
#     background: var(--card) !important;
#     border-color: var(--border) !important;
# }
# .stApp [data-testid="stAlert"] p,
# .stApp [data-testid="stAlert"] div {
#     color: var(--text) !important;
# }
# .stApp [data-baseweb="select"] *,
# .stApp [role="option"],
# .stApp [role="listbox"] {
#     color: var(--text) !important;
# }
# .stApp button {
#     color: var(--text);
# }
# .stApp button[kind="primary"] {
#     color: #FFFFFF !important;
# }

#     </style>
#     """,
#     unsafe_allow_html=True
# )


# # API HELPERS
# # ==========================================

# def get_api_data(endpoint, params=None):

#     try:

#         response = requests.get(
#             f"{API_URL}{endpoint}",
#             params=params,
#             timeout=30
#         )

#         response.raise_for_status()
#         return response.json()

#     except requests.exceptions.RequestException as error:

#         st.error(f"API Connection Error: {error}")
#         return None

#     except ValueError:

#         st.error("API returned an invalid JSON response.")
#         return None


# def post_api_data(endpoint, payload):

#     try:

#         response = requests.post(
#             f"{API_URL}{endpoint}",
#             json=payload,
#             timeout=190
#         )

#         response.raise_for_status()
#         return response.json()

#     except requests.exceptions.HTTPError:

#         try:

#             error_data = response.json()

#             error_message = error_data.get(
#                 "detail",
#                 "AI request failed."
#             )

#         except ValueError:

#             error_message = response.text

#         st.error(f"AI API Error: {error_message}")
#         return None

#     except requests.exceptions.Timeout:

#         st.error(
#             "AI response timed out. Please try again."
#         )
#         return None

#     except requests.exceptions.ConnectionError:

#         st.error(
#             "Cannot connect to backend. "
#             "Please make sure FastAPI is running."
#         )
#         return None

#     except requests.exceptions.RequestException as error:

#         st.error(f"Request Error: {error}")
#         return None


# # ==========================================
# # GENERAL DATA HELPERS
# # ==========================================

# def find_value(data, key, default=None):

#     if isinstance(data, dict):

#         if key in data:
#             return data[key]

#         for value in data.values():

#             result = find_value(value, key, default)

#             if result is not default:
#                 return result

#     elif isinstance(data, list):

#         for item in data:

#             result = find_value(item, key, default)

#             if result is not default:
#                 return result

#     return default


# def get_records(data):

#     if data is None:
#         return pd.DataFrame()

#     if isinstance(data, str):

#         try:
#             data = json.loads(data)

#         except (ValueError, TypeError):
#             return pd.DataFrame()

#     if isinstance(data, list):
#         return pd.DataFrame(data)

#     if isinstance(data, dict):

#         possible_keys = [
#             "returned_records",
#             "records",
#             "history",
#             "data",
#             "results",
#             "historical_records"
#         ]

#         for key in possible_keys:

#             if key in data:
#                 return get_records(data[key])

#         if "pickup_demand" in data:
#             return pd.DataFrame([data])

#     return pd.DataFrame()


# def get_borough_dataframe(api_data):

#     if not isinstance(api_data, dict):
#         return pd.DataFrame()

#     borough_records = api_data.get(
#         "borough_summary",
#         []
#     )

#     if isinstance(borough_records, dict):
#         borough_records = list(borough_records.values())

#     if not isinstance(borough_records, list):
#         return pd.DataFrame()

#     df = pd.DataFrame(borough_records)

#     df.columns = df.columns.str.strip().str.lower()

#     return df


# def get_metric(data, possible_keys, default=0):

#     for key in possible_keys:

#         value = find_value(data, key)

#         if value is not None:
#             return value

#     return default


# # ==========================================
# # PLOTLY THEME
# # ==========================================

# def apply_chart_theme(fig):

#     fig.update_layout(
#         template=CHART_TEMPLATE,
#         paper_bgcolor=CARD,
#         plot_bgcolor=CARD,
#         font=dict(
#             color=TEXT,
#             family="Arial"
#         ),
#         title_font=dict(
#             size=18,
#             color=TEXT
#         ),
#         margin=dict(
#             l=20,
#             r=20,
#             t=65,
#             b=25
#         ),
#         legend_title_text=""
#     )

#     return fig


# # ==========================================
# # SIDEBAR
# # ==========================================

# with st.sidebar:

#     st.markdown("## 🚕 Smart City")

#     st.caption("Urban Mobility Intelligence")

#     st.divider()

#     st.markdown("### Appearance")

#     selected_theme = st.selectbox(
#         "Dashboard Theme",
#         ["Light", "Dark"],
#         index=0 if theme == "Light" else 1,
#         key="theme_selector"
#     )

#     if selected_theme != st.session_state.dashboard_theme:

#         st.session_state.dashboard_theme = selected_theme
#         st.rerun()

#     st.divider()

#     st.markdown("### Navigation")

#     page = st.radio(
#         "Select Dashboard Section",
#         [
#             "Overview",
#             "Zone Predictions",
#             "Top Demand Zones",
#             "Borough Analysis",
#             "Zone History",
#             "Prediction Comparison",
#             "AI Chatbot"
#         ],
#         label_visibility="collapsed"
#     )

#     st.divider()

#     st.markdown("### Technology")

#     st.caption("🧠 HistGradientBoosting ML Model")
#     st.caption("⚡ FastAPI Backend")
#     st.caption("🐍 Python & Streamlit")

#     st.divider()

#     st.markdown("### Local AI")

#     if st.session_state.ai_enabled:

#         st.success("AI Assistant: Active")

#     else:

#         st.info("AI Assistant: Inactive")

#     st.caption(
#         "Qwen 2.5 1.5B | Ollama"
#     )

#     st.divider()

#     st.caption(
#         "NYC Yellow Taxi Dataset\n\n"
#         "January – September 2026"
#     )



# # ==========================================
# # API CONNECTION STATUS
# # ==========================================

# health_data = get_api_data("/")

# if health_data:

#     st.markdown(
#         '<span class="status-pill">● Backend Connected</span>',
#         unsafe_allow_html=True
#     )

# else:

#     st.error(
#         "Backend API is not responding. "
#         "Please start FastAPI first."
#     )

#     st.stop()


# # ==========================================
# # OVERVIEW
# # ==========================================

# if page == "Overview":

#     st.header("Citywide Demand Overview")

#     st.markdown(
#         '<div class="section-caption">'
#         'A quick summary of predicted taxi pickup demand across NYC.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     stats_response = get_api_data("/demand-statistics")

#     borough_data = get_api_data("/borough-summary")

#     if stats_response:

#         stats = stats_response.get(
#             "demand_statistics",
#             {}
#         )

#         if stats:

#             col1, col2, col3, col4 = st.columns(4)

#             col1.metric(
#                 "Total Zones",
#                 f"{stats.get('total_zones', 0):,}"
#             )

#             col2.metric(
#                 "Predicted Pickups",
#                 f"{stats.get('total_predicted_pickups', 0):,}"
#             )

#             col3.metric(
#                 "Average Demand",
#                 stats.get('average_demand_per_zone', 0)
#             )

#             col4.metric(
#                 "Median Demand",
#                 stats.get('median_demand', 0)
#             )

#             st.divider()

#             st.subheader("Demand Highlights")

#             col1, col2 = st.columns(2)

#             with col1:

#                 st.metric(
#                     stats.get(
#                         "highest_demand_zone",
#                         "Highest Demand Zone"
#                     ),
#                     stats.get("highest_demand", 0),
#                     help="Zone with the highest predicted pickup demand."
#                 )

#             with col2:

#                 st.metric(
#                     stats.get(
#                         "lowest_demand_zone",
#                         "Lowest Demand Zone"
#                     ),
#                     stats.get("lowest_demand", 0)
#                 )

#             st.info(
#                 f"Prediction Time: "
#                 f"{stats.get('prediction_time', 'N/A')}"
#             )

#         else:

#             st.warning(
#                 "Demand statistics were not found in API response."
#             )

#     if borough_data:

#         st.divider()

#         st.subheader("Borough-Wise Demand Distribution")

#         borough_df = get_borough_dataframe(borough_data)

#         if not borough_df.empty:

#             required_columns = [
#                 "borough",
#                 "total_predicted_pickups"
#             ]

#             if all(
#                 col in borough_df.columns
#                 for col in required_columns
#             ):

#                 fig = px.bar(
#                     borough_df,
#                     x="borough",
#                     y="total_predicted_pickups",
#                     color="borough",
#                     title="Predicted Taxi Pickups by Borough",
#                     labels={
#                         "borough": "Borough",
#                         "total_predicted_pickups": "Predicted Pickups"
#                     },
#                     text="total_predicted_pickups"
#                 )

#                 fig = apply_chart_theme(fig)

#                 st.plotly_chart(
#                     fig,
#                     width="stretch"
#                 )

#                 st.dataframe(
#                     borough_df,
#                     width="stretch",
#                     hide_index=True
#                 )

#             else:

#                 st.warning(
#                     "Required borough columns are missing. "
#                     f"Available columns: {list(borough_df.columns)}"
#                 )

#         else:

#             st.warning("No borough data available.")


# # ==========================================
# # ZONE PREDICTIONS
# # ==========================================

# elif page == "Zone Predictions":

#     st.header("Individual Zone Demand Prediction")

#     st.markdown(
#         '<div class="section-caption">'
#         'Generate an hourly taxi pickup demand prediction for a selected zone.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     zone_id = st.number_input(
#         "Enter Taxi Zone ID",
#         min_value=1,
#         max_value=265,
#         value=237,
#         step=1
#     )

#     if st.button(
#         "⚡ Generate Prediction",
#         type="primary"
#     ):

#         prediction = get_api_data(
#             f"/predict/{int(zone_id)}"
#         )

#         if prediction:

#             zone_info = prediction.get(
#                 "zone_information",
#                 {}
#             )

#             predicted_demand = find_value(
#                 prediction,
#                 "predicted_demand"
#             )

#             raw_prediction = find_value(
#                 prediction,
#                 "raw_prediction"
#             )

#             prediction_time = find_value(
#                 prediction,
#                 "prediction_time",
#                 "N/A"
#             )

#             zone_name = zone_info.get(
#                 "zone_name",
#                 find_value(
#                     prediction,
#                     "zone_name",
#                     "Unknown Zone"
#                 )
#             )

#             borough = zone_info.get(
#                 "borough",
#                 find_value(
#                     prediction,
#                     "borough",
#                     "Unknown"
#                 )
#             )

#             if predicted_demand is None:

#                 st.error(
#                     "Prediction value was not found in API response."
#                 )

#                 st.json(prediction)

#             else:

#                 st.success("Prediction Generated Successfully")

#                 col1, col2, col3 = st.columns(3)

#                 col1.metric(
#                     "Zone Name",
#                     zone_name
#                 )

#                 col2.metric(
#                     "Predicted Pickups",
#                     predicted_demand
#                 )

#                 col3.metric(
#                     "Borough",
#                     borough
#                 )

#                 st.write(
#                     "**Prediction Time:**",
#                     prediction_time
#                 )

#                 if raw_prediction is not None:

#                     st.write(
#                         "**Raw Model Prediction:**",
#                         raw_prediction
#                     )


# # ==========================================
# # TOP DEMAND ZONES
# # ==========================================

# elif page == "Top Demand Zones":

#     st.header("Top Taxi Demand Zones")

#     st.markdown(
#         '<div class="section-caption">'
#         'Explore the zones with the highest predicted pickup demand.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     limit = st.slider(
#         "Select Number of Top Zones",
#         min_value=5,
#         max_value=50,
#         value=10
#     )

#     top_data = get_api_data(
#         "/top-zones",
#         params={"limit": limit}
#     )

#     if top_data:

#         top_records = top_data.get(
#             "top_zones",
#             []
#         )

#         top_df = pd.DataFrame(top_records)

#         if not top_df.empty:

#             top_df.columns = (
#                 top_df.columns.str.strip().str.lower()
#             )

#             st.metric(
#                 "Zones Displayed",
#                 top_data.get(
#                     "returned_zones",
#                     len(top_df)
#                 )
#             )

#             required_columns = [
#                 "predicted_demand",
#                 "zone_name"
#             ]

#             if all(
#                 col in top_df.columns
#                 for col in required_columns
#             ):

#                 fig = px.bar(
#                     top_df,
#                     x="predicted_demand",
#                     y="zone_name",
#                     orientation="h",
#                     color="predicted_demand",
#                     title=f"Top {limit} Zones by Predicted Demand",
#                     labels={
#                         "predicted_demand": "Predicted Pickups",
#                         "zone_name": "Taxi Zone"
#                     }
#                 )

#                 fig.update_layout(
#                     yaxis={
#                         "categoryorder": "total ascending"
#                     }
#                 )

#                 fig = apply_chart_theme(fig)

#                 st.plotly_chart(
#                     fig,
#                     width="stretch"
#                 )

#             st.subheader("Zone Records")

#             st.dataframe(
#                 top_df,
#                 width="stretch",
#                 hide_index=True
#             )

#         else:

#             st.warning("No top zone records were returned.")


# # ==========================================
# # BOROUGH ANALYSIS
# # ==========================================

# elif page == "Borough Analysis":

#     st.header("Borough-Wise Demand Analysis")

#     st.markdown(
#         '<div class="section-caption">'
#         'Compare pickup demand distribution and average demand across NYC boroughs.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     borough_data = get_api_data("/borough-summary")

#     if borough_data:

#         borough_df = get_borough_dataframe(borough_data)

#         if not borough_df.empty:

#             required_columns = [
#                 "borough",
#                 "total_predicted_pickups",
#                 "average_pickups_per_zone"
#             ]

#             if all(
#                 col in borough_df.columns
#                 for col in required_columns
#             ):

#                 col1, col2 = st.columns(2)

#                 with col1:

#                     fig = px.pie(
#                         borough_df,
#                         names="borough",
#                         values="total_predicted_pickups",
#                         title="Pickup Demand Share by Borough",
#                         hole=0.4
#                     )

#                     fig = apply_chart_theme(fig)

#                     st.plotly_chart(
#                         fig,
#                         width="stretch"
#                     )

#                 with col2:

#                     fig = px.bar(
#                         borough_df,
#                         x="borough",
#                         y="average_pickups_per_zone",
#                         color="borough",
#                         title="Average Demand per Zone",
#                         labels={
#                             "borough": "Borough",
#                             "average_pickups_per_zone": "Average Pickups per Zone"
#                         }
#                     )

#                     fig = apply_chart_theme(fig)

#                     st.plotly_chart(
#                         fig,
#                         width="stretch"
#                     )

#                 st.subheader("Borough Statistics")

#                 st.dataframe(
#                     borough_df,
#                     width="stretch",
#                     hide_index=True
#                 )

#             else:

#                 st.error(
#                     "Required borough columns are missing. "
#                     f"Available columns: {list(borough_df.columns)}"
#                 )

#         else:

#             st.warning("No borough analysis data available.")


# # ==========================================
# # ZONE HISTORY
# # ==========================================

# elif page == "Zone History":

#     st.header("Historical Zone Demand")

#     st.markdown(
#         '<div class="section-caption">'
#         'Analyze historical hourly taxi pickup activity for a selected zone.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     col1, col2 = st.columns(2)

#     with col1:

#         zone_id = st.number_input(
#             "Zone ID",
#             min_value=1,
#             max_value=265,
#             value=237,
#             step=1
#         )

#     with col2:

#         record_limit = st.selectbox(
#             "Number of Recent Hours",
#             [24, 48, 72, 168],
#             index=0
#         )

#     if st.button(
#         "📊 Load Zone History",
#         type="primary"
#     ):

#         history = get_api_data(
#             f"/zone-history/{int(zone_id)}",
#             params={"limit": record_limit}
#         )

#         if history:

#             zone_info = history.get(
#                 "zone_information",
#                 {}
#             )

#             historical_stats = history.get(
#                 "historical_statistics",
#                 {}
#             )

#             zone_name = zone_info.get(
#                 "zone_name",
#                 "Unknown Zone"
#             )

#             borough = zone_info.get(
#                 "borough",
#                 "Unknown"
#             )

#             st.subheader(
#                 f"{zone_name} — {borough}"
#             )

#             total_pickups = get_metric(
#                 historical_stats,
#                 [
#                     "total_historical_pickups",
#                     "total_pickups"
#                 ]
#             )

#             total_records = get_metric(
#                 historical_stats,
#                 ["total_records"]
#             )

#             average_demand = get_metric(
#                 historical_stats,
#                 ["average_hourly_demand"]
#             )

#             col1, col2, col3 = st.columns(3)

#             col1.metric(
#                 "Total Historical Pickups",
#                 f"{total_pickups:,}"
#             )

#             col2.metric(
#                 "Historical Records",
#                 f"{total_records:,}"
#             )

#             col3.metric(
#                 "Average Hourly Demand",
#                 average_demand
#             )

#             records_data = history.get(
#                 "historical_demand",
#                 []
#             )

#             records_df = get_records(records_data)

#             if records_df.empty:

#                 records_df = get_records(history)

#             if not records_df.empty:

#                 records_df.columns = (
#                     records_df.columns.str.strip().str.lower()
#                 )

#                 if "pickup_hour" not in records_df.columns:

#                     for column in [
#                         "timestamp",
#                         "datetime",
#                         "pickup_datetime"
#                     ]:

#                         if column in records_df.columns:

#                             records_df = records_df.rename(
#                                 columns={
#                                     column: "pickup_hour"
#                                 }
#                             )

#                             break

#                 if "pickup_hour" in records_df.columns:

#                     records_df["pickup_hour"] = pd.to_datetime(
#                         records_df["pickup_hour"],
#                         errors="coerce"
#                     )

#                 if "pickup_demand" not in records_df.columns:

#                     for column in [
#                         "total_pickups",
#                         "demand",
#                         "pickups"
#                     ]:

#                         if column in records_df.columns:

#                             records_df = records_df.rename(
#                                 columns={
#                                     column: "pickup_demand"
#                                 }
#                             )

#                             break

#                 if (
#                     "pickup_hour" in records_df.columns
#                     and "pickup_demand" in records_df.columns
#                 ):

#                     records_df = records_df.dropna(
#                         subset=[
#                             "pickup_hour",
#                             "pickup_demand"
#                         ]
#                     )

#                     records_df = records_df.sort_values(
#                         "pickup_hour"
#                     )

#                     fig = px.line(
#                         records_df,
#                         x="pickup_hour",
#                         y="pickup_demand",
#                         markers=True,
#                         title="Hourly Historical Taxi Pickup Demand"
#                     )

#                     fig = apply_chart_theme(fig)

#                     st.plotly_chart(
#                         fig,
#                         width="stretch"
#                     )

#                     st.dataframe(
#                         records_df,
#                         width="stretch",
#                         hide_index=True
#                     )

#                 else:

#                     st.warning(
#                         "Historical records were received, but "
#                         "the timestamp or demand column was not found."
#                     )

#                     st.write(
#                         "Available columns:",
#                         list(records_df.columns)
#                     )

#                     st.dataframe(
#                         records_df,
#                         width="stretch",
#                         hide_index=True
#                     )

#             else:

#                 st.warning(
#                     "No historical records were found in the API response."
#                 )

#                 st.write("API response details:")

#                 st.json(history)


# # ==========================================
# # PREDICTION COMPARISON
# # ==========================================

# elif page == "Prediction Comparison":

#     st.header("Historical vs Predicted Demand")

#     st.markdown(
#         '<div class="section-caption">'
#         'Compare historical zone demand with the machine learning prediction.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     zone_id = st.number_input(
#         "Enter Zone ID",
#         min_value=1,
#         max_value=265,
#         value=237,
#         step=1
#     )

#     if st.button(
#         "📈 Compare Demand",
#         type="primary"
#     ):

#         comparison = get_api_data(
#             f"/prediction-comparison/{int(zone_id)}"
#         )

#         if comparison:

#             zone_info = comparison.get(
#                 "zone_information",
#                 {}
#             )

#             historical = comparison.get(
#                 "historical_demand",
#                 {}
#             )

#             prediction = comparison.get(
#                 "machine_learning_prediction",
#                 {}
#             )

#             demand = comparison.get(
#                 "demand_comparison",
#                 {}
#             )

#             st.subheader(
#                 f"{zone_info.get('zone_name', 'Unknown Zone')} — "
#                 f"{zone_info.get('borough', 'Unknown')}"
#             )

#             historical_average = historical.get(
#                 "average_hourly_demand",
#                 0
#             )

#             latest_demand = historical.get(
#                 "latest_historical_demand",
#                 0
#             )

#             predicted_demand = prediction.get(
#                 "predicted_demand",
#                 0
#             )

#             col1, col2, col3 = st.columns(3)

#             col1.metric(
#                 "Historical Average",
#                 historical_average
#             )

#             col2.metric(
#                 "Latest Historical Demand",
#                 latest_demand
#             )

#             col3.metric(
#                 "Predicted Demand",
#                 predicted_demand
#             )

#             st.divider()

#             difference = demand.get(
#                 "demand_difference",
#                 0
#             )

#             percentage = demand.get(
#                 "percentage_change",
#                 0
#             )

#             trend = demand.get(
#                 "demand_trend",
#                 "N/A"
#             )

#             col1, col2 = st.columns(2)

#             col1.metric(
#                 "Demand Difference",
#                 difference
#             )

#             col2.metric(
#                 "Percentage Change",
#                 f"{percentage}%",
#                 delta=f"{percentage}%"
#             )

#             st.info(
#                 f"Demand Trend: {trend}"
#             )

#             st.caption(
#                 "Comparison baseline: Full historical average "
#                 "(January–September 2026). "
#                 "This is a forecast comparison, not an observed change."
#             )

#             comparison_df = pd.DataFrame({

#                 "Demand Type": [
#                     "Historical Average",
#                     "Latest Historical",
#                     "ML Prediction"
#                 ],

#                 "Pickups": [
#                     historical_average,
#                     latest_demand,
#                     predicted_demand
#                 ]

#             })

#             fig = px.bar(
#                 comparison_df,
#                 x="Demand Type",
#                 y="Pickups",
#                 color="Demand Type",
#                 title="Historical and Predicted Demand Comparison",
#                 text="Pickups"
#             )

#             fig = apply_chart_theme(fig)

#             st.plotly_chart(
#                 fig,
#                 width="stretch"
#             )


# # ==========================================
# # LOCAL AI CHATBOT - USER ACTIVATED ONLY
# # ==========================================

# elif page == "AI Chatbot":

#     st.header("🤖 Smart City AI Assistant")

#     st.markdown(
#         '<div class="section-caption">'
#         'Your local assistant for exploring NYC taxi demand, zone predictions, '
#         'historical records and borough-wise insights.'
#         '</div>',
#         unsafe_allow_html=True
#     )

#     # Attractive introduction using native Streamlit components.
#     # Native components automatically follow the selected Light / Dark theme.
#     with st.container(border=True):

#         intro_left, intro_right = st.columns([3, 1])

#         with intro_left:
#             st.subheader("🧠 Local AI Assistant")
#             st.write(
#                 "Ask questions about the project dataset, predicted taxi demand, "
#                 "individual zones, historical activity and borough comparisons."
#             )
#             st.caption(
#                 "AI runs locally through Ollama. It is optional and only receives "
#                 "a request when you activate it and submit a question."
#             )

#         with intro_right:
#             st.markdown("#### Qwen 2.5")
#             st.caption("1.5B parameter model")
#             st.markdown("#### Local Runtime")
#             st.caption("Ollama + FastAPI")

#     st.divider()

#     # --------------------------------------
#     # AI INACTIVE STATE
#     # --------------------------------------

#     if not st.session_state.ai_enabled:

#         st.info(
#             "The AI assistant is currently inactive. "
#             "Your dashboard and prediction features continue to work normally."
#         )

#         start_col1, start_col2, start_col3 = st.columns([1, 2, 1])

#         with start_col2:
#             if st.button(
#                 "🚀 Activate AI Assistant",
#                 type="primary",
#                 width="stretch"
#             ):
#                 st.session_state.ai_enabled = True

#                 if not st.session_state.ai_chat_history:
#                     st.session_state.ai_chat_history = [
#                         {
#                             "role": "assistant",
#                             "content": (
#                                 "Hello! I am your Smart City AI Assistant. "
#                                 "You can ask me about taxi demand predictions, "
#                                 "historical demand, taxi zones and borough analysis."
#                             )
#                         }
#                     ]

#                 st.rerun()

#     # --------------------------------------
#     # AI ACTIVE STATE
#     # --------------------------------------

#     else:

#         active_col, stop_col = st.columns([4, 1])

#         with active_col:
#             st.success("AI Assistant is active and ready for your questions.")

#         with stop_col:
#             if st.button("⏹ Stop AI", width="stretch"):
#                 st.session_state.ai_enabled = False
#                 st.rerun()

#         st.caption(
#             "Your question is sent to the local AI service only after you press Enter."
#         )

#         # Optional zone context
#         with st.container(border=True):
#             st.subheader("📍 Optional Zone Context")

#             use_zone = st.checkbox(
#                 "Include a specific taxi zone in my question",
#                 value=False,
#                 key="ai_use_zone"
#             )

#             selected_zone_id = None

#             if use_zone:
#                 selected_zone_id = st.number_input(
#                     "Select Taxi Zone ID",
#                     min_value=1,
#                     max_value=265,
#                     value=237,
#                     step=1,
#                     key="ai_zone_id"
#                 )

#                 st.caption(
#                     "The assistant will also receive historical records and "
#                     "the machine learning prediction for this zone."
#                 )

#         # Chat history
#         st.subheader("💬 Conversation")

#         if not st.session_state.ai_chat_history:
#             st.session_state.ai_chat_history = [
#                 {
#                     "role": "assistant",
#                     "content": (
#                         "Hello! I am your Smart City AI Assistant. "
#                         "What would you like to know about the project?"
#                     )
#                 }
#             ]

#         chat_container = st.container()

#         with chat_container:
#             for message in st.session_state.ai_chat_history:
#                 with st.chat_message(message["role"]):
#                     st.markdown(message["content"])

#         user_question = st.chat_input(
#             "Message your Smart City AI Assistant..."
#         )

#         if user_question:

#             st.session_state.ai_chat_history.append(
#                 {
#                     "role": "user",
#                     "content": user_question
#                 }
#             )

#             payload = {
#                 "question": user_question,
#                 "zone_id": (
#                     int(selected_zone_id)
#                     if use_zone
#                     else None
#                 )
#             }

#             with st.chat_message("user"):
#                 st.markdown(user_question)

#             with st.chat_message("assistant"):
#                 with st.spinner("AI is analyzing the project data..."):
#                     ai_response = post_api_data(
#                         "/ai/chat",
#                         payload
#                     )

#                 if ai_response:
#                     answer = ai_response.get(
#                         "answer",
#                         "No answer received from AI."
#                     )

#                     st.markdown(answer)

#                     st.session_state.ai_chat_history.append(
#                         {
#                             "role": "assistant",
#                             "content": answer
#                         }
#                     )

#                 else:
#                     error_message = (
#                         "Sorry, I could not generate a response. "
#                         "Please check that FastAPI and Ollama are running."
#                     )

#                     st.error(error_message)

#                     st.session_state.ai_chat_history.append(
#                         {
#                             "role": "assistant",
#                             "content": error_message
#                         }
#                     )

#         # Chat actions
#         st.divider()

#         action_col1, action_col2 = st.columns([4, 1])

#         with action_col2:
#             if st.button(
#                 "🗑️ Clear Chat",
#                 width="stretch"
#             ):
#                 st.session_state.ai_chat_history = [
#                     {
#                         "role": "assistant",
#                         "content": (
#                             "Chat cleared. Hello again! "
#                             "What would you like to know about the project?"
#                         )
#                     }
#                 ]
#                 st.rerun()


# # ==========================================
# # FOOTER
# # ==========================================

# st.divider()

# footer_col1, footer_col2 = st.columns(2)

# with footer_col1:

#     st.caption(
#         "🚕 Smart City Traffic Demand Prediction"
#     )

# with footer_col2:

#     st.caption(
#         "ML: HistGradientBoosting | "
#         "Local AI: Qwen 2.5 1.5B | "
#         "NYC Yellow Taxi: Jan–Sep 2026"
#     )


import html
import json

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart City Traffic Intelligence",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

API_URL = "http://127.0.0.1:8000"


# ==========================================
# SESSION STATE
# ==========================================

if "dashboard_theme" not in st.session_state:
    st.session_state.dashboard_theme = "Light"

if "ai_enabled" not in st.session_state:
    st.session_state.ai_enabled = False

if "ai_chat_history" not in st.session_state:
    st.session_state.ai_chat_history = []


# ==========================================
# THEME SETTINGS  (taxi yellow + ink)
# ==========================================

THEMES = {
    "Light": {
        "bg": "#F3F4F7", "card": "#FFFFFF", "text": "#12151C",
        "muted": "#667085", "border": "#E3E6EC", "accent": "#F5B800",
        "soft": "#FFF4CC", "hero": "#14171F", "shadow": "rgba(20,23,31,.07)",
        "template": "plotly_white",
    },
    "Dark": {
        "bg": "#0B0E13", "card": "#141821", "text": "#EDEFF3",
        "muted": "#8A93A3", "border": "#242A35", "accent": "#FFC41F",
        "soft": "#2B2410", "hero": "#1A1F2C", "shadow": "rgba(0,0,0,.40)",
        "template": "plotly_dark",
    },
}

theme = st.session_state.dashboard_theme
T = THEMES.get(theme, THEMES["Light"])

BG, CARD, TEXT, MUTED = T["bg"], T["card"], T["text"], T["muted"]
BORDER, ACCENT = T["border"], T["accent"]
CHART_TEMPLATE = T["template"]

px.defaults.color_discrete_sequence = [
    "#F5B800", "#2F6FED", "#12B886", "#E8590C", "#7950F2", "#15AABF"
]
px.defaults.color_continuous_scale = ["#FFE9A8", "#F5B800", "#B87400"]


# ==========================================
# CUSTOM CSS
# ==========================================

ROOT_VARS = (
    ":root{"
    f"--bg:{BG};--card:{CARD};--text:{TEXT};--muted:{MUTED};"
    f"--border:{BORDER};--accent:{ACCENT};--soft:{T['soft']};"
    f"--hero:{T['hero']};--shadow:{T['shadow']};"
    "}"
)

STATIC_CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');

.stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp label,
.stApp button, .stApp input, .stApp textarea,
.stApp [data-testid="stMarkdownContainer"] {
    font-family: 'Manrope', system-ui, -apple-system, 'Segoe UI', sans-serif;
}
.stApp, .stApp [data-testid="stAppViewContainer"] { background: var(--bg) !important; }
[data-testid="stHeader"] { background: transparent !important; }
.main .block-container { max-width: 1400px; padding-top: 1.4rem; padding-bottom: 2.5rem; }
footer { visibility: hidden; }

/* ---------- Base text colours ---------- */
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stText"],
.stApp label, .stApp legend,
.stApp [data-testid="stWidgetLabel"] p,
.stApp h1, .stApp h2, .stApp h3, .stApp h4 { color: var(--text) !important; }
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p { color: var(--muted) !important; }
.stApp h1, .stApp h2, .stApp h3 { font-weight: 800 !important; letter-spacing: -.3px; }
hr { border-color: var(--border) !important; }

/* ---------- Hero ---------- */
.hero {
    position: relative; overflow: hidden; background: var(--hero);
    border-radius: 22px; padding: 36px 38px 30px; margin-bottom: 24px;
    box-shadow: 0 16px 36px var(--shadow);
}
.hero:before {
    content: ""; position: absolute; left: 0; right: 0; top: 0; height: 9px;
    background: repeating-conic-gradient(var(--accent) 0 25%, #14171F 0 50%) 0 0 / 18px 18px;
}
.hero:after {
    content: ""; position: absolute; width: 280px; height: 280px; right: -80px; top: -120px;
    border-radius: 50%; background: var(--accent); opacity: .13;
}
.hero-top { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; position: relative; z-index: 1; }
.hero-title {
    position: relative; z-index: 1; color: #FFFFFF; font-weight: 800; letter-spacing: -.6px;
    font-size: clamp(24px, 3.2vw, 36px); line-height: 1.2; margin-bottom: 10px;
}
.hero-title span { color: var(--accent); }
.hero-subtitle { position: relative; z-index: 1; color: #B6BDCB; font-size: 14.5px; line-height: 1.7; max-width: 760px; }

/* ---------- Chips ---------- */
.chip {
    display: inline-block; padding: 6px 13px; border-radius: 999px; font-size: 12px; font-weight: 700;
    border: 1px solid var(--border); background: var(--card); color: var(--text); margin: 2px 4px 2px 0;
}
.hero .chip { background: rgba(255,255,255,.10); border-color: rgba(255,255,255,.18); color: #E8EBF1; }
.hero .chip.live { color: #4ADE80; }
.hero .chip.off { color: #F87171; }
.chip.soft { background: var(--soft); border-color: var(--accent); }
.chip.up { background: rgba(18,184,134,.14); border-color: #12B886; }
.chip.down { background: rgba(240,62,62,.12); border-color: #F03E3E; }

/* ---------- Page headers ---------- */
.page-head { display: flex; gap: 14px; align-items: center; margin: 2px 0 20px; }
.page-ico {
    width: 50px; height: 50px; flex: none; border-radius: 15px; background: var(--accent);
    display: flex; align-items: center; justify-content: center; font-size: 24px;
    box-shadow: 0 8px 18px rgba(245,184,0,.30);
}
.page-title { font-size: 1.65rem; font-weight: 800; color: var(--text); letter-spacing: -.5px; line-height: 1.2; }
.page-cap { font-size: 13.5px; color: var(--muted); margin-top: 3px; }
.sec-title {
    display: flex; align-items: center; gap: 10px; font-size: 1.05rem; font-weight: 800;
    color: var(--text); margin: 28px 0 14px;
}
.sec-title:before { content: ""; width: 5px; height: 18px; border-radius: 3px; background: var(--accent); }
.gap { height: 14px; }
.spacer-label { height: 1.85rem; }

/* ---------- KPI cards ---------- */
.kpi {
    position: relative; overflow: hidden; display: flex; gap: 14px; align-items: center;
    background: var(--card); border: 1px solid var(--border); border-radius: 16px;
    padding: 18px 20px 18px 24px; min-height: 108px; box-shadow: 0 6px 20px var(--shadow);
    transition: transform .18s ease, box-shadow .18s ease;
}
.kpi:hover { transform: translateY(-2px); box-shadow: 0 12px 26px var(--shadow); }
.kpi:before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 5px; background: var(--accent); }
.kpi-icon {
    width: 46px; height: 46px; flex: none; border-radius: 13px; background: var(--soft);
    display: flex; align-items: center; justify-content: center; font-size: 22px;
}
.kpi-body { min-width: 0; }
.kpi-label { font-size: 11.5px; font-weight: 800; color: var(--muted); text-transform: uppercase; letter-spacing: .7px; }
.kpi-value { font-size: 1.7rem; font-weight: 800; color: var(--text); line-height: 1.2; margin-top: 3px; word-break: break-word; }
.kpi-value.sm { font-size: 1.15rem; }
.kpi-sub { font-size: 12.5px; color: var(--muted); margin-top: 3px; }

/* ---------- Prediction result ---------- */
.result {
    border-radius: 22px; padding: 28px 32px; margin: 8px 0 18px; color: #14171F;
    background: linear-gradient(135deg, var(--accent), #FFE07A);
    box-shadow: 0 16px 32px rgba(245,184,0,.28);
}
.result-label { font-size: 12px; font-weight: 800; letter-spacing: .9px; text-transform: uppercase; opacity: .75; }
.result-value { font-size: clamp(2.6rem, 6vw, 3.6rem); font-weight: 800; line-height: 1.1; letter-spacing: -1px; }
.result-meta { font-size: 14.5px; font-weight: 700; margin-top: 8px; }

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"], section[data-testid="stSidebar"] > div {
    background: var(--card) !important;
}
section[data-testid="stSidebar"] { border-right: 1px solid var(--border); }
.brand { display: flex; gap: 12px; align-items: center; margin: 4px 0 6px; }
.brand-logo {
    width: 46px; height: 46px; flex: none; border-radius: 14px; background: var(--accent);
    display: flex; align-items: center; justify-content: center; font-size: 23px;
    box-shadow: 0 8px 18px rgba(245,184,0,.30);
}
.brand-name { font-weight: 800; font-size: 1.08rem; color: var(--text); line-height: 1.2; }
.brand-sub { font-size: 12px; color: var(--muted); }
.nav-label {
    font-size: 11px; font-weight: 800; letter-spacing: 1.1px; text-transform: uppercase;
    color: var(--muted); margin: 22px 0 8px;
}
section[data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child { display: none; }
section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    width: 100%; padding: 10px 14px !important; margin-bottom: 4px; border-radius: 12px !important;
    border: 1px solid transparent; transition: background .15s ease;
}
section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background: var(--bg); }
section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: var(--soft) !important; border-color: var(--accent);
}
section[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) p { font-weight: 800; }

/* ---------- Buttons ---------- */
.stApp .stButton > button, .stApp .stDownloadButton > button {
    min-height: 44px; border-radius: 12px !important; font-weight: 700;
    border: 1px solid var(--border) !important; background: var(--card) !important;
    color: var(--text) !important; transition: all .18s ease;
}
.stApp .stButton > button:hover { border-color: var(--accent) !important; transform: translateY(-1px); }
.stApp .stButton > button[kind="primary"] {
    background: var(--accent) !important; border-color: var(--accent) !important;
    color: #14171F !important; box-shadow: 0 8px 18px rgba(245,184,0,.30);
}
.stApp .stButton > button[kind="primary"] * { color: #14171F !important; }
.stApp .stButton > button[kind="primary"]:hover { filter: brightness(1.06); }

/* ---------- Inputs ---------- */
.stApp input, .stApp textarea {
    background: var(--card) !important; color: var(--text) !important;
    -webkit-text-fill-color: var(--text) !important; caret-color: var(--accent) !important;
}
.stApp input::placeholder, .stApp textarea::placeholder {
    color: var(--muted) !important; -webkit-text-fill-color: var(--muted) !important; opacity: 1 !important;
}
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"], .stApp [data-baseweb="textarea"] {
    background: var(--card) !important; border-color: var(--border) !important; border-radius: 12px !important;
}
.stApp [data-testid="stNumberInput"] button {
    background: var(--card) !important; color: var(--text) !important; border-color: var(--border) !important;
}
.stApp input:focus, .stApp textarea:focus { box-shadow: 0 0 0 3px rgba(245,184,0,.25) !important; }
.stApp [data-baseweb="select"] > div {
    background: var(--card) !important; border-color: var(--border) !important; border-radius: 12px !important;
}
.stApp [data-baseweb="select"] * { color: var(--text) !important; }
[data-baseweb="popover"], [data-baseweb="menu"], [role="listbox"] {
    background: var(--card) !important; border: 1px solid var(--border) !important;
}
[role="option"] { background: var(--card) !important; color: var(--text) !important; }
[role="option"]:hover, [role="option"][aria-selected="true"] { background: var(--soft) !important; }
.stApp [data-testid="stSlider"] [role="slider"] { background: var(--accent) !important; border-color: var(--accent) !important; }
.stApp [data-testid="stSlider"] div { color: var(--text); }

/* ---------- Containers, charts, tables ---------- */
.stApp [data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--card) !important; border: 1px solid var(--border) !important;
    border-radius: 18px !important; box-shadow: 0 6px 20px var(--shadow);
}
.stApp [data-testid="stPlotlyChart"] {
    background: var(--card); border: 1px solid var(--border); border-radius: 18px;
    padding: 10px; box-shadow: 0 6px 20px var(--shadow);
}
.stApp [data-testid="stDataFrame"] { border: 1px solid var(--border); border-radius: 14px; overflow: hidden; }

/* ---------- Alerts ---------- */
.stApp [data-testid="stAlert"] {
    background: var(--card) !important; border: 1px solid var(--border);
    border-left: 5px solid var(--accent); border-radius: 14px !important;
}
.stApp [data-testid="stAlert"] * { background: transparent !important; color: var(--text) !important; }

/* ---------- AI chat ---------- */
.stApp [data-testid="stChatMessage"] {
    background: var(--card) !important; border: 1px solid var(--border) !important;
    border-radius: 18px !important; padding: 14px 18px !important; margin-bottom: 10px;
    box-shadow: 0 4px 14px var(--shadow);
}
.stApp [data-testid="stChatMessage"] * { color: var(--text) !important; }
.stApp [data-testid="stChatMessage"] p, .stApp [data-testid="stChatMessage"] li { line-height: 1.7; }
.stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]),
.stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    flex-direction: row-reverse; text-align: right; margin-left: 16%;
    background: var(--soft) !important; border-color: var(--accent) !important;
}
.stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]),
.stApp [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) { margin-right: 10%; }
.stApp [data-testid="stChatInput"], .stApp [data-testid="stChatInput"] > div {
    background: var(--card) !important; border-radius: 999px !important;
}
.stApp [data-testid="stChatInput"] { border: 1px solid var(--border) !important; box-shadow: 0 8px 24px var(--shadow); }

/* ---------- Footer ---------- */
.foot { text-align: center; color: var(--muted); font-size: 12.5px; padding: 8px 0 2px; }
.foot b { color: var(--text); }

@media (max-width: 768px) {
    .hero { padding: 28px 20px 22px; }
    .stApp [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) { margin-left: 4%; }
}
@media (prefers-reduced-motion: reduce) { .stApp * { transition: none !important; } }
"""

st.markdown(f"<style>{ROOT_VARS}{STATIC_CSS}</style>", unsafe_allow_html=True)


# ==========================================
# API HELPERS
# ==========================================

def get_api_data(endpoint, params=None):

    try:

        response = requests.get(
            f"{API_URL}{endpoint}",
            params=params,
            timeout=30
        )

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:

        st.error(f"API Connection Error: {error}")
        return None

    except ValueError:

        st.error("API returned an invalid JSON response.")
        return None


def backend_is_online():

    try:

        response = requests.get(f"{API_URL}/", timeout=10)
        response.raise_for_status()
        return True

    except (requests.exceptions.RequestException, ValueError):

        return False


def stream_ai_answer(payload):

    try:

        with requests.post(
            f"{API_URL}/ai/chat-stream",
            json=payload,
            stream=True,
            timeout=190
        ) as r:

            r.raise_for_status()
            r.encoding = "utf-8"

            for chunk in r.iter_content(
                chunk_size=None,
                decode_unicode=True
            ):

                if chunk:
                    yield chunk

    except requests.exceptions.RequestException as error:

        yield f"⚠️ Backend error: {error}"


# ==========================================
# GENERAL DATA HELPERS
# ==========================================

def find_value(data, key, default=None):

    if isinstance(data, dict):

        if key in data:
            return data[key]

        for value in data.values():

            result = find_value(value, key, default)

            if result is not default:
                return result

    elif isinstance(data, list):

        for item in data:

            result = find_value(item, key, default)

            if result is not default:
                return result

    return default


def get_records(data):

    if data is None:
        return pd.DataFrame()

    if isinstance(data, str):

        try:
            data = json.loads(data)

        except (ValueError, TypeError):
            return pd.DataFrame()

    if isinstance(data, list):
        return pd.DataFrame(data)

    if isinstance(data, dict):

        possible_keys = [
            "returned_records",
            "records",
            "history",
            "data",
            "results",
            "historical_records"
        ]

        for key in possible_keys:

            if key in data:
                return get_records(data[key])

        if "pickup_demand" in data:
            return pd.DataFrame([data])

    return pd.DataFrame()


def get_borough_dataframe(api_data):

    if not isinstance(api_data, dict):
        return pd.DataFrame()

    borough_records = api_data.get("borough_summary", [])

    if isinstance(borough_records, dict):
        borough_records = list(borough_records.values())

    if not isinstance(borough_records, list):
        return pd.DataFrame()

    df = pd.DataFrame(borough_records)
    df.columns = df.columns.str.strip().str.lower()

    return df


def get_metric(data, possible_keys, default=0):

    for key in possible_keys:

        value = find_value(data, key)

        if value is not None:
            return value

    return default


def prepare_history_df(history):

    df = get_records(history.get("historical_demand", []))

    if df.empty:
        df = get_records(history)

    if df.empty:
        return df

    df.columns = df.columns.str.strip().str.lower()

    aliases = {
        "pickup_hour": ["timestamp", "datetime", "pickup_datetime"],
        "pickup_demand": ["total_pickups", "demand", "pickups"]
    }

    for target, options in aliases.items():

        if target not in df.columns:

            for column in options:

                if column in df.columns:
                    df = df.rename(columns={column: target})
                    break

    if "pickup_hour" in df.columns:
        df["pickup_hour"] = pd.to_datetime(
            df["pickup_hour"],
            errors="coerce"
        )

    return df


# ==========================================
# UI HELPERS
# ==========================================

def esc(value):
    return html.escape(str(value))


def fmt(value):

    if value is None or isinstance(value, bool):
        return "—"

    if isinstance(value, int):
        return f"{value:,}"

    if isinstance(value, float):
        return f"{value:,.0f}" if value.is_integer() else f"{value:,.2f}"

    return str(value)


def kpi(label, value, sub="", icon="📊"):

    value_text = fmt(value)

    size = " sm" if len(value_text) > 14 else ""

    sub_html = f'<div class="kpi-sub">{esc(sub)}</div>' if sub else ""

    return (
        '<div class="kpi">'
        f'<div class="kpi-icon">{icon}</div>'
        '<div class="kpi-body">'
        f'<div class="kpi-label">{esc(label)}</div>'
        f'<div class="kpi-value{size}">{esc(value_text)}</div>'
        f'{sub_html}'
        '</div></div>'
    )


def page_header(icon, title, caption):

    st.markdown(
        '<div class="page-head">'
        f'<div class="page-ico">{icon}</div>'
        '<div>'
        f'<div class="page-title">{esc(title)}</div>'
        f'<div class="page-cap">{esc(caption)}</div>'
        '</div></div>',
        unsafe_allow_html=True
    )


def section_title(text):

    st.markdown(
        f'<div class="sec-title">{esc(text)}</div>',
        unsafe_allow_html=True
    )


def gap():

    st.markdown('<div class="gap"></div>', unsafe_allow_html=True)


def apply_chart_theme(fig, height=420):

    fig.update_layout(
        template=CHART_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color=TEXT,
            family="Manrope, Arial, sans-serif"
        ),
        title_font=dict(size=17, color=TEXT),
        margin=dict(l=20, r=20, t=65, b=25),
        legend_title_text="",
        height=height
    )

    fig.update_xaxes(gridcolor=BORDER, zeroline=False)
    fig.update_yaxes(gridcolor=BORDER, zeroline=False)

    return fig


# ==========================================
# SIDEBAR
# ==========================================

PAGES = [
    "Overview",
    "Zone Predictions",
    "Top Demand Zones",
    "Borough Analysis",
    "Zone History",
    "Prediction Comparison",
    "AI Chatbot"
]

PAGE_ICONS = {
    "Overview": "🏙️",
    "Zone Predictions": "⚡",
    "Top Demand Zones": "🔥",
    "Borough Analysis": "🗺️",
    "Zone History": "📊",
    "Prediction Comparison": "📈",
    "AI Chatbot": "🤖"
}

with st.sidebar:

    st.markdown(
        '<div class="brand">'
        '<div class="brand-logo">🚕</div>'
        '<div><div class="brand-name">Smart City</div>'
        '<div class="brand-sub">Urban Mobility Intelligence</div></div>'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown('<div class="nav-label">Menu</div>', unsafe_allow_html=True)

    page = st.radio(
        "Select Dashboard Section",
        PAGES,
        format_func=lambda name: f"{PAGE_ICONS[name]}  {name}",
        label_visibility="collapsed",
        key="nav_page"
    )

    st.markdown('<div class="nav-label">Appearance</div>', unsafe_allow_html=True)

    selected_theme = st.selectbox(
        "Dashboard Theme",
        ["Light", "Dark"],
        index=0 if theme == "Light" else 1,
        key="theme_selector"
    )

    if selected_theme != st.session_state.dashboard_theme:

        st.session_state.dashboard_theme = selected_theme
        st.rerun()

    st.markdown('<div class="nav-label">Local AI</div>', unsafe_allow_html=True)

    if st.session_state.ai_enabled:
        st.markdown('<span class="chip soft">🟢 AI Assistant: Active</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="chip">⚪ AI Assistant: Inactive</span>', unsafe_allow_html=True)

    st.caption("Qwen 2.5 1.5B · Ollama")

    st.markdown('<div class="nav-label">Technology</div>', unsafe_allow_html=True)

    st.caption("🧠 HistGradientBoosting ML Model")
    st.caption("⚡ FastAPI Backend")
    st.caption("🐍 Python & Streamlit")

    st.divider()

    st.caption("NYC Yellow Taxi Dataset · January – September 2026")


# ==========================================
# MAIN HEADER + API CONNECTION STATUS
# ==========================================

backend_online = backend_is_online()

status_chip = (
    '<span class="chip live">● Backend Connected</span>'
    if backend_online
    else '<span class="chip off">● Backend Offline</span>'
)

st.markdown(
    f"""
    <div class="hero">
        <div class="hero-top">
            {status_chip}
            <span class="chip">🗽 New York City</span>
            <span class="chip">🕒 Hourly Forecast</span>
        </div>
        <div class="hero-title">🚕 Smart City <span>Traffic Demand</span> Prediction</div>
        <div class="hero-subtitle">
            Urban Mobility Intelligence Dashboard · Machine Learning-Based
            Hourly Taxi Pickup Analysis across NYC taxi zones.
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

if not backend_online:

    st.error(
        "Backend API is not responding. "
        "Please start FastAPI first."
    )

    st.stop()


# ==========================================
# OVERVIEW
# ==========================================

if page == "Overview":

    page_header(
        "🏙️",
        "Citywide Demand Overview",
        "A quick summary of predicted taxi pickup demand across NYC."
    )

    stats_response = get_api_data("/demand-statistics")

    borough_data = get_api_data("/borough-summary")

    if stats_response:

        stats = stats_response.get("demand_statistics", {})

        if stats:

            cards = [
                ("Total Zones", stats.get("total_zones", 0), "NYC taxi zones", "🗺️"),
                ("Predicted Pickups", stats.get("total_predicted_pickups", 0), "Next hour, citywide", "🚕"),
                ("Average Demand", stats.get("average_demand_per_zone", 0), "Pickups per zone", "📊"),
                ("Median Demand", stats.get("median_demand", 0), "Typical zone", "🎯")
            ]

            for column, (label, value, sub, icon) in zip(st.columns(4), cards):
                column.markdown(kpi(label, value, sub, icon), unsafe_allow_html=True)

            section_title("Demand Highlights")

            col1, col2 = st.columns(2)

            col1.markdown(
                kpi(
                    "Highest demand",
                    stats.get("highest_demand", 0),
                    stats.get("highest_demand_zone", "Highest Demand Zone"),
                    "🔥"
                ),
                unsafe_allow_html=True
            )

            col2.markdown(
                kpi(
                    "Lowest demand",
                    stats.get("lowest_demand", 0),
                    stats.get("lowest_demand_zone", "Lowest Demand Zone"),
                    "❄️"
                ),
                unsafe_allow_html=True
            )

            gap()

            st.markdown(
                f'<span class="chip soft">🕒 Prediction Time: '
                f'{esc(stats.get("prediction_time", "N/A"))}</span>',
                unsafe_allow_html=True
            )

        else:

            st.warning("Demand statistics were not found in API response.")

    if borough_data:

        section_title("Borough-Wise Demand Distribution")

        borough_df = get_borough_dataframe(borough_data)

        if not borough_df.empty:

            required_columns = ["borough", "total_predicted_pickups"]

            if all(col in borough_df.columns for col in required_columns):

                fig = px.bar(
                    borough_df,
                    x="borough",
                    y="total_predicted_pickups",
                    color="borough",
                    title="Predicted Taxi Pickups by Borough",
                    labels={
                        "borough": "Borough",
                        "total_predicted_pickups": "Predicted Pickups"
                    },
                    text="total_predicted_pickups"
                )

                fig.update_traces(
                    textposition="outside",
                    cliponaxis=False
                )

                fig = apply_chart_theme(fig)

                st.plotly_chart(fig, width="stretch")

                st.dataframe(
                    borough_df,
                    width="stretch",
                    hide_index=True
                )

            else:

                st.warning(
                    "Required borough columns are missing. "
                    f"Available columns: {list(borough_df.columns)}"
                )

        else:

            st.warning("No borough data available.")


# ==========================================
# ZONE PREDICTIONS
# ==========================================

elif page == "Zone Predictions":

    page_header(
        "⚡",
        "Individual Zone Demand Prediction",
        "Generate an hourly taxi pickup demand prediction for a selected zone."
    )

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        zone_id = col1.number_input(
            "Enter Taxi Zone ID",
            min_value=1,
            max_value=265,
            value=237,
            step=1
        )

        col2.markdown('<div class="spacer-label"></div>', unsafe_allow_html=True)

        run_prediction = col2.button(
            "⚡ Generate Prediction",
            type="primary",
            width="stretch"
        )

    if run_prediction:

        prediction = get_api_data(f"/predict/{int(zone_id)}")

        if prediction:

            zone_info = prediction.get("zone_information", {})

            predicted_demand = find_value(prediction, "predicted_demand")

            raw_prediction = find_value(prediction, "raw_prediction")

            prediction_time = find_value(prediction, "prediction_time", "N/A")

            zone_name = zone_info.get(
                "zone_name",
                find_value(prediction, "zone_name", "Unknown Zone")
            )

            borough = zone_info.get(
                "borough",
                find_value(prediction, "borough", "Unknown")
            )

            if predicted_demand is None:

                st.error("Prediction value was not found in API response.")

                st.json(prediction)

            else:

                st.markdown(
                    '<div class="result">'
                    '<div class="result-label">Predicted pickups · next hour</div>'
                    f'<div class="result-value">{esc(fmt(predicted_demand))}</div>'
                    f'<div class="result-meta">📍 {esc(zone_name)} · {esc(borough)}</div>'
                    '</div>',
                    unsafe_allow_html=True
                )

                cards = [
                    ("Zone Name", zone_name, f"Zone ID {int(zone_id)}", "📍"),
                    ("Borough", borough, "NYC borough", "🏙️"),
                    ("Prediction Time", prediction_time, "Forecast hour", "🕒")
                ]

                for column, (label, value, sub, icon) in zip(st.columns(3), cards):
                    column.markdown(kpi(label, value, sub, icon), unsafe_allow_html=True)

                if raw_prediction is not None:

                    gap()

                    st.markdown(
                        f'<span class="chip soft">🧠 Raw Model Prediction: '
                        f'{esc(fmt(raw_prediction))}</span>',
                        unsafe_allow_html=True
                    )


# ==========================================
# TOP DEMAND ZONES
# ==========================================

elif page == "Top Demand Zones":

    page_header(
        "🔥",
        "Top Taxi Demand Zones",
        "Explore the zones with the highest predicted pickup demand."
    )

    with st.container(border=True):

        limit = st.slider(
            "Select Number of Top Zones",
            min_value=5,
            max_value=50,
            value=10
        )

    top_data = get_api_data("/top-zones", params={"limit": limit})

    if top_data:

        top_records = top_data.get("top_zones", [])

        top_df = pd.DataFrame(top_records)

        if not top_df.empty:

            top_df.columns = top_df.columns.str.strip().str.lower()

            gap()

            st.markdown(
                kpi(
                    "Zones Displayed",
                    top_data.get("returned_zones", len(top_df)),
                    f"Top {limit} by predicted demand",
                    "🏆"
                ),
                unsafe_allow_html=True
            )

            required_columns = ["predicted_demand", "zone_name"]

            if all(col in top_df.columns for col in required_columns):

                gap()

                fig = px.bar(
                    top_df,
                    x="predicted_demand",
                    y="zone_name",
                    orientation="h",
                    color="predicted_demand",
                    title=f"Top {limit} Zones by Predicted Demand",
                    labels={
                        "predicted_demand": "Predicted Pickups",
                        "zone_name": "Taxi Zone"
                    }
                )

                fig.update_layout(yaxis={"categoryorder": "total ascending"})

                fig = apply_chart_theme(fig, height=max(420, 28 * limit + 150))

                st.plotly_chart(fig, width="stretch")

            section_title("Zone Records")

            st.dataframe(
                top_df,
                width="stretch",
                hide_index=True
            )

        else:

            st.warning("No top zone records were returned.")


# ==========================================
# BOROUGH ANALYSIS
# ==========================================

elif page == "Borough Analysis":

    page_header(
        "🗺️",
        "Borough-Wise Demand Analysis",
        "Compare pickup demand distribution and average demand across NYC boroughs."
    )

    borough_data = get_api_data("/borough-summary")

    if borough_data:

        borough_df = get_borough_dataframe(borough_data)

        if not borough_df.empty:

            required_columns = [
                "borough",
                "total_predicted_pickups",
                "average_pickups_per_zone"
            ]

            if all(col in borough_df.columns for col in required_columns):

                col1, col2 = st.columns(2)

                with col1:

                    fig = px.pie(
                        borough_df,
                        names="borough",
                        values="total_predicted_pickups",
                        title="Pickup Demand Share by Borough",
                        hole=0.45
                    )

                    fig = apply_chart_theme(fig)

                    st.plotly_chart(fig, width="stretch")

                with col2:

                    fig = px.bar(
                        borough_df,
                        x="borough",
                        y="average_pickups_per_zone",
                        color="borough",
                        title="Average Demand per Zone",
                        labels={
                            "borough": "Borough",
                            "average_pickups_per_zone": "Average Pickups per Zone"
                        }
                    )

                    fig = apply_chart_theme(fig)

                    st.plotly_chart(fig, width="stretch")

                section_title("Borough Statistics")

                st.dataframe(
                    borough_df,
                    width="stretch",
                    hide_index=True
                )

            else:

                st.error(
                    "Required borough columns are missing. "
                    f"Available columns: {list(borough_df.columns)}"
                )

        else:

            st.warning("No borough analysis data available.")


# ==========================================
# ZONE HISTORY
# ==========================================

elif page == "Zone History":

    page_header(
        "📊",
        "Historical Zone Demand",
        "Analyze historical hourly taxi pickup activity for a selected zone."
    )

    with st.container(border=True):

        col1, col2, col3 = st.columns([2, 2, 1.4])

        zone_id = col1.number_input(
            "Zone ID",
            min_value=1,
            max_value=265,
            value=237,
            step=1
        )

        record_limit = col2.selectbox(
            "Number of Recent Hours",
            [24, 48, 72, 168],
            index=0
        )

        col3.markdown('<div class="spacer-label"></div>', unsafe_allow_html=True)

        load_history = col3.button(
            "📊 Load History",
            type="primary",
            width="stretch"
        )

    if load_history:

        history = get_api_data(
            f"/zone-history/{int(zone_id)}",
            params={"limit": record_limit}
        )

        if history:

            zone_info = history.get("zone_information", {})

            historical_stats = history.get("historical_statistics", {})

            zone_name = zone_info.get("zone_name", "Unknown Zone")

            borough = zone_info.get("borough", "Unknown")

            section_title(f"{zone_name} — {borough}")

            total_pickups = get_metric(
                historical_stats,
                ["total_historical_pickups", "total_pickups"]
            )

            total_records = get_metric(historical_stats, ["total_records"])

            average_demand = get_metric(historical_stats, ["average_hourly_demand"])

            cards = [
                ("Total Historical Pickups", total_pickups, "Jan–Sep 2026", "🚕"),
                ("Historical Records", total_records, "Hourly rows", "🗂️"),
                ("Average Hourly Demand", average_demand, "Pickups per hour", "⏱️")
            ]

            for column, (label, value, sub, icon) in zip(st.columns(3), cards):
                column.markdown(kpi(label, value, sub, icon), unsafe_allow_html=True)

            gap()

            records_df = prepare_history_df(history)

            if not records_df.empty:

                if (
                    "pickup_hour" in records_df.columns
                    and "pickup_demand" in records_df.columns
                ):

                    records_df = records_df.dropna(
                        subset=["pickup_hour", "pickup_demand"]
                    )

                    records_df = records_df.sort_values("pickup_hour")

                    fig = px.line(
                        records_df,
                        x="pickup_hour",
                        y="pickup_demand",
                        markers=True,
                        title="Hourly Historical Taxi Pickup Demand",
                        labels={
                            "pickup_hour": "Hour",
                            "pickup_demand": "Pickups"
                        }
                    )

                    fig.update_traces(
                        line=dict(color=ACCENT, width=3),
                        marker=dict(size=6),
                        fill="tozeroy",
                        fillcolor="rgba(245,184,0,0.16)"
                    )

                    fig = apply_chart_theme(fig)

                    st.plotly_chart(fig, width="stretch")

                    section_title("Hourly Records")

                    st.dataframe(
                        records_df,
                        width="stretch",
                        hide_index=True
                    )

                else:

                    st.warning(
                        "Historical records were received, but "
                        "the timestamp or demand column was not found."
                    )

                    st.write("Available columns:", list(records_df.columns))

                    st.dataframe(
                        records_df,
                        width="stretch",
                        hide_index=True
                    )

            else:

                st.warning("No historical records were found in the API response.")

                st.write("API response details:")

                st.json(history)


# ==========================================
# PREDICTION COMPARISON
# ==========================================

elif page == "Prediction Comparison":

    page_header(
        "📈",
        "Historical vs Predicted Demand",
        "Compare historical zone demand with the machine learning prediction."
    )

    with st.container(border=True):

        col1, col2 = st.columns([3, 1])

        zone_id = col1.number_input(
            "Enter Zone ID",
            min_value=1,
            max_value=265,
            value=237,
            step=1
        )

        col2.markdown('<div class="spacer-label"></div>', unsafe_allow_html=True)

        run_comparison = col2.button(
            "📈 Compare Demand",
            type="primary",
            width="stretch"
        )

    if run_comparison:

        comparison = get_api_data(f"/prediction-comparison/{int(zone_id)}")

        if comparison:

            zone_info = comparison.get("zone_information", {})

            historical = comparison.get("historical_demand", {})

            prediction = comparison.get("machine_learning_prediction", {})

            demand = comparison.get("demand_comparison", {})

            section_title(
                f"{zone_info.get('zone_name', 'Unknown Zone')} — "
                f"{zone_info.get('borough', 'Unknown')}"
            )

            historical_average = historical.get("average_hourly_demand", 0)

            latest_demand = historical.get("latest_historical_demand", 0)

            predicted_demand = prediction.get("predicted_demand", 0)

            cards = [
                ("Historical Average", historical_average, "Per hour, Jan–Sep", "📚"),
                ("Latest Historical", latest_demand, "Most recent hour", "🕑"),
                ("Predicted Demand", predicted_demand, "ML forecast", "🧠")
            ]

            for column, (label, value, sub, icon) in zip(st.columns(3), cards):
                column.markdown(kpi(label, value, sub, icon), unsafe_allow_html=True)

            gap()

            difference = demand.get("demand_difference", 0)

            percentage = demand.get("percentage_change", 0)

            trend = demand.get("demand_trend", "N/A")

            percentage_text = (
                "N/A" if percentage is None else f"{percentage:+.2f}%"
            )

            col1, col2 = st.columns(2)

            col1.markdown(
                kpi("Demand Difference", difference, "Prediction − average", "➕"),
                unsafe_allow_html=True
            )

            col2.markdown(
                kpi("Percentage Change", percentage_text, "Versus historical average", "📐"),
                unsafe_allow_html=True
            )

            gap()

            trend_class = {"Increase": "up", "Decrease": "down"}.get(trend, "soft")

            trend_icon = {"Increase": "▲", "Decrease": "▼"}.get(trend, "●")

            st.markdown(
                f'<span class="chip {trend_class}">{trend_icon} Demand Trend: {esc(trend)}</span>',
                unsafe_allow_html=True
            )

            st.caption(
                "Comparison baseline: Full historical average "
                "(January–September 2026). "
                "This is a forecast comparison, not an observed change."
            )

            comparison_df = pd.DataFrame({

                "Demand Type": [
                    "Historical Average",
                    "Latest Historical",
                    "ML Prediction"
                ],

                "Pickups": [
                    historical_average,
                    latest_demand,
                    predicted_demand
                ]

            })

            fig = px.bar(
                comparison_df,
                x="Demand Type",
                y="Pickups",
                color="Demand Type",
                title="Historical and Predicted Demand Comparison",
                text="Pickups"
            )

            fig.update_traces(
                textposition="outside",
                cliponaxis=False
            )

            fig = apply_chart_theme(fig)

            st.plotly_chart(fig, width="stretch")


# ==========================================
# LOCAL AI CHATBOT - USER ACTIVATED ONLY
# ==========================================

elif page == "AI Chatbot":

    page_header(
        "🤖",
        "Smart City AI Assistant",
        "Your local assistant for NYC taxi demand, zone predictions, "
        "historical records and borough-wise insights."
    )

    with st.container(border=True):

        intro_left, intro_right = st.columns([3, 1])

        with intro_left:

            st.markdown("#### 🧠 Local AI Assistant")

            st.write(
                "Ask questions about the project dataset, predicted taxi demand, "
                "individual zones, historical activity and borough comparisons."
            )

            st.caption(
                "AI runs locally through Ollama. It is optional and only receives "
                "a request when you activate it and submit a question."
            )

        with intro_right:

            st.markdown(
                '<span class="chip soft">Qwen 2.5 · 1.5B</span><br>'
                '<span class="chip">Ollama + FastAPI</span><br>'
                '<span class="chip">⚡ Streaming replies</span>',
                unsafe_allow_html=True
            )

    gap()

    # --------------------------------------
    # AI INACTIVE STATE
    # --------------------------------------

    if not st.session_state.ai_enabled:

        st.info(
            "The AI assistant is currently inactive. "
            "Your dashboard and prediction features continue to work normally."
        )

        start_col1, start_col2, start_col3 = st.columns([1, 2, 1])

        with start_col2:

            if st.button(
                "🚀 Activate AI Assistant",
                type="primary",
                width="stretch"
            ):

                st.session_state.ai_enabled = True

                if not st.session_state.ai_chat_history:

                    st.session_state.ai_chat_history = [
                        {
                            "role": "assistant",
                            "content": (
                                "Hello! I am your Smart City AI Assistant. "
                                "You can ask me about taxi demand predictions, "
                                "historical demand, taxi zones and borough analysis."
                            )
                        }
                    ]

                st.rerun()

    # --------------------------------------
    # AI ACTIVE STATE
    # --------------------------------------

    else:

        active_col, stop_col = st.columns([4, 1])

        with active_col:
            st.success("AI Assistant is active and ready for your questions.")

        with stop_col:

            if st.button("⏹ Stop AI", width="stretch"):

                st.session_state.ai_enabled = False
                st.rerun()

        # Optional zone context
        with st.container(border=True):

            st.markdown("#### 📍 Optional Zone Context")

            use_zone = st.checkbox(
                "Include a specific taxi zone in my question",
                value=False,
                key="ai_use_zone"
            )

            selected_zone_id = None

            if use_zone:

                selected_zone_id = st.number_input(
                    "Select Taxi Zone ID",
                    min_value=1,
                    max_value=265,
                    value=237,
                    step=1,
                    key="ai_zone_id"
                )

                st.caption(
                    "The assistant will also receive historical records and "
                    "the machine learning prediction for this zone."
                )

        # Quick question buttons
        section_title("Quick Questions")

        suggestions = [
            "Which zone has the highest predicted demand?",
            "Which borough has the most pickups?",
            "How does the ML model make predictions?",
            "What data does this project use?"
        ]

        for column, suggestion in zip(st.columns(len(suggestions)), suggestions):

            column.button(
                suggestion,
                key=f"suggest_{suggestion}",
                width="stretch",
                on_click=lambda q=suggestion: st.session_state.update(
                    pending_question=q
                )
            )

        # Chat history
        section_title("Conversation")

        if not st.session_state.ai_chat_history:

            st.session_state.ai_chat_history = [
                {
                    "role": "assistant",
                    "content": (
                        "Hello! I am your Smart City AI Assistant. "
                        "What would you like to know about the project?"
                    )
                }
            ]

        for message in st.session_state.ai_chat_history:

            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        user_question = st.chat_input(
            "Message your Smart City AI Assistant..."
        )

        if not user_question:
            user_question = st.session_state.pop("pending_question", None)

        if user_question:

            st.session_state.ai_chat_history.append(
                {
                    "role": "user",
                    "content": user_question
                }
            )

            payload = {
                "question": user_question,
                "zone_id": int(selected_zone_id) if use_zone else None
            }

            with st.chat_message("user"):
                st.markdown(user_question)

            with st.chat_message("assistant"):
                answer = st.write_stream(stream_ai_answer(payload))

            st.session_state.ai_chat_history.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        # Chat actions
        st.divider()

        action_col1, action_col2 = st.columns([4, 1])

        with action_col2:

            if st.button("🗑️ Clear Chat", width="stretch"):

                st.session_state.ai_chat_history = [
                    {
                        "role": "assistant",
                        "content": (
                            "Chat cleared. Hello again! "
                            "What would you like to know about the project?"
                        )
                    }
                ]

                st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="foot">🚕 <b>Smart City Traffic Demand Prediction</b> · '
    'ML: HistGradientBoosting · Local AI: Qwen 2.5 1.5B · '
    'NYC Yellow Taxi: Jan–Sep 2026</div>',
    unsafe_allow_html=True
)
