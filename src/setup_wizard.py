"""Setup wizard for NGO profile and KPI configuration."""

import streamlit as st
from typing import List
from .config import SDG_GOALS, DEFAULT_KPIS
from .data_models import NGOProfile, KPI, DataManager

class SetupWizard:
    """Wizard for setting up NGO profile and KPIs."""
    
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
    
    def render_ngo_setup(self):
        """Render NGO profile setup form."""
        st.subheader("🏢 NGO Profile Setup")
        
        with st.form("ngo_profile_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                name = st.text_input("Organization Name*", placeholder="e.g., Green Future Foundation")
                sector = st.selectbox(
                    "Primary Sector*",
                    ["education", "health", "environment", "poverty", "human_rights", "disaster_relief", "other"]
                )
                founded_year = st.number_input("Founded Year", min_value=1800, max_value=2024, value=2020)
            
            with col2:
                location = st.text_input("Primary Location*", placeholder="e.g., Nairobi, Kenya")
                description = st.text_area("Description", placeholder="Brief description of your organization's mission")
            
            st.write("**Select SDG Goals your organization aligns with:**")
            sdg_cols = st.columns(4)
            selected_sdgs = []
            
            for idx, (sdg_num, sdg_name) in enumerate(SDG_GOALS.items()):
                col_idx = idx % 4
                with sdg_cols[col_idx]:
                    if st.checkbox(f"SDG {sdg_num}: {sdg_name}", key=f"sdg_{sdg_num}"):
                        selected_sdgs.append(sdg_num)
            
            submitted = st.form_submit_button("Save NGO Profile")
            
            if submitted:
                if name and sector and location and selected_sdgs:
                    profile = NGOProfile(
                        name=name,
                        sector=sector,
                        sdg_goals=selected_sdgs,
                        description=description,
                        founded_year=founded_year,
                        location=location
                    )
                    self.data_manager.set_ngo_profile(profile)
                    st.success("NGO profile saved successfully!")
                    st.rerun()
                else:
                    st.error("Please fill in all required fields (*) and select at least one SDG goal.")
    
    def render_kpi_setup(self):
        """Render KPI setup form."""
        st.subheader("📊 KPI Configuration")
        
        if not self.data_manager.ngo_profile:
            st.warning("Please set up your NGO profile first.")
            return
        
        # Show existing KPIs
        if self.data_manager.kpis:
            st.write("**Current KPIs:**")
            for kpi in self.data_manager.kpis:
                with st.expander(f"{kpi.name} (Target: {kpi.target_value} {kpi.unit})"):
                    st.write(f"**Description:** {kpi.description}")
                    st.write(f"**SDG Alignment:** {', '.join([f'SDG {sdg}' for sdg in kpi.sdg_alignment])}")
        
        # Suggest KPIs based on sector
        sector = self.data_manager.ngo_profile.sector
        if sector in DEFAULT_KPIS:
            st.write(f"**Suggested KPIs for {sector.title()} sector:**")
            suggested_kpis = DEFAULT_KPIS[sector]
            
            cols = st.columns(2)
            for idx, kpi_name in enumerate(suggested_kpis):
                with cols[idx % 2]:
                    if st.button(f"Add '{kpi_name}'", key=f"suggest_{idx}"):
                        self._add_suggested_kpi(kpi_name, sector)
                        st.rerun()
        
        # Custom KPI form
        st.write("**Add Custom KPI:**")
        with st.form("kpi_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                kpi_name = st.text_input("KPI Name*", placeholder="e.g., Students Graduated")
                description = st.text_area("Description", placeholder="Describe what this KPI measures")
                unit = st.text_input("Unit*", placeholder="e.g., students, families, trees")
            
            with col2:
                target_value = st.number_input("Target Value*", min_value=0.0, step=1.0)
                
                st.write("**SDG Alignment:**")
                aligned_sdgs = []
                ngo_sdgs = self.data_manager.ngo_profile.sdg_goals
                
                for sdg in ngo_sdgs:
                    if st.checkbox(f"SDG {sdg}: {SDG_GOALS[sdg]}", key=f"kpi_sdg_{sdg}"):
                        aligned_sdgs.append(sdg)
            
            submitted = st.form_submit_button("Add KPI")
            
            if submitted:
                if kpi_name and unit and target_value > 0 and aligned_sdgs:
                    kpi = KPI(
                        name=kpi_name,
                        description=description,
                        unit=unit,
                        target_value=target_value,
                        sdg_alignment=aligned_sdgs
                    )
                    self.data_manager.add_kpi(kpi)
                    st.success(f"KPI '{kpi_name}' added successfully!")
                    st.rerun()
                else:
                    st.error("Please fill in all required fields (*) and select at least one SDG alignment.")
    
    def _add_suggested_kpi(self, kpi_name: str, sector: str):
        """Add a suggested KPI with default values."""
        # Default SDG alignments based on sector
        sector_sdg_mapping = {
            "education": [4],  # Quality Education
            "health": [3],     # Good Health and Well-being
            "environment": [13, 14, 15],  # Climate Action, Life Below Water, Life on Land
            "poverty": [1, 8]  # No Poverty, Decent Work and Economic Growth
        }
        
        # Default units based on KPI name
        unit_mapping = {
            "students": "students",
            "families": "families", 
            "trees": "trees",
            "patients": "patients",
            "sessions": "sessions",
            "rate": "%",
            "coverage": "%"
        }
        
        # Determine unit from KPI name
        unit = "units"  # default
        for key, value in unit_mapping.items():
            if key.lower() in kpi_name.lower():
                unit = value
                break
        
        # Get SDG alignment
        sdg_alignment = sector_sdg_mapping.get(sector, [1])  # Default to SDG 1
        
        # Filter to only include SDGs that the NGO is aligned with
        ngo_sdgs = self.data_manager.ngo_profile.sdg_goals
        aligned_sdgs = [sdg for sdg in sdg_alignment if sdg in ngo_sdgs]
        if not aligned_sdgs:
            aligned_sdgs = [ngo_sdgs[0]]  # Use first NGO SDG as fallback
        
        kpi = KPI(
            name=kpi_name,
            description=f"Measures {kpi_name.lower()} for {sector} programs",
            unit=unit,
            target_value=1000.0,  # Default target
            sdg_alignment=aligned_sdgs
        )
        
        self.data_manager.add_kpi(kpi)