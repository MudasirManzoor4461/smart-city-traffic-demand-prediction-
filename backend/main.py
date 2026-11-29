
from fastapi import FastAPI, HTTPException
from pathlib import Path
import pandas as pd
import numpy as np
import joblib
import requests
from pydantic import BaseModel, Field
import json
import threading
from fastapi.responses import StreamingResponse

# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_PATH = Path(__file__).resolve().parent.parent

MODEL_PATH = PROJECT_PATH / "models"
PROCESSED_PATH = PROJECT_PATH / "data" / "processed"

MODEL_FILE = MODEL_PATH / "hist_gradient_boosting_model.pkl"
ENCODER_FILE = MODEL_PATH / "zone_encoder.pkl"

DATA_FILE = (
    PROCESSED_PATH /
    "complete_hourly_zone_demand_2026.parquet"
)

LOOKUP_FILE = (
    PROJECT_PATH /
    "data" /
    "raw" /
    "taxi_zone_lookup.csv"
)

PREDICTIONS_FILE = (
    PROCESSED_PATH /
    "predictions" /
    "zone_demand_predictions.parquet"
)


# ==========================================
# LOAD MACHINE LEARNING COMPONENTS
# ==========================================

loaded_model = joblib.load(MODEL_FILE)
loaded_encoder = joblib.load(ENCODER_FILE)

historical_df = pd.read_parquet(DATA_FILE)

historical_df["pickup_hour"] = pd.to_datetime(
    historical_df["pickup_hour"]
)

historical_df = historical_df.sort_values(
    ["pickup_zone", "pickup_hour"]
).reset_index(drop=True)


# ==========================================
# LOAD NYC TAXI ZONE INFORMATION
# ==========================================

zone_lookup = pd.read_csv(LOOKUP_FILE)

zone_lookup["Borough"] = (
    zone_lookup["Borough"].fillna("Unknown")
)

zone_lookup["Zone"] = (
    zone_lookup["Zone"].fillna("Unknown Zone")
)


# ==========================================
# LOAD SAVED PREDICTIONS
# ==========================================

if not PREDICTIONS_FILE.exists():
    raise FileNotFoundError(
        f"Prediction file not found: {PREDICTIONS_FILE}"
    )

predictions_df = pd.read_parquet(PREDICTIONS_FILE)

predictions_df["Borough"] = (
    predictions_df["Borough"].fillna("Unknown")
)

predictions_df["Zone"] = (
    predictions_df["Zone"].fillna("Unknown Zone")
)


print("Machine Learning Model Loaded Successfully!")
print("Historical Dataset Loaded Successfully!")
print("Zone Lookup Loaded Successfully!")
print("Saved Predictions Loaded Successfully!")

print(
    "Total Historical Zones:",
    historical_df["pickup_zone"].nunique()
)

print(
    "Total Prediction Records:",
    len(predictions_df)
)


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="Smart City Traffic Demand Prediction API",
    description=(
        "API for predicting hourly taxi pickup demand "
        "across NYC taxi zones using Machine Learning."
    ),
    version="1.0.0"
)


# ==========================================
# PREDICTION FUNCTION
# ==========================================

