"""Data models for NGO impact measurement."""

from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional, Dict, Any
import pandas as pd

@dataclass
class NGOProfile:
    """NGO organization profile."""
    name: str
    sector: str
    sdg_goals: List[int]
    description: str
    founded_year: int
    location: str
    
@dataclass
class KPI:
    """Key Performance Indicator definition."""
    name: str
    description: str
    unit: str
    target_value: float
    sdg_alignment: List[int]
    
@dataclass
class ImpactData:
    """Impact measurement data point."""
    kpi_name: str
    value: float
    date: datetime
    location: Optional[str] = None
    beneficiaries: Optional[int] = None
    notes: Optional[str] = None

class DataManager:
    """Manages NGO impact data."""
    
    def __init__(self):
        self.ngo_profile: Optional[NGOProfile] = None
        self.kpis: List[KPI] = []
        self.impact_data: List[ImpactData] = []
    
    def set_ngo_profile(self, profile: NGOProfile):
        """Set the NGO profile."""
        self.ngo_profile = profile
    
    def add_kpi(self, kpi: KPI):
        """Add a KPI to track."""
        self.kpis.append(kpi)
    
    def add_impact_data(self, data: ImpactData):
        """Add impact measurement data."""
        self.impact_data.append(data)
    
    def get_data_as_dataframe(self) -> pd.DataFrame:
        """Convert impact data to pandas DataFrame."""
        if not self.impact_data:
            return pd.DataFrame()
        
        data_dict = {
            'kpi_name': [d.kpi_name for d in self.impact_data],
            'value': [d.value for d in self.impact_data],
            'date': [d.date for d in self.impact_data],
            'location': [d.location for d in self.impact_data],
            'beneficiaries': [d.beneficiaries for d in self.impact_data],
            'notes': [d.notes for d in self.impact_data]
        }
        
        return pd.DataFrame(data_dict)
    
    def get_kpi_summary(self) -> Dict[str, Any]:
        """Get summary statistics for all KPIs."""
        df = self.get_data_as_dataframe()
        if df.empty:
            return {}
        
        summary = {}
        for kpi in self.kpis:
            kpi_data = df[df['kpi_name'] == kpi.name]
            if not kpi_data.empty:
                summary[kpi.name] = {
                    'current_value': kpi_data['value'].iloc[-1],
                    'target_value': kpi.target_value,
                    'progress_percentage': (kpi_data['value'].iloc[-1] / kpi.target_value) * 100,
                    'total_beneficiaries': kpi_data['beneficiaries'].sum(),
                    'data_points': len(kpi_data)
                }
        
        return summary