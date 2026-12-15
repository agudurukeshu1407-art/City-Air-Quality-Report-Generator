import streamlit as st
import pandas as pd
import os
import re
from dotenv import load_dotenv
from groq import Groq


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="City Air Quality Report Generator",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 City Air Quality Report Generator")
st.write("Monitor, analyse and compare air quality across Indian cities.")

st.divider()


# ==========================================
# 2. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()


def get_groq_api_key():

    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    return api_key


# ==========================================
# 3. GENERATE AI REPORT
# ==========================================

def generate_ai_report(report_data):

    api_key = get_groq_api_key()

    if not api_key:
        raise ValueError(
            "Groq API key not found. Check your .env or secrets.toml file."
        )

    # Read prompt file
    with open("prompts/prompts.md", "r", encoding="utf-8") as file:
        prompt_template = file.read()

    # Insert statistics into the prompt
    prompt = prompt_template.format(**report_data)

    # Add an additional strict category instruction
    prompt += f"""

IMPORTANT FINAL AQI CATEGORY INSTRUCTION:

The authoritative AQI category calculated by Pandas is:
{report_data["aqi_category"]}

You MUST include this exact line in your report:

AQI Category: {report_data["aqi_category"]}

Do not replace the category with another word or synonym.
Do not change the supplied category.
"""

    # Connect to Groq
    client = Groq(api_key=api_key)

    # Send request to AI
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=3000,
        reasoning_effort="low"
    )

    return response.choices[0].message.content or ""


# ==========================================
# 4. VALIDATE AI REPORT
# ==========================================

def validate_ai_report(report, expected_category):

    if not report or not report.strip():
        return False

    # Remove Markdown formatting
    clean_report = re.sub(r"[*_`#]", "", report)

    # Require the exact labelled AQI category line
    pattern = (
        r"(?im)^\s*AQI\s+Category\s*:\s*"
        + re.escape(expected_category)
        + r"\s*$"
    )

    return bool(
        re.search(pattern, clean_report)
    )


# ==========================================
# 5. LOAD DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv("data/air_quality.csv")

    # Check required columns
    required_columns = [
        "date",
        "city",
        "pm25",
        "pm10",
        "no2",
        "aqi"
    ]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing dataset columns: {missing_columns}"
        )

    df["date"] = pd.to_datetime(df["date"])

    df["aqi"] = pd.to_numeric(
        df["aqi"],
        errors="coerce"
    )

    # Calculate AQI categories using Pandas
    bins = [-1, 50, 100, 200, 300, 400, 500]

    categories = [
        "Good",
        "Satisfactory",
        "Moderate",
        "Poor",
        "Very Poor",
        "Severe"
    ]

    df["aqi_category"] = pd.cut(
        df["aqi"],
        bins=bins,
        labels=categories
    )

    return df


# ==========================================
# 6. MAIN APPLICATION
# ==========================================