def predict_zone_demand(zone_id: int):

    zone_history = historical_df[
        historical_df["pickup_zone"] == zone_id
    ].copy()

    zone_history = zone_history.sort_values(
        "pickup_hour"
    )

    if len(zone_history) < 168:
        raise ValueError(
            f"Insufficient historical data for zone {zone_id}"
        )

    demand = zone_history["pickup_demand"].values

    last_time = zone_history["pickup_hour"].iloc[-1]

    prediction_time = (
        last_time + pd.Timedelta(hours=1)
    )

    hour = prediction_time.hour
    day = prediction_time.day
    day_of_week = prediction_time.day_of_week
    month = prediction_time.month
    day_of_year = prediction_time.day_of_year
    week_of_year = prediction_time.isocalendar().week

    is_weekend = int(day_of_week >= 5)

    # Lag Features
    lag_1 = demand[-1]
    lag_24 = demand[-24]
    lag_168 = demand[-168]

    # Rolling Mean Features
    rolling_mean_3 = demand[-3:].mean()
    rolling_mean_24 = demand[-24:].mean()
    rolling_mean_168 = demand[-168:].mean()

    # Cyclical Time Features
    hour_sin = np.sin(
        2 * np.pi * hour / 24
    )

    hour_cos = np.cos(
        2 * np.pi * hour / 24
    )

    day_sin = np.sin(
        2 * np.pi * day / 7
    )

    day_cos = np.cos(
        2 * np.pi * day / 7
    )

    # Zone Statistics
    zone_avg_demand = demand.mean()
    zone_std_demand = demand.std(ddof=1)

    # Prepare Model Features
    features = pd.DataFrame([{
        "pickup_zone": zone_id,
        "hour": hour,
        "day": day,
        "day_of_week": day_of_week,
        "month": month,
        "day_of_year": day_of_year,
        "week_of_year": week_of_year,
        "is_weekend": is_weekend,
        "lag_1": lag_1,
        "lag_24": lag_24,
        "lag_168": lag_168,
        "rolling_mean_3": rolling_mean_3,
        "rolling_mean_24": rolling_mean_24,
        "rolling_mean_168": rolling_mean_168,
        "hour_sin": hour_sin,
        "hour_cos": hour_cos,
        "day_sin": day_sin,
        "day_cos": day_cos,
        "zone_avg_demand": zone_avg_demand,
        "zone_std_demand": zone_std_demand
    }])

    # Encode Zone ID
    features["pickup_zone"] = (
        loaded_encoder.transform(
            features[["pickup_zone"]]
        ).ravel()
    )

    # Model Prediction
    raw_prediction = loaded_model.predict(
        features
    )[0]

    predicted_demand = max(
        0,
        int(round(raw_prediction))
    )

    return {
        "zone_id": zone_id,
        "prediction_time": prediction_time.isoformat(),
        "predicted_demand": predicted_demand,
        "raw_prediction": float(raw_prediction)
    }


# ==========================================
# HOME ENDPOINT
# ==========================================

@app.get("/")
def home():

    return {
        "message": "Smart City Traffic Demand Prediction API",
        "status": "running",
        "version": "1.0.0",
        "model": "HistGradientBoostingRegressor",
        "total_zones": int(
            historical_df["pickup_zone"].nunique()
        )
    }


# ==========================================
# PREDICTION ENDPOINT
# ==========================================

