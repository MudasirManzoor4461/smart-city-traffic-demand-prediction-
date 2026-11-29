# Smart City Traffic Demand Prediction & Urban Mobility Intelligence System Using Machine Learning and Local LLM

**Detailed University Project Documentation**

  -----------------------------------------------------------------------
  Field                               Details
  ----------------------------------- -----------------------------------
  Project Title                       Smart City Traffic Demand
                                      Prediction & Urban Mobility
                                      Intelligence System Using Machine
                                      Learning and Local LLM

  Course / Department                 \[Add course and department\]

  University                          \[Add university name\]

  Team Members                        \[Add both team members and
                                      registration numbers\]

  Supervisor                          \[Add supervisor name\]

  Submission Date                     \[Add submission date\]
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## Abstract

This project develops a data-driven system for estimating hourly taxi
pickup demand across New York City taxi zones. It uses historical NYC
Yellow Taxi trip records from January through September 2026, transforms
trip-level records into an hourly demand dataset, performs exploratory
data analysis and feature engineering, and trains a machine-learning
regression model to predict demand for each taxi zone. A FastAPI backend
exposes prediction and analytical endpoints, while a Streamlit dashboard
presents city-wide and zone-level results. A locally hosted language
model through Ollama provides a conversational interface for asking
questions about the project data and prediction outputs.

The selected HistGradientBoostingRegressor achieved a test MAE of
**3.5001**, RMSE of **10.0770**, and R² of **0.9626** on the prepared
chronological test split. The generated forecast covers **1 October 2026
at 00:00** for 262 taxi zones. These results describe model performance
on the prepared test data; they should not be interpreted as a guarantee
of real-world or live traffic accuracy.

## 1. Introduction

Urban mobility services need to understand where and when taxi demand is
likely to be high. Historical pickup patterns can help identify busy
zones and time periods, supporting better planning and resource
allocation. This project focuses on hourly pickup demand for NYC Yellow
Taxi zones.

The system combines a data-science pipeline, a trained machine-learning
model, a REST API, an interactive dashboard, and a locally running AI
assistant. It is an analytical demand-prediction prototype rather than a
live traffic monitoring platform.

## 2. Problem Statement

Taxi demand varies by location and time. Without a systematic analysis
of historical pickup patterns, it can be difficult to estimate which
zones may experience higher or lower demand in a future hour. The
project addresses this problem by building a zone-wise hourly demand
prediction system using historical taxi trip data and machine learning.

## 3. Objectives

-   Process historical NYC Yellow Taxi trip records into an hourly,
    zone-wise demand dataset.
-   Explore temporal and geographical demand patterns.
-   Engineer time-based, lag, rolling and zone-level features.
-   Train and evaluate a regression model using chronological data
    splits.
-   Generate hourly demand estimates for taxi zones.
-   Provide prediction and analytical results through FastAPI.
-   Present results through a Streamlit dashboard.
-   Provide a local LLM chatbot for natural-language questions about
    project information and outputs.

## 4. Scope and Limitations

### Included

-   NYC Yellow Taxi pickup-demand analysis.
-   Hourly aggregation by pickup taxi zone.
-   Historical analysis and one-hour-ahead forecast for the prepared
    forecast timestamp.
-   Machine-learning inference for 262 zones.
-   FastAPI endpoints and Streamlit dashboard.
-   Local AI chatbot integration using Ollama.

### Not included

-   Live GPS tracking or live traffic feeds.
-   Road congestion, vehicle speed, travel-time or accident prediction.
-   Automatic taxi dispatch or route optimization.
-   A continuously retrained or continuously updated production
    forecasting service.

The prepared forecast timestamp is **2026-10-01 00:00** and the
historical source data used for the forecast ends at **2026-09-30
23:00**. Predictions are therefore tied to this prepared dataset and
timestamp.

## 5. Dataset Description

The project uses NYC TLC Yellow Taxi trip data for January to September
2026, together with the taxi zone lookup file.

Important source fields include: - VendorID - tpep_pickup_datetime -
tpep_dropoff_datetime - passenger_count - trip_distance - PULocationID -
DOLocationID - fare and payment-related fields

The main target is the number of pickups in each taxi zone during each
hour. `PULocationID` identifies the pickup zone.

