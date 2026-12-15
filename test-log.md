
# City Air Quality Report Generator
# Software Testing Log

## 1. Testing Details

**Project Name:** City Air Quality Report Generator

**Testing Type:** Functional Testing

**Testing Tool:** Streamlit

**Programming Language:** Python

**Libraries Used:** Pandas, Streamlit, Groq

**Testing Date:** 16-12-2026

---

## 2. Test Cases

| Test ID | Test Description | Input / Condition | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC01 | Load valid CSV dataset | Valid air_quality.csv | Dataset loads successfully | Pending | Pending |
| TC02 | Display total records | Load dataset | Correct number of records displayed | Pending | Pending |
| TC03 | Display total cities | Load dataset | Correct number of unique cities displayed | Pending | Pending |
| TC04 | Select a city | Select Chennai | Chennai data displayed | Pending | Pending |
| TC05 | Calculate weekly average AQI | Select a reporting week | Correct weekly average calculated | Pending | Pending |
| TC06 | Calculate AQI category | AQI values from 0 to 500 | Correct AQI category assigned | Pending | Pending |
| TC07 | Find best air quality day | Valid city AQI data | Day with lowest AQI displayed | Pending | Pending |
| TC08 | Find worst air quality day | Valid city AQI data | Day with highest AQI displayed | Pending | Pending |
| TC09 | Compare two cities | Select Chennai and Bengaluru | Both city averages compared correctly | Pending | Pending |
| TC10 | Generate AI report | Valid city and week | AI report generated successfully | Pending | Pending |
| TC11 | Validate AI report category | AI response contains AQI category | Exact Pandas category is validated | Pending | Pending |
| TC12 | Download AI report | Click download button | Report downloads as a text file | Pending | Pending |
| TC13 | Missing CSV file | Remove or rename CSV temporarily | Clear file-not-found error displayed | Pending | Pending |
| TC14 | Missing AQI values | Dataset contains empty AQI values | Missing values handled safely | Pending | Pending |
| TC15 | AQI greater than 500 | AQI value is 501 | Invalid AQI category not assigned | Pending | Pending |
| TC16 | Same city selected twice | Select the same city twice | Warning message displayed | Pending | Pending |
| TC17 | Missing Groq API key | Remove API key temporarily | Clear API key error displayed | Pending | Pending |
| TC18 | Empty CSV file | CSV contains no records | Clear empty dataset error displayed | Pending | Pending |

---

## 3. Test Results Summary

| Description | Count |
|---|---:|
| Total Test Cases | 18 |
| Passed Test Cases | Pending |
| Failed Test Cases | Pending |
| Not Tested | 18 |

---

## 4. Testing Observations

1. The application should load air-quality data using Pandas.
2. Weekly average AQI should be calculated correctly.
3. AQI categories should follow the specified AQI ranges.
4. Best and worst air-quality days should be identified correctly.
5. Two cities should be compared using their average AQI.
6. Groq AI should generate a public-friendly weekly report.
7. The AI-generated AQI category should match the category calculated by Pandas.
8. The report should be available for download.
9. Invalid or missing data should be handled safely.
10. The application should display understandable error messages.

---

## 5. Testing Conclusion

The City Air Quality Report Generator is tested using functional test cases.

The testing process checks dataset loading, AQI calculations, weekly analysis, city comparison, AI report generation, report validation, and report downloading.

The application will be considered ready for deployment after all required test cases have been executed successfully and any identified errors have been corrected.