@app.get("/predict/{zone_id}")
def predict_demand_api(zone_id: int):

    available_zones = historical_df[
        "pickup_zone"
    ].unique()

    if zone_id not in available_zones:
        raise HTTPException(
            status_code=404,
            detail=f"Zone ID {zone_id} not found."
        )

    try:

        result = predict_zone_demand(zone_id)

        zone_info = zone_lookup[
            zone_lookup["LocationID"] == zone_id
        ]

        if zone_info.empty:

            borough = "Unknown"
            zone_name = "Unknown Zone"

        else:

            borough = zone_info.iloc[0]["Borough"]
            zone_name = zone_info.iloc[0]["Zone"]

        return {
            "status": "success",

            "zone_information": {
                "zone_id": zone_id,
                "zone_name": zone_name,
                "borough": borough
            },

            "prediction": {
                "prediction_time": result["prediction_time"],
                "predicted_demand": result["predicted_demand"],
                "raw_prediction": result["raw_prediction"]
            }
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ==========================================
# ALL ZONES ENDPOINT
# ==========================================

@app.get("/zones")
def get_all_zones():

    zones_df = zone_lookup[
        zone_lookup["LocationID"].isin(
            historical_df["pickup_zone"].unique()
        )
    ].copy()

    zones_df = zones_df.rename(
        columns={
            "LocationID": "zone_id",
            "Zone": "zone_name",
            "Borough": "borough"
        }
    )

    zones = zones_df[
        ["zone_id", "zone_name", "borough"]
    ].sort_values("zone_id")

    return {
        "status": "success",
        "total_zones": len(zones),
        "zones": zones.to_dict(orient="records")
    }


# ==========================================
# BOROUGH-WISE DEMAND SUMMARY ENDPOINT
# ==========================================

@app.get("/borough-summary")
def get_borough_summary():

    summary_df = (
        predictions_df.groupby("Borough")
        .agg(
            total_zones=("zone_id", "nunique"),
            total_predicted_pickups=("predicted_demand", "sum"),
            average_pickups_per_zone=("predicted_demand", "mean")
        )
        .reset_index()
        .sort_values(
            "total_predicted_pickups",
            ascending=False
        )
    )

    boroughs = []

    for _, row in summary_df.iterrows():

        boroughs.append({
            "borough": str(row["Borough"]),
            "total_zones": int(row["total_zones"]),
            "total_predicted_pickups": int(
                row["total_predicted_pickups"]
            ),
            "average_pickups_per_zone": round(
                float(row["average_pickups_per_zone"]), 2
            )
        })

    return {
        "status": "success",
        "prediction_time": str(
            predictions_df["prediction_time"].iloc[0]
        ),
        "total_predicted_pickups": int(
            predictions_df["predicted_demand"].sum()
        ),
        "total_boroughs": len(boroughs),
        "borough_summary": boroughs
    }


# ==========================================
# TOP DEMAND ZONES ENDPOINT
# ==========================================

@app.get("/top-zones")
def get_top_zones(limit: int = 10):

    if limit < 1 or limit > len(predictions_df):
        raise HTTPException(
            status_code=400,
            detail=(
                f"Limit must be between 1 and "
                f"{len(predictions_df)}."
            )
        )

    top_zones_df = (
        predictions_df
        .sort_values(
            "predicted_demand",
            ascending=False
        )
        .head(limit)
    )

    zones = []

    for _, row in top_zones_df.iterrows():

        zones.append({
            "zone_id": int(row["zone_id"]),
            "zone_name": str(row["Zone"]),
            "borough": str(row["Borough"]),
            "predicted_demand": int(
                row["predicted_demand"]
            )
        })

    return {
        "status": "success",
        "prediction_time": str(
            predictions_df["prediction_time"].iloc[0]
        ),
        "requested_limit": limit,
        "returned_zones": len(zones),
        "top_zones": zones
    }


# ==========================================
# DEMAND STATISTICS ENDPOINT
# ==========================================

@app.get("/demand-statistics")
def get_demand_statistics():

    demand = predictions_df["predicted_demand"]

    statistics = {
        "total_zones": int(
            predictions_df["zone_id"].nunique()
        ),

        "total_predicted_pickups": int(
            demand.sum()
        ),

        "average_demand_per_zone": round(
            float(demand.mean()), 2
        ),

        "median_demand": float(
            demand.median()
        ),

        "highest_demand": int(
            demand.max()
        ),

        "lowest_demand": int(
            demand.min()
        ),

        "highest_demand_zone": str(
            predictions_df.loc[
                demand.idxmax(), "Zone"
            ]
        ),

        "lowest_demand_zone": str(
            predictions_df.loc[
                demand.idxmin(), "Zone"
            ]
        ),

        "prediction_time": str(
            predictions_df["prediction_time"].iloc[0]
        )
    }

    return {
        "status": "success",
        "demand_statistics": statistics
    }


# ==========================================
# ZONE-WISE HISTORICAL DEMAND ENDPOINT
# ==========================================

@app.get("/zone-history/{zone_id}")
def get_zone_history(
    zone_id: int,
    limit: int = 24
):

    # Validate requested limit
    if limit < 1 or limit > 168:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 168 hours."
        )

    # Check whether zone exists
    available_zones = historical_df[
        "pickup_zone"
    ].unique()

    if zone_id not in available_zones:
        raise HTTPException(
            status_code=404,
            detail=f"Zone ID {zone_id} not found."
        )

    # Get historical records for selected zone
    zone_history = historical_df[
        historical_df["pickup_zone"] == zone_id
    ]

    zone_history = zone_history.sort_values(
        "pickup_hour"
    )

    # Get zone information
    zone_info = zone_lookup[
        zone_lookup["LocationID"] == zone_id
    ]

    if zone_info.empty:

        zone_name = "Unknown Zone"
        borough = "Unknown"

    else:

        zone_name = str(
            zone_info.iloc[0]["Zone"]
        )

        borough = str(
            zone_info.iloc[0]["Borough"]
        )

    # Calculate statistics using complete history
    total_records = len(zone_history)

    average_demand = float(
        zone_history["pickup_demand"].mean()
    )

    total_pickups = int(
        zone_history["pickup_demand"].sum()
    )

    # Return only the latest requested records
    recent_history = zone_history.tail(limit)

    history = []

    for _, row in recent_history.iterrows():

        history.append({
            "pickup_hour": row["pickup_hour"].isoformat(),
            "pickup_demand": int(
                row["pickup_demand"]
            )
        })

    return {
        "status": "success",

        "zone_information": {
            "zone_id": zone_id,
            "zone_name": zone_name,
            "borough": borough
        },

        "historical_statistics": {
            "total_records": total_records,
            "total_historical_pickups": total_pickups,
            "average_hourly_demand": round(
                average_demand, 2
            )
        },

        "requested_limit": limit,
        "returned_records": len(history),

        "historical_demand": history
    }



