"""Demo script to run the NGO Impact Dashboard with sample data."""

import streamlit as st
from src.data_models import DataManager
from src.dashboard_components import DashboardComponents
from src.setup_wizard import SetupWizard
from data.sample_data import load_sample_data

def initialize_demo_data():
    """Initialize with sample data for demonstration."""
    if 'demo_data_loaded' not in st.session_state:
        st.session_state.data_manager = load_sample_data()
        st.session_state.demo_data_loaded = True
        st.session_state.setup_complete = True

def main():
    """Demo application with sample data."""
    st.set_page_config(
        page_title="NGO Impact Dashboard - Demo",
        page_icon="🌍",
        layout="wide"
    )
    
    initialize_demo_data()
    
    data_manager = st.session_state.data_manager
    dashboard = DashboardComponents(data_manager)
    
    # Demo banner
    st.info("🎯 **Demo Mode**: This dashboard is loaded with sample data from Green Future Foundation, an environmental NGO in Kenya.")
    
    # Render header
    dashboard.render_header()
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    pages = ["Dashboard", "Data Entry", "Setup"]
    selected_page = st.sidebar.selectbox("Select Page", pages)
    
    # Render selected page
    if selected_page == "Dashboard":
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
            
    elif selected_page == "Setup":
        st.header("🚀 Setup Your NGO Dashboard")
        setup_wizard = SetupWizard(data_manager)
        
        st.success("✅ Demo data loaded - Green Future Foundation profile")
        with st.expander("View/Edit NGO Profile"):
            setup_wizard.render_ngo_setup()
        
        st.divider()
        setup_wizard.render_kpi_setup()
    
    # Sidebar info
    st.sidebar.divider()
    st.sidebar.info(
        "🌱 **Sample NGO**: Green Future Foundation\n"
        "📍 **Location**: Nairobi, Kenya\n"
        "🎯 **Focus**: Environmental Conservation\n"
        "📊 **KPIs**: 4 active metrics\n"
        "📈 **Data Points**: 6 months of sample data"
    )
    
    st.sidebar.success(
        "💡 **Try the features:**\n"
        "- View impact trends\n"
        "- Add new data points\n"
        "- Explore SDG alignment\n"
        "- Check beneficiary reach"
    )

if __name__ == "__main__":
    main()