### Dataset preparation summary

  Item                                                                        Value
  ---------------------------------------------------- ----------------------------
  Raw trip records processed                                             33,579,399
  Records outside the selected period removed                                   168
  Valid pickup records represented in hourly dataset                     33,579,231
  Taxi zones                                                                    262
  Hourly timestamps                                                           6,551
  Hourly zone dataset shape                              1,716,362 rows × 3 columns
  Total pickups represented                                              33,579,231
  Zero-demand zone-hour rows                                                720,340

The hourly dataset represents the zone-hour combinations, including
combinations with zero pickups. This is important because a zone with no
pickups in an hour is still a meaningful demand observation.

## 6. Data Preprocessing and Exploratory Data Analysis

The raw trip data was prepared by parsing pickup timestamps, selecting
valid records in the intended period, identifying pickup zones, and
aggregating trips by pickup zone and hour. The taxi zone lookup file was
used to associate zone IDs with zone names and borough information.

The resulting hourly dataset was saved as:

`data/processed/complete_hourly_zone_demand_2026.parquet`

Exploratory analysis examined demand distributions, hourly patterns,
weekday and monthly patterns, and geographical differences across zones
and boroughs.

Selected findings from the completed analysis: - The dataset contains
33,579,231 pickup records after the stated date filtering. - Manhattan
accounts for the largest share of historical pickups in the prepared
analysis. - The highest historical pickup total among the listed zones
is Zone 237, Upper East Side South, with 1,479,906 pickups. - A
city-wide hourly peak was observed around 18:00 in the prepared
analysis.

These are descriptive findings from the selected dataset period, not
claims about all NYC transportation activity.

## 7. Feature Engineering

The target variable is `pickup_demand`, representing the number of
pickups for a zone in an hour.

The engineered predictors include: - Zone identifier: `pickup_zone` -
Calendar features: hour, day, day of week, month, day of year, week of
year and weekend indicator - Lag features: `lag_1`, `lag_24`,
`lag_168` - Rolling features: `rolling_mean_3`, `rolling_mean_24`,
`rolling_mean_168` - Cyclical time features: `hour_sin`, `hour_cos`,
`day_sin`, `day_cos` - Zone statistics: `zone_avg_demand`,
`zone_std_demand`

Lag and rolling features were shifted so that the target hour's demand
was not included in its own predictors. Zone-level statistics were
constructed using past observations. Rows with unavailable 168-hour lag
values were removed, resulting in 44,016 rows being dropped.

The final feature dataset contained **1,672,346 rows and 22 columns**.

## 8. Train, Validation and Test Strategy

A chronological split was used to respect the time order of the
observations and reduce the risk of training on future observations when
evaluating earlier periods.

  Split        Period                          Rows
  ------------ ------------------------ -----------
  Training     January--June 2026         1,093,850
  Validation   July 2026                    194,928
  Testing      August--September 2026       383,568

An OrdinalEncoder was used for the zone identifier. The final model was
HistGradientBoostingRegressor.

## 9. Machine Learning Model and Evaluation

### Baseline

A lag-24 baseline was evaluated for comparison.

### Selected model

**HistGradientBoostingRegressor** was selected as the final regression
model. It learns non-linear relationships between temporal, historical
and zone-level features and the hourly pickup-demand target.

### Test results

  Model                                MAE      RMSE       R²
  ------------------------------- -------- --------- --------
  Lag-24 baseline                   5.9957   20.4815   0.8454
  HistGradientBoostingRegressor     3.5001   10.0770   0.9626

The final model reduced test MAE by approximately **41.6%** and RMSE by
approximately **50.8%** compared with the baseline.

-   **MAE** measures the average absolute difference between actual and
    predicted demand.
-   **RMSE** penalizes larger errors more strongly than MAE.
-   **R²** measures the proportion of target variance explained by the
    model on the evaluated test set. It is not the same as a percentage
    accuracy score.

Model artifacts: - `models/hist_gradient_boosting_model.pkl` -
`models/zone_encoder.pkl`

## 10. Prediction Output

The prepared model generates predictions for 262 taxi zones for
**2026-10-01 00:00**.

Selected output: - Zone ID: 237 - Zone name: Upper East Side South -
Borough: Manhattan - Raw predicted demand: approximately 96.52 - Rounded
predicted pickups: 97