# ==========================================
# PREDICTION VS HISTORICAL COMPARISON API
# ==========================================

@app.get("/prediction-comparison/{zone_id}")
def get_prediction_comparison(zone_id: int):

    # Check whether zone exists
    available_zones = historical_df[
        "pickup_zone"
    ].unique()

    if zone_id not in available_zones:
        raise HTTPException(
            status_code=404,
            detail=f"Zone ID {zone_id} not found."
        )

    # Get zone information
    zone_info = zone_lookup[
        zone_lookup["LocationID"] == zone_id
    ]

    if zone_info.empty:
        zone_name = "Unknown Zone"
        borough = "Unknown"
    else:
        zone_name = str(zone_info.iloc[0]["Zone"])
        borough = str(zone_info.iloc[0]["Borough"])

    # Get historical demand
    zone_history = historical_df[
        historical_df["pickup_zone"] == zone_id
    ]

    total_historical_records = len(zone_history)

    average_historical_demand = float(
        zone_history["pickup_demand"].mean()
    )

    total_historical_pickups = int(
        zone_history["pickup_demand"].sum()
    )

    # Get latest historical demand
    latest_historical_demand = int(
        zone_history.sort_values(
            "pickup_hour"
        )["pickup_demand"].iloc[-1]
    )

    # Generate ML prediction
    try:
        prediction = predict_zone_demand(zone_id)

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    predicted_demand = prediction["predicted_demand"]

    # Compare prediction with historical average
    demand_difference = (
        predicted_demand - average_historical_demand
    )

    if average_historical_demand > 0:
        percentage_change = (
            demand_difference / average_historical_demand
        ) * 100
    else:
        percentage_change = None

    if demand_difference > 0:
        demand_trend = "Increase"
    elif demand_difference < 0:
        demand_trend = "Decrease"
    else:
        demand_trend = "No Change"

    return {
        "status": "success",

        "zone_information": {
            "zone_id": zone_id,
            "zone_name": zone_name,
            "borough": borough
        },

        "historical_demand": {
            "total_records": total_historical_records,
            "total_pickups": total_historical_pickups,
            "average_hourly_demand": round(
                average_historical_demand, 2
            ),
            "latest_historical_demand": latest_historical_demand,
            "last_historical_timestamp": str(
                zone_history["pickup_hour"].max()
            )
        },

        "machine_learning_prediction": {
            "prediction_time": prediction["prediction_time"],
            "predicted_demand": predicted_demand,
            "raw_prediction": prediction["raw_prediction"]
        },

        "demand_comparison": {
            "comparison_baseline": "Full historical average",
            "demand_difference": round(
                demand_difference, 2
            ),
            "percentage_change": (
                round(percentage_change, 2)
                if percentage_change is not None
                else None
            ),
            "demand_trend": demand_trend
        }
    }



# ==========================================
# LOCAL AI CHATBOT CONFIGURATION
# ==========================================

OLLAMA_URL = "http://localhost:11434/api/chat"

OLLAMA_MODEL = "qwen2.5:1.5b"


# ==========================================
# AI CHAT REQUEST MODEL
# ==========================================

class AIChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )

    zone_id: int | None = None


# ==========================================
# BUILD PROJECT CONTEXT FOR AI
# ==========================================

