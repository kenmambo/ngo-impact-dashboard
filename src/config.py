"""Configuration settings for the NGO Impact Dashboard."""

import os
from typing import Dict, List

# SDG Goals Configuration
SDG_GOALS = {
    1: "No Poverty",
    2: "Zero Hunger", 
    3: "Good Health and Well-being",
    4: "Quality Education",
    5: "Gender Equality",
    6: "Clean Water and Sanitation",
    7: "Affordable and Clean Energy",
    8: "Decent Work and Economic Growth",
    9: "Industry, Innovation and Infrastructure",
    10: "Reduced Inequalities",
    11: "Sustainable Cities and Communities",
    12: "Responsible Consumption and Production",
    13: "Climate Action",
    14: "Life Below Water",
    15: "Life on Land",
    16: "Peace, Justice and Strong Institutions",
    17: "Partnerships for the Goals"
}

# Default KPIs for common NGO sectors
DEFAULT_KPIS = {
    "education": [
        "Students enrolled",
        "Graduation rate",
        "Literacy improvement",
        "Teacher training sessions"
    ],
    "health": [
        "Patients treated",
        "Vaccination coverage",
        "Health screenings conducted",
        "Community health workers trained"
    ],
    "environment": [
        "Trees planted",
        "Carbon footprint reduced",
        "Waste recycled",
        "Clean energy projects"
    ],
    "poverty": [
        "Families supported",
        "Income increase",
        "Microloans disbursed",
        "Job placements"
    ]
}

# Dashboard configuration
DASHBOARD_CONFIG = {
    "title": "NGO Impact Measurement Dashboard",
    "theme": "light",
    "chart_colors": ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd"]
}