try:

    df = load_data()

    # ======================================
    # DATASET OVERVIEW
    # ======================================

    st.header("Dataset Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Records", len(df))

    with col2:
        st.metric("Total Cities", df["city"].nunique())

    with col3:
        st.metric(
            "Average AQI",
            round(df["aqi"].mean(), 2)
        )

    st.divider()


    # ======================================
    # EXPLORE CITY DATA
    # ======================================

    st.header("Explore City Data")

    cities = sorted(df["city"].dropna().unique())

    selected_city = st.selectbox(
        "Select a city",
        cities
    )

    city_data = df[
        df["city"] == selected_city
    ].copy()

    st.subheader(
        f"Air Quality Data - {selected_city}"
    )

    st.metric(
        "Average City AQI",
        round(city_data["aqi"].mean(), 2)
    )

    st.dataframe(
        city_data,
        width="stretch"
    )


    # ======================================
    # WEEKLY AVERAGE AQI
    # ======================================

    st.divider()

    st.header("Weekly Average AQI")

    weekly_data = city_data.copy()

    weekly_data["week"] = (
        weekly_data["date"].dt.isocalendar().week
    )

    weekly_avg = (
        weekly_data.groupby("week")["aqi"]
        .mean()
        .round(2)
        .reset_index()
    )

    st.subheader(
        f"Weekly AQI - {selected_city}"
    )

    st.dataframe(
        weekly_avg,
        width="stretch",
        hide_index=True
    )

    st.subheader("Weekly AQI Trend")

    st.line_chart(
        weekly_avg.set_index("week")["aqi"]
    )


    # ======================================
    # BEST AND WORST AIR QUALITY DAYS
    # ======================================

    st.divider()

    st.header("Best and Worst Air Quality Days")

    if not city_data.empty:

        best_day = city_data.loc[
            city_data["aqi"].idxmin()
        ]

        worst_day = city_data.loc[
            city_data["aqi"].idxmax()
        ]

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("🌿 Best Air Quality Day")

            st.metric(
                "Lowest AQI",
                int(best_day["aqi"])
            )

            st.write(
                "Date:",
                best_day["date"].strftime("%d-%m-%Y")
            )

        with col2:

            st.subheader("⚠️ Worst Air Quality Day")

            st.metric(
                "Highest AQI",
                int(worst_day["aqi"])
            )

            st.write(
                "Date:",
                worst_day["date"].strftime("%d-%m-%Y")
            )


    # ======================================
    # AQI CATEGORY DISTRIBUTION
    # ======================================

    st.divider()

    st.subheader("AQI Category Distribution")

    category_counts = (
        city_data["aqi_category"]
        .value_counts()
        .reindex(
            [
                "Good",
                "Satisfactory",
                "Moderate",
                "Poor",
                "Very Poor",
                "Severe"
            ],
            fill_value=0
        )
    )

    st.bar_chart(category_counts)


    # ======================================
    # COMPARE TWO CITIES
    # ======================================

    st.divider()

    st.header("Compare Two Cities")

    col1, col2 = st.columns(2)

    with col1:

        city1 = st.selectbox(
            "Select First City",
            cities,
            index=0,
            key="city1"
        )

    with col2:

        city2 = st.selectbox(
            "Select Second City",
            cities,
            index=min(2, len(cities) - 1),
            key="city2"
        )

    avg1 = None
    avg2 = None

    if city1 == city2:

        st.warning(
            "Please select two different cities."
        )

    else:

        avg1 = df[
            df["city"] == city1
        ]["aqi"].mean()

        avg2 = df[
            df["city"] == city2
        ]["aqi"].mean()

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                f"{city1} Average AQI",
                round(avg1, 2)
            )

        with col2:

            st.metric(
                f"{city2} Average AQI",
                round(avg2, 2)
            )

        if avg1 < avg2:

            st.success(
                f"{city1} has better average air quality than {city2}."
            )

        elif avg2 < avg1:

            st.success(
                f"{city2} has better average air quality than {city1}."
            )

        else:

            st.info(
                "Both cities have the same average AQI."
            )

        comparison_data = pd.DataFrame({
            "City": [city1, city2],
            "Average AQI": [
                round(avg1, 2),
                round(avg2, 2)
            ]
        })

        st.subheader("City AQI Comparison")

        st.bar_chart(
            comparison_data.set_index("City")
        )


    # ======================================
    # GENERATE AI REPORT
    # ======================================

    st.divider()

    st.header("AI Weekly Air Quality Report")

    st.write(
        "Generate a public-friendly weekly air-quality report using Groq AI."
    )

    if avg1 is not None and avg2 is not None:

        # Select reporting week for first city
        report_city_data = df[
            df["city"] == city1
        ].copy()

        report_city_data["week"] = (
            report_city_data["date"]
            .dt.isocalendar().week
        )

        available_weeks = sorted(
            report_city_data["week"].unique()
        )

        selected_week = st.selectbox(
            f"Select reporting week for {city1}",
            available_weeks
        )

        report_week_data = report_city_data[
            report_city_data["week"] == selected_week
        ]

        # Calculate weekly average
        weekly_average = round(
            report_week_data["aqi"].mean(),
            2
        )

        # Calculate weekly AQI category using Pandas
        bins = [-1, 50, 100, 200, 300, 400, 500]

        categories = [
            "Good",
            "Satisfactory",
            "Moderate",
            "Poor",
            "Very Poor",
            "Severe"
        ]

        category_result = pd.cut(
            [weekly_average],
            bins=bins,
            labels=categories
        )[0]

        if pd.isna(category_result):

            st.error(
                "Unable to calculate AQI category. "
                "Check whether the weekly AQI is between 0 and 500."
            )

        else:

            aqi_category = str(category_result)

            # Find best and worst days within selected week
            best_week_day = report_week_data.loc[
                report_week_data["aqi"].idxmin()
            ]

            worst_week_day = report_week_data.loc[
                report_week_data["aqi"].idxmax()
            ]

            # Calculate first and second city averages
            first_city_average = round(avg1, 2)
            second_city_average = round(avg2, 2)

            # Calculate weekly pollutant averages
            pm25_average = round(
                report_week_data["pm25"].mean(), 2
            )

            pm10_average = round(
                report_week_data["pm10"].mean(), 2
            )

            no2_average = round(
                report_week_data["no2"].mean(), 2
            )

            # Prepare information for AI
            report_data = {

                "city": city1,

                "week": int(selected_week),

                "weekly_average": weekly_average,

                "aqi_category": aqi_category,

                "best_day": best_week_day["date"].strftime(
                    "%d-%m-%Y"
                ),

                "best_aqi": int(best_week_day["aqi"]),

                "worst_day": worst_week_day["date"].strftime(
                    "%d-%m-%Y"
                ),

                "worst_aqi": int(worst_week_day["aqi"]),

                "first_city_average": first_city_average,

                "city_average": first_city_average,

                "second_city": city2,

                "second_city_average": second_city_average,

                "pm25_average": pm25_average,

                "pm10_average": pm10_average,

                "no2_average": no2_average
            }

            # Display report information
            st.write(
                f"Reporting city: **{city1}**"
            )

            st.write(
                f"Reporting week: **{selected_week}**"
            )

            st.write(
                f"Weekly average AQI: **{weekly_average}**"
            )

            st.write(
                f"Pandas AQI category: **{aqi_category}**"
            )

            if st.button(
                "Generate AI Report",
                type="primary"
            ):

                try:

                    with st.spinner(
                        "Generating your air-quality report..."
                    ):

                        report = generate_ai_report(
                            report_data
                        )

                        # Validate AI report
                        is_valid = validate_ai_report(
                            report,
                            aqi_category
                        )

                        if is_valid:

                            st.success(
                                "AI report generated successfully!"
                            )

                            st.subheader(
                                "Weekly Air Quality Report"
                            )

                            st.write(report)

                            # Download report
                            st.download_button(
                                label="Download AI Report",
                                data=report,
                                file_name="weekly_air_quality_report.txt",
                                mime="text/plain"
                            )

                        else:

                            st.error(
                                "AI report rejected. "
                                "The exact Pandas AQI category line "
                                "was missing or incorrect."
                            )

                            # Show response for debugging
                            with st.expander("View AI response for debugging"):
                                st.text(report)

                except Exception as e:

                    st.error(
                        f"Unable to generate AI report: {e}"
                    )

    else:

        st.info(
            "Select two different cities to generate the AI report."
        )


    # ======================================
    # SUCCESS MESSAGE
    # ======================================

    st.divider()

    st.success(
        "AQI analysis completed successfully!"
    )


# ==========================================
# 7. ERROR HANDLING
# ==========================================

except FileNotFoundError:

    st.error(
        "Dataset or prompt file not found. "
        "Check data/air_quality.csv and prompts/prompts.md."
    )

except Exception as e:

    st.error(
        f"An error occurred: {e}"
    )
