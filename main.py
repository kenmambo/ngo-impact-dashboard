"""
NGO Impact Measurement Dashboard
A Streamlit application for NGOs to track and visualize their impact aligned with SDG goals.
"""

import streamlit as st
from src.data_models import DataManager
from src.dashboard_components import DashboardComponents
from src.setup_wizard import SetupWizard

def initialize_session_state():
    """Initialize session state variables."""
    if 'data_manager' not in st.session_state:
        st.session_state.data_manager = DataManager()
    if 'setup_complete' not in st.session_state:
        st.session_state.setup_complete = False

def main():
    """Main application entry point."""
    initialize_session_state()
    
    data_manager = st.session_state.data_manager
    dashboard = DashboardComponents(data_manager)
    setup_wizard = SetupWizard(data_manager)
    
    # Render header
    dashboard.render_header()
    
    # Check if setup is complete
    setup_complete = (
        data_manager.ngo_profile is not None and 
        len(data_manager.kpis) > 0
    )
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    
    if not setup_complete:
        st.sidebar.info("Complete setup to access all features")
        pages = ["Setup"]
    else:
        pages = ["Dashboard", "Data Entry", "Setup"]
    
    selected_page = st.sidebar.selectbox("Select Page", pages)
    
    # Render selected page
    if selected_page == "Setup":
        st.header("🚀 Setup Your NGO Dashboard")
        
        # NGO Profile Setup
        if not data_manager.ngo_profile:
            setup_wizard.render_ngo_setup()
        else:
            st.success("✅ NGO Profile configured")
            with st.expander("View/Edit NGO Profile"):
                setup_wizard.render_ngo_setup()
        
        st.divider()
        
        # KPI Setup
        setup_wizard.render_kpi_setup()
        
    elif selected_page == "Dashboard":
        st.header("📊 Impact Dashboard")
        
        # Main dashboard components
        dashboard.render_kpi_overview()
        
        col1, col2 = st.columns(2)
        with col1:
            dashboard.render_impact_trends()
        with col2:
            dashboard.render_sdg_alignment()
        
        dashboard.render_beneficiary_impact()
        
    elif selected_page == "Data Entry":
        st.header("📝 Data Entry")
        dashboard.render_data_input_form()
        
        # Show recent data
        df = data_manager.get_data_as_dataframe()
        if not df.empty:
            st.subheader("Recent Entries")
            st.dataframe(df.tail(10), use_container_width=True)
    
    # Sidebar info
    st.sidebar.divider()
    st.sidebar.info(
        "💡 **Tips:**\n"
        "- Complete setup first\n"
        "- Add KPIs aligned with your SDG goals\n"
        "- Regularly update impact data\n"
        "- Use the dashboard for M&E reporting"
    )

if __name__ == "__main__":
    main()