# Static project context is prepared once when FastAPI starts.
# This avoids repeating DataFrame groupby/sort operations for every chat message.
def _build_static_ai_context():
    demand = predictions_df["predicted_demand"]

    borough_summary = (
        predictions_df.groupby("Borough")
        .agg(
            total_zones=("zone_id", "nunique"),
            total_predicted_pickups=("predicted_demand", "sum"),
            average_pickups_per_zone=("predicted_demand", "mean")
        )
        .reset_index()
        .sort_values("total_predicted_pickups", ascending=False)
    )

    top_zones = predictions_df.nlargest(10, "predicted_demand")

    return {
        "project": {
            "name": "Smart City Traffic Demand Prediction",
            "city": "New York City",
            "data_source": "NYC Yellow Taxi",
            "data_period": "January to September 2026",
            "prediction_type": "Hourly zone-wise taxi pickup demand",
            "model": "HistGradientBoostingRegressor"
        },
        "dataset_statistics": {
            "total_zones": int(historical_df["pickup_zone"].nunique()),
            "total_historical_records": int(len(historical_df)),
            "total_historical_pickups": int(historical_df["pickup_demand"].sum())
        },
        "prediction_statistics": {
            "total_predicted_pickups": int(demand.sum()),
            "average_demand_per_zone": round(float(demand.mean()), 2),
            "highest_demand": int(demand.max()),
            "lowest_demand": int(demand.min()),
            "prediction_time": str(predictions_df["prediction_time"].iloc[0])
        },
        "borough_summary": borough_summary.round(2).to_dict(orient="records"),
        "top_10_zones": top_zones[
            ["zone_id", "Zone", "Borough", "predicted_demand"]
        ].to_dict(orient="records")
    }


STATIC_AI_CONTEXT = _build_static_ai_context()


def build_ai_context(zone_id=None):
    # Shallow copy prevents zone-specific data from changing the shared context.
    context = dict(STATIC_AI_CONTEXT)

    if zone_id is None:
        return context

    zone_rows = historical_df.loc[
        historical_df["pickup_zone"] == zone_id
    ]

    if zone_rows.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Zone ID {zone_id} not found."
        )

    # historical_df is already sorted by pickup_zone and pickup_hour at startup.
    zone_history = zone_rows
    zone_info = zone_lookup.loc[zone_lookup["LocationID"] == zone_id]

    if zone_info.empty:
        zone_name, borough = "Unknown Zone", "Unknown"
    else:
        zone_name = str(zone_info.iloc[0]["Zone"])
        borough = str(zone_info.iloc[0]["Borough"])

    demand_series = zone_history["pickup_demand"]

    context["selected_zone"] = {
        "zone_id": int(zone_id),
        "zone_name": zone_name,
        "borough": borough,
        "total_historical_records": int(len(zone_history)),
        "total_historical_pickups": int(demand_series.sum()),
        "average_hourly_demand": round(float(demand_series.mean()), 2),
        "latest_historical_timestamp": str(zone_history["pickup_hour"].iloc[-1])
    }

    recent = zone_history.tail(24)
    context["recent_24_hour_history"] = [
        {
            "pickup_hour": row.pickup_hour.isoformat(),
            "pickup_demand": int(row.pickup_demand)
        }
        for row in recent.itertuples(index=False)
    ]

    try:
        prediction = predict_zone_demand(zone_id)
        context["machine_learning_prediction"] = {
            "prediction_time": prediction["prediction_time"],
            "predicted_demand": prediction["predicted_demand"]
        }
    except ValueError as error:
        context["prediction_error"] = str(error)

    return context


# ==========================================
# LOCAL AI CHATBOT ENDPOINT
# ==========================================

@app.post("/ai/chat")
def ai_chat(request: AIChatRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # Build context from actual project data

    try:

        project_context = build_ai_context(
            request.zone_id
        )

    except HTTPException:

        raise

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Could not build project context: {str(error)}"
        )

    # --------------------------------------
    # AI System Instructions
    # --------------------------------------

    system_prompt = (
        "You are the Smart City project assistant. "
        "Answer clearly and briefly, usually in 2-5 sentences. "
        "Use supplied project context for project facts; never invent numbers. "
        "Distinguish historical taxi pickups from ML forecasts. "
        "This project predicts NYC Yellow Taxi pickups by zone, not all road traffic "
        "and not live traffic. If context lacks an answer, say so. "
        "Explain technical topics in simple language."
    )

    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    system_prompt
                    + "\\nPROJECT CONTEXT:\\n"
                    + str(project_context)
                )
            },
            {"role": "user", "content": question}
        ],
        "stream": False,
        "keep_alive": "30m",
        "options": {
            "temperature": 0.2,
            "num_ctx": 2048,
            "num_predict": 128
        }
    }

    # --------------------------------------
    # Send Request to Local Ollama
    # --------------------------------------

    try:

        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=180
        )

        response.raise_for_status()

        ai_result = response.json()

        answer = (
            ai_result
            .get("message", {})
            .get("content", "")
            .strip()
        )

        if not answer:

            raise HTTPException(
                status_code=502,
                detail="Ollama returned an empty AI response."
            )

        return {

            "status": "success",

            "model": OLLAMA_MODEL,

            "question": question,

            "zone_id": request.zone_id,

            "answer": answer

        }

    except requests.exceptions.Timeout:

        raise HTTPException(
            status_code=504,
            detail="Local AI model timed out. Please try again."
        )

    except requests.exceptions.ConnectionError:

        raise HTTPException(
            status_code=503,
            detail=(
                "Cannot connect to Ollama. "
                "Make sure Ollama is running."
            )
        )

    except requests.exceptions.RequestException as error:

        raise HTTPException(
            status_code=502,
            detail=f"Ollama API error: {str(error)}"
        )

