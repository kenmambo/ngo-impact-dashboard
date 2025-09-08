"""Sample data for testing the NGO Impact Dashboard."""

from datetime import datetime, timedelta
from src.data_models import NGOProfile, KPI, ImpactData, DataManager

def load_sample_data() -> DataManager:
    """Load sample data for demonstration purposes."""
    data_manager = DataManager()
    
    # Sample NGO Profile
    profile = NGOProfile(
        name="Green Future Foundation",
        sector="environment",
        sdg_goals=[13, 14, 15, 6],  # Climate Action, Life Below Water, Life on Land, Clean Water
        description="Dedicated to environmental conservation and sustainable development in East Africa",
        founded_year=2018,
        location="Nairobi, Kenya"
    )
    data_manager.set_ngo_profile(profile)
    
    # Sample KPIs
    kpis = [
        KPI(
            name="Trees Planted",
            description="Number of trees planted in reforestation projects",
            unit="trees",
            target_value=10000,
            sdg_alignment=[13, 15]
        ),
        KPI(
            name="Families with Clean Water Access",
            description="Families provided with access to clean water sources",
            unit="families",
            target_value=500,
            sdg_alignment=[6]
        ),
        KPI(
            name="Community Members Trained",
            description="Community members trained in environmental conservation",
            unit="people",
            target_value=1000,
            sdg_alignment=[13, 15]
        ),
        KPI(
            name="Waste Recycled",
            description="Amount of waste recycled through community programs",
            unit="kg",
            target_value=5000,
            sdg_alignment=[13]
        )
    ]
    
    for kpi in kpis:
        data_manager.add_kpi(kpi)
    
    # Sample impact data (last 6 months)
    base_date = datetime.now() - timedelta(days=180)
    
    # Trees Planted data
    trees_data = [
        (base_date + timedelta(days=30), 1200, 150, "Kibera Forest Project"),
        (base_date + timedelta(days=60), 1800, 200, "Mount Kenya Reforestation"),
        (base_date + timedelta(days=90), 2200, 180, "Coastal Mangrove Restoration"),
        (base_date + timedelta(days=120), 1500, 120, "Urban Tree Planting"),
        (base_date + timedelta(days=150), 2000, 250, "School Tree Program"),
        (base_date + timedelta(days=180), 1800, 200, "Community Forest Initiative")
    ]
    
    for date, value, beneficiaries, location in trees_data:
        data_manager.add_impact_data(ImpactData(
            kpi_name="Trees Planted",
            value=value,
            date=date,
            location=location,
            beneficiaries=beneficiaries
        ))
    
    # Clean Water Access data
    water_data = [
        (base_date + timedelta(days=45), 45, 45, "Turkana County"),
        (base_date + timedelta(days=75), 38, 38, "Marsabit County"),
        (base_date + timedelta(days=105), 52, 52, "Kajiado County"),
        (base_date + timedelta(days=135), 41, 41, "Samburu County"),
        (base_date + timedelta(days=165), 48, 48, "West Pokot County")
    ]
    
    for date, value, beneficiaries, location in water_data:
        data_manager.add_impact_data(ImpactData(
            kpi_name="Families with Clean Water Access",
            value=value,
            date=date,
            location=location,
            beneficiaries=beneficiaries * 5  # Assuming 5 people per family
        ))
    
    # Community Training data
    training_data = [
        (base_date + timedelta(days=20), 85, 85, "Environmental Workshop - Nairobi"),
        (base_date + timedelta(days=50), 92, 92, "Sustainable Farming Training"),
        (base_date + timedelta(days=80), 78, 78, "Waste Management Seminar"),
        (base_date + timedelta(days=110), 105, 105, "Climate Change Awareness"),
        (base_date + timedelta(days=140), 88, 88, "Conservation Leadership Program"),
        (base_date + timedelta(days=170), 95, 95, "Youth Environmental Champions")
    ]
    
    for date, value, beneficiaries, notes in training_data:
        data_manager.add_impact_data(ImpactData(
            kpi_name="Community Members Trained",
            value=value,
            date=date,
            beneficiaries=beneficiaries,
            notes=notes
        ))
    
    # Waste Recycled data
    waste_data = [
        (base_date + timedelta(days=30), 450, 200, "Plastic Recycling Drive"),
        (base_date + timedelta(days=60), 520, 180, "E-waste Collection"),
        (base_date + timedelta(days=90), 380, 150, "Paper Recycling Program"),
        (base_date + timedelta(days=120), 610, 220, "Community Clean-up"),
        (base_date + timedelta(days=150), 490, 190, "School Recycling Initiative"),
        (base_date + timedelta(days=180), 550, 210, "Market Waste Management")
    ]
    
    for date, value, beneficiaries, notes in waste_data:
        data_manager.add_impact_data(ImpactData(
            kpi_name="Waste Recycled",
            value=value,
            date=date,
            beneficiaries=beneficiaries,
            notes=notes
        ))
    
    return data_manager