The sum of the rounded zone predictions shown in the dashboard/API is
3,801. Aggregating rounded zone values can differ slightly from summing
unrounded predictions.

Prediction files: -
`data/processed/predictions/zone_demand_predictions.csv` -
`data/processed/predictions/zone_demand_predictions.parquet`

## 11. System Architecture

The system has five main layers:

1.  **Data layer:** NYC TLC Yellow Taxi Parquet files and taxi zone
    lookup.
2.  **Data science layer:** preprocessing, aggregation, EDA, feature
    engineering, chronological splitting and model training.
3.  **Model layer:** saved HistGradientBoostingRegressor and zone
    encoder used for inference.
4.  **Backend layer:** FastAPI loads prepared data and model artifacts
    and exposes REST endpoints.
5.  **Presentation and AI layer:** Streamlit consumes the API and
    displays analytics; Ollama hosts a local language model used by the
    chatbot.

### High-level workflow

`NYC TLC data → preprocessing → hourly zone demand → feature engineering → model training/evaluation → saved model → FastAPI → Streamlit dashboard`

The chatbot sends project-related questions to the local Ollama service
and uses project context prepared by the backend. The language model
provides natural-language responses; its generated explanations should
be treated as assistant output, not as independently validated
statistical analysis.

## 12. Backend Development

The backend is implemented with FastAPI and served locally using
Uvicorn.

Base URL during local development: `http://127.0.0.1:8000`

Swagger documentation: `http://127.0.0.1:8000/docs`

Verified endpoints include:

  ------------------------------------------------------------------------------------
  Method                  Endpoint                             Purpose
  ----------------------- ------------------------------------ -----------------------
  GET                     `/`                                  API status

  GET                     `/predict/{zone_id}`                 Prediction for a zone

  GET                     `/zones`                             List available zones

  GET                     `/top-zones?limit=10`                Highest
                                                               predicted-demand zones

  GET                     `/borough-summary`                   Borough-level
                                                               prediction summary

  GET                     `/demand-statistics`                 Overall prediction
                                                               statistics

  GET                     `/zone-history/{zone_id}?limit=24`   Recent historical zone
                                                               demand

  GET                     `/prediction-comparison/{zone_id}`   Historical average vs
                                                               predicted demand

  POST                    `/ai/chat`                           AI chatbot response

  POST                    `/ai/chat-stream`                    Streaming AI chatbot
                                                               response
  ------------------------------------------------------------------------------------

The invalid zone test returned HTTP 404 as expected. The listed core
endpoints were exercised during project verification.

## 13. Streamlit Dashboard

The Streamlit dashboard provides seven main sections:

1.  **Overview:** city-wide KPIs and borough summary.
2.  **Zone Predictions:** predicted demand for a selected zone.
3.  **Top Demand Zones:** ranking of zones by predicted demand.
4.  **Borough Analysis:** comparison across borough categories.
5.  **Zone History:** historical hourly demand for a selected zone.
6.  **Prediction Comparison:** compares predicted demand with historical
    statistics.
7.  **AI Chatbot:** asks questions about the project and its outputs
    using a local language model.

The dashboard communicates with the FastAPI backend. It is an
interactive analytical interface, not a live traffic-control system.

## 14. Local AI Chatbot

The chatbot uses Ollama to run a language model locally. The configured
model in the project is `qwen2.5:1.5b`. A local model avoids the need
for a paid hosted LLM API for the chatbot workflow.

The chatbot is intended to answer questions using compact project
context, such as zone predictions, historical demand and borough-level
summaries. The backend exposes both regular and streaming chat routes.

**Known improvement area:** response start time can be slow on the
available local hardware. Speed optimization is still a pending
refinement. The chatbot is functional, but its latency should be
described honestly during demonstration.

The chatbot is not the forecasting model. The machine-learning regressor
produces numerical demand predictions; the LLM converts available
project context into natural-language answers.

## 15. Software and Technologies

  Technology             Role
  ---------------------- -----------------------------------------
  Python                 Main programming language
  Pandas                 Data processing and aggregation
  NumPy                  Numerical operations
  Scikit-learn           Model training, encoding and evaluation
  Joblib                 Saving/loading model artifacts
  PyArrow                Parquet data support
  FastAPI                REST API backend
  Uvicorn                Local ASGI server
  Streamlit              Interactive dashboard
  Plotly                 Dashboard charts
  Requests               HTTP communication with backend/Ollama
  Ollama                 Local LLM runtime
  Qwen 2.5 1.5B          Local chatbot language model
  Matplotlib / Seaborn   Exploratory visualizations where used

