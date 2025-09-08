"""Dashboard components for NGO impact visualization."""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Any

from .config import SDG_GOALS, DASHBOARD_CONFIG
from .data_models import DataManager, NGOProfile, KPI, ImpactData

class DashboardComponents:
    """Components for building the NGO impact dashboard."""
    
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
    
    def render_header(self):
        """Render dashboard header with NGO info."""
        st.set_page_config(
            page_title="NGO Impact Dashboard",
            page_icon="🌍",
            layout="wide"
        )
        
        st.title("🌍 NGO Impact Measurement Dashboard")
        
        if self.data_manager.ngo_profile:
            profile = self.data_manager.ngo_profile
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Organization", profile.name)
                st.metric("Sector", profile.sector)
            
            with col2:
                st.metric("Founded", profile.founded_year)
                st.metric("Location", profile.location)
            
            with col3:
                sdg_names = [SDG_GOALS[goal] for goal in profile.sdg_goals]
                st.metric("SDG Goals", f"{len(profile.sdg_goals)} aligned")
                st.write("**SDG Focus:**")
                for goal in profile.sdg_goals:
                    st.write(f"• SDG {goal}: {SDG_GOALS[goal]}")
    
    def render_kpi_overview(self):
        """Render KPI overview cards."""
        st.subheader("📊 Key Performance Indicators")
        
        summary = self.data_manager.get_kpi_summary()
        if not summary:
            st.info("No KPI data available. Please add some impact measurements.")
            return
        
        cols = st.columns(min(len(summary), 4))
        
        for idx, (kpi_name, data) in enumerate(summary.items()):
            with cols[idx % 4]:
                progress = min(data['progress_percentage'], 100)
                st.metric(
                    label=kpi_name,
                    value=f"{data['current_value']:,.0f}",
                    delta=f"{progress:.1f}% of target"
                )
                
                # Progress bar
                st.progress(progress / 100)
                st.caption(f"Target: {data['target_value']:,.0f}")
    
    def render_impact_trends(self):
        """Render impact trends over time."""
        st.subheader("📈 Impact Trends")
        
        df = self.data_manager.get_data_as_dataframe()
        if df.empty:
            st.info("No trend data available.")
            return
        
        # Group by KPI and date for trend analysis
        df['date'] = pd.to_datetime(df['date'])
        
        fig = px.line(
            df, 
            x='date', 
            y='value', 
            color='kpi_name',
            title="Impact Metrics Over Time",
            labels={'value': 'Value', 'date': 'Date', 'kpi_name': 'KPI'}
        )
        
        fig.update_layout(
            height=400,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    def render_sdg_alignment(self):
        """Render SDG alignment visualization."""
        st.subheader("🎯 SDG Alignment")
        
        if not self.data_manager.ngo_profile:
            st.info("Please set up NGO profile to see SDG alignment.")
            return
        
        # Create SDG alignment chart
        sdg_data = []
        for kpi in self.data_manager.kpis:
            for sdg in kpi.sdg_alignment:
                sdg_data.append({
                    'SDG': f"SDG {sdg}",
                    'Goal': SDG_GOALS[sdg],
                    'KPI': kpi.name,
                    'Count': 1
                })
        
        if sdg_data:
            sdg_df = pd.DataFrame(sdg_data)
            sdg_summary = sdg_df.groupby(['SDG', 'Goal'])['Count'].sum().reset_index()
            
            fig = px.bar(
                sdg_summary,
                x='SDG',
                y='Count',
                title="KPIs Aligned with SDG Goals",
                hover_data=['Goal']
            )
            
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No SDG alignment data available.")
    
    def render_beneficiary_impact(self):
        """Render beneficiary impact visualization."""
        st.subheader("👥 Beneficiary Impact")
        
        df = self.data_manager.get_data_as_dataframe()
        if df.empty or df['beneficiaries'].isna().all():
            st.info("No beneficiary data available.")
            return
        
        # Filter out null beneficiaries
        beneficiary_df = df.dropna(subset=['beneficiaries'])
        
        if beneficiary_df.empty:
            st.info("No beneficiary data available.")
            return
        
        # Aggregate beneficiaries by KPI
        beneficiary_summary = beneficiary_df.groupby('kpi_name')['beneficiaries'].sum().reset_index()
        
        fig = px.pie(
            beneficiary_summary,
            values='beneficiaries',
            names='kpi_name',
            title="Beneficiaries Reached by Program Area"
        )
        
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Total beneficiaries metric
        total_beneficiaries = beneficiary_summary['beneficiaries'].sum()
        st.metric("Total Beneficiaries Reached", f"{total_beneficiaries:,.0f}")
    
    def render_data_input_form(self):
        """Render form for inputting new impact data."""
        st.subheader("📝 Add Impact Data")
        
        if not self.data_manager.kpis:
            st.warning("Please add KPIs first before entering impact data.")
            return
        
        with st.form("impact_data_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                kpi_names = [kpi.name for kpi in self.data_manager.kpis]
                selected_kpi = st.selectbox("Select KPI", kpi_names)
                value = st.number_input("Value", min_value=0.0, step=1.0)
                date = st.date_input("Date", datetime.now())
            
            with col2:
                location = st.text_input("Location (optional)")
                beneficiaries = st.number_input("Beneficiaries", min_value=0, step=1)
                notes = st.text_area("Notes (optional)")
            
            submitted = st.form_submit_button("Add Data")
            
            if submitted:
                impact_data = ImpactData(
                    kpi_name=selected_kpi,
                    value=value,
                    date=datetime.combine(date, datetime.min.time()),
                    location=location if location else None,
                    beneficiaries=beneficiaries if beneficiaries > 0 else None,
                    notes=notes if notes else None
                )
                
                self.data_manager.add_impact_data(impact_data)
                st.success("Impact data added successfully!")
                st.rerun()