# ==========================================================
# FAST AI CHAT (STREAMING)  -  PASTE THIS AT THE VERY END OF main.py
# Your old /ai/chat endpoint stays untouched.
#
# Why it is faster:
#   1. Streaming: first words appear in ~1-2 sec, text keeps flowing
#   2. Compact context: far fewer prompt tokens for the small model
#   3. Model is pre-loaded into memory when FastAPI starts
# ==========================================================

def _warmup_ollama():
    # Loads the model into RAM at startup so the first question is not slow
    try:
        requests.post(
            OLLAMA_URL,
            json={"model": OLLAMA_MODEL, "messages": [], "keep_alive": "60m"},
            timeout=120
        )
    except Exception:
        pass


threading.Thread(target=_warmup_ollama, daemon=True).start()

_ollama = requests.Session()


def build_compact_context(zone_id=None):
    s = STATIC_AI_CONTEXT

    context = {
        "project": s["project"],
        "prediction_statistics": s["prediction_statistics"],
        "borough_summary": s["borough_summary"],
        "top_5_zones": s["top_10_zones"][:5],
    }

    if zone_id is None:
        return context

    rows = historical_df.loc[historical_df["pickup_zone"] == zone_id]

    if rows.empty:
        raise HTTPException(
            status_code=404,
            detail=f"Zone ID {zone_id} not found."
        )

    info = zone_lookup.loc[zone_lookup["LocationID"] == zone_id]

    context["selected_zone"] = {
        "zone_id": int(zone_id),
        "zone_name": str(info.iloc[0]["Zone"]) if not info.empty else "Unknown Zone",
        "borough": str(info.iloc[0]["Borough"]) if not info.empty else "Unknown",
        "average_hourly_demand": round(float(rows["pickup_demand"].mean()), 2),
        "last_hour": str(rows["pickup_hour"].iloc[-1]),
        "last_24_hours_pickups": [int(x) for x in rows["pickup_demand"].tail(24)],
    }

    try:
        prediction = predict_zone_demand(zone_id)
        context["ml_prediction"] = {
            "time": prediction["prediction_time"],
            "predicted_demand": prediction["predicted_demand"],
        }
    except ValueError as error:
        context["prediction_error"] = str(error)

    return context


@app.post("/ai/chat-stream")
def ai_chat_stream(request: AIChatRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    context = build_compact_context(request.zone_id)

    system_prompt = (
        "You are the Smart City project assistant. "
        "Answer clearly and briefly, usually in 2-4 sentences. "
        "Use the project context for facts; never invent numbers. "
        "Distinguish historical taxi pickups from ML forecasts. "
        "This project predicts NYC Yellow Taxi pickups by zone, "
        "not all road traffic and not live traffic. "
        "If the context lacks the answer, say so.\n"
        "PROJECT CONTEXT: "
        + json.dumps(context, separators=(",", ":"), default=str)
    )

    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        "stream": True,
        "keep_alive": "60m",
        "options": {
            "temperature": 0.2,
            "num_ctx": 2048,
            "num_predict": 160
        }
    }

    def generate():
        try:
            with _ollama.post(
                OLLAMA_URL, json=payload, stream=True, timeout=180
            ) as response:

                response.raise_for_status()

                for line in response.iter_lines():

                    if not line:
                        continue

                    data = json.loads(line)

                    piece = data.get("message", {}).get("content", "")

                    if piece:
                        yield piece

                    if data.get("done"):
                        break

        except requests.exceptions.ConnectionError:
            yield "⚠️ Cannot connect to Ollama. Please make sure Ollama is running."

        except requests.exceptions.RequestException as error:
            yield f"⚠️ AI error: {error}"

    return StreamingResponse(
        generate(),
        media_type="text/plain; charset=utf-8"
    )