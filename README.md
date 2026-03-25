#  Bangkok Supply Intelligence Dashboard
### An Interactive Market Analysis Tool for OTA Supply Operations

## Project Overview
This project is a functional Business Intelligence (BI) dashboard built with **Python** and **Streamlit**. It analyzes raw Airbnb data for the Bangkok market to identify supply gaps, pricing trends, and occupancy health.

The objective was to simulate the workflow of a **Supply Growth Analyst** at an Online Travel Agency (OTA) like Agoda, moving from "dirty" raw data to actionable strategic insights.

## Key Features
* **Data Normalization Engine:** A custom mapping pipeline that standardizes over 50 messy geographic strings into 6 strategic BTS/MRT-linked districts.
* **Outlier Management:** Filtering of "Ghost Data" (price points > ฿10,000) to ensure accurate market positioning.
* **Dynamic Market KPIs:** Real-time calculation of Average Daily Rate (ADR), Luxury Tier Supply %, and Estimated Occupancy.
* **Strategic Visualizations:** * **Volume vs. Pricing:** A scatter plot identifying market leaders and premium niches.
![Dashboard Preview](viz_scatter.png)
* **Occupancy Gap Analysis:** A bar chart revealing high-demand/low-supply zones.
![Dashboard Preview](viz_gap.png)
    
## Technical Stack
* **Language:** Python 3.9+
* **Framework:** Streamlit
* **Data Science:** Pandas (Data Cleaning & Aggregation)
* **Visualization:** Plotly Express (Interactive Charts)

## Strategic Insights (Bangkok Case Study)
* **The Sukhumvit Yield Leader:** Data confirms Sukhumvit as the primary revenue driver, maintaining high occupancy despite premium pricing.
* **Siam/Silom Capacity Limits:** High occupancy rates in these transit hubs suggest a "Supply Gap," indicating a need for aggressive property acquisition.
* **Old City Volume Play:** Identified as the primary budget alternative, capturing volume that Sukhumvit "prices out."

## Data Source & Attribution
The dataset used in this analysis is sourced from **[Inside Airbnb](https://insideairbnb.com/get-the-data/)**, a mission-driven project that provides data that quantifies the impact of short-term rentals on housing and residential communities.

* **Region:** Bangkok, Thailand
* **Data Context:** The `listings.csv` file includes publicly available information from the Airbnb site, including location coordinates, pricing, and availability.
* **Disclaimer:** This project is for portfolio purposes only and utilizes the data under the Creative Commons CC0 1.0 Universal (CC0 1.0) "Public Domain Dedication" license.

## Lessons Learned & Technical Challenges
* **The "Dirty Data" Hurdle:** Raw neighbourhood strings contained full addresses and postal codes. I solved this by building a custom Python function using keyword matching to consolidate data into 6 high-value strategic districts.
* **Statistical Noise:** One-off luxury listings (฿30k+) skewed the market average. Implementing a price ceiling of ฿10,000 allowed for a realistic "Competitive Set" analysis.
* **Visualization Hierarchy:** I learned that while "Room Type" was a valid metric, "Occupancy vs. Price" provided more actionable intelligence for a Supply Growth analysis.

## Installation & Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/alexander-taylor-ops/bangkok-supply-analysis.git](https://github.com/alexander-taylor-ops/bangkok-supply-analysis.git)