## 16. Local Setup and Execution

### Prerequisites

-   Python environment compatible with the project's installed
    dependencies (the project was developed in a Python 3.10 virtual
    environment).
-   Project files, processed data and saved model artifacts.
-   Ollama installed locally, with `qwen2.5:1.5b` available for chatbot
    functionality.

### Install dependencies

From the project root, activate the virtual environment and install the
requirements file:

``` powershell
.\venv\Scripts\activate
python -m pip install -r requirements.txt
```

If `requirements.txt` has not yet been generated, create it from the
working environment:

``` powershell
python -m pip freeze > requirements.txt
```

### Start Ollama

Ensure Ollama is running and the configured model is available:

``` powershell
ollama pull qwen2.5:1.5b
ollama run qwen2.5:1.5b
```

### Start FastAPI

Open a terminal in the project root:

``` powershell
.\venv\Scripts\activate
python -m uvicorn backend.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to inspect the API.

### Start Streamlit

Open a second terminal in the same project root:

``` powershell
.\venv\Scripts\activate
python -m streamlit run dashboard/app.py
```

Keep the backend and dashboard terminals running while using the
application.

## 17. Project Verification

The following core workflows were checked during final testing:

-   API root and zone listing.
-   Valid zone prediction and invalid zone handling.
-   Top predicted-demand zones.
-   Borough summary and overall demand statistics.
-   Historical hourly demand for a zone.
-   Historical-versus-predicted comparison.
-   Regular and streaming AI chat routes.
-   All seven dashboard sections, including the chatbot interface.

These checks confirm the tested local workflows. They do not constitute
a full production security, load, deployment or all-edge-case test.

## 18. Conclusion

The project demonstrates an end-to-end data-science application for
hourly taxi pickup-demand prediction by NYC taxi zone. It transforms
large trip-level records into a structured hourly dataset, performs
temporal feature engineering, evaluates a machine-learning model using
chronological splits, and makes the results accessible through a FastAPI
backend and Streamlit dashboard. A local LLM adds a conversational
interface for project-related questions.

The selected model outperformed the lag-24 baseline on the prepared test
set. The system provides a foundation for further experiments in urban
mobility demand analysis while remaining limited to the dataset, zones
and forecast setup implemented in this project.

## 19. Future Improvements

-   Optimize local chatbot time-to-first-token and response latency.
-   Evaluate additional forecasting models and compare them on the same
    chronological split.
-   Add repeated backtesting across multiple forecast dates.
-   Incorporate newer verified taxi data and automate data refreshes.
-   Add deployment configuration, logging, monitoring and stronger API
    validation.
-   Explore weather, public events and other external features where
    reliable data is available.
-   Add map-based zone visualization and carefully validate geographical
    outputs.

## 20. References

-   NYC Taxi & Limousine Commission (TLC), Trip Record Data:
    https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
-   Scikit-learn documentation: https://scikit-learn.org/stable/
-   FastAPI documentation: https://fastapi.tiangolo.com/
-   Streamlit documentation: https://docs.streamlit.io/
-   Ollama documentation: https://ollama.com/

------------------------------------------------------------------------

## Repository Structure

The following is a logical overview of the project files referenced in
this documentation. Confirm the exact local folder contents before
publishing the repository.

``` text
Smart_City_Traffic_Prediction/
├── backend/
│   └── main.py
├── dashboard/
│   ├── app.py
│   └── ui_style.py
├── data/
│   ├── raw/
│   │   └── taxi_zone_lookup.csv
│   └── processed/
│       ├── complete_hourly_zone_demand_2026.parquet
│       └── predictions/
│           ├── zone_demand_predictions.csv
│           └── zone_demand_predictions.parquet
├── models/
│   ├── hist_gradient_boosting_model.pkl
│   └── zone_encoder.pkl
├── requirements.txt
└── README.md
```

> **Before submission/publication:** add the real team details,
> supervisor, course, screenshots, final dependency file and any
> required institutional formatting. Do not upload large raw taxi
> Parquet files or virtual-environment folders to GitHub unless
> specifically required.
