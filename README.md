<div align="center">

# 🌍 NGO Impact Measurement Dashboard

### *Empowering NGOs with SDG-Aligned Impact Tracking & M&E Excellence*

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.49+-red.svg)](https://streamlit.io)
[![SDG](https://img.shields.io/badge/UN%20SDG-All%2017%20Goals-green.svg)](https://sdgs.un.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

*Transform your NGO's impact measurement with professional dashboards designed for the modern M&E landscape*

[🚀 Quick Start](#-quick-start) • [📊 Features](#-core-features) • [🎯 Demo](#-try-the-demo) • [📖 Documentation](#-getting-started)

</div>

---

## 🎯 **Why This Dashboard?**

> **Built specifically for NGO consultants and impact-driven organizations** who need professional M&E tools that speak the language of donors, stakeholders, and the UN SDG framework.

<table>
<tr>
<td width="50%">

### 🎪 **For NGO Professionals**
- ✅ **SDG-Aligned KPIs** - Every metric maps to UN goals
- ✅ **M&E Best Practices** - Built by consultants, for consultants  
- ✅ **Donor-Ready Reports** - Professional visualizations
- ✅ **Multi-Sector Support** - Works across all NGO verticals

</td>
<td width="50%">

### 🚀 **Technical Excellence**
- ✅ **Modern Python Stack** - uv, Streamlit, Plotly
- ✅ **Zero Setup Friction** - Run in minutes, not hours
- ✅ **Extensible Architecture** - Customize for any client
- ✅ **Production Ready** - Scale from pilot to enterprise

</td>
</tr>
</table>

---

## 🌟 **Core Features**

<div align="center">

| 📊 **Dashboard** | 🎯 **M&E Focus** | 🌍 **SDG Integration** | 👥 **Impact Tracking** |
|:---:|:---:|:---:|:---:|
| Real-time KPI visualization | Built for monitoring & evaluation | All 17 UN SDG goals supported | Beneficiary reach analytics |
| Interactive trend analysis | Progress against targets | Smart SDG-KPI alignment | Geographic impact mapping |
| Professional charts | Stakeholder-ready reports | Sector-specific suggestions | Outcome measurement |

</div>

### 🎪 **What Makes It Special**

```mermaid
graph LR
    A[NGO Data] --> B[SDG Alignment]
    B --> C[KPI Tracking]
    C --> D[Visual Dashboard]
    D --> E[M&E Reports]
    E --> F[Stakeholder Impact]
```

- **🎯 Sector Intelligence**: Pre-configured KPIs for education, health, environment, poverty alleviation
- **📈 Smart Analytics**: Trend analysis, progress tracking, beneficiary impact visualization  
- **🌍 SDG Mapping**: Automatic alignment with UN Sustainable Development Goals
- **📊 Professional Output**: Donor-grade visualizations and reporting capabilities

---

## 🚀 **Quick Start**

### **Option 1: Try the Demo** *(Recommended)*
```bash
# See it in action with sample data from Green Future Foundation (Kenya)
cd ngo-impact-dashboard
python run_demo.py
```

### **Option 2: Start Fresh**
```bash
# Build your own NGO dashboard from scratch
cd ngo-impact-dashboard  
python run_dashboard.py
```

**🌐 Opens automatically at:** `http://localhost:8501`

### **Prerequisites**
- 🐍 Python 3.11+
- ⚡ uv package manager ([install guide](https://docs.astral.sh/uv/getting-started/installation/))

---

## 🎯 **Try the Demo**

<div align="center">

### 🌱 **Green Future Foundation** - *Sample Environmental NGO*

| **Organization** | **Impact Area** | **Sample Data** |
|:---:|:---:|:---:|
| 🏢 Nairobi, Kenya | 🌳 Environmental Conservation | 📊 6 months of real metrics |
| 🎯 SDG 13, 14, 15, 6 | 👥 1,000+ beneficiaries | 📈 4 active KPIs |

</div>

**Demo includes:**
- 🌳 **10,500 trees planted** across 6 reforestation projects
- 💧 **224 families** with new clean water access  
- 👨‍🎓 **543 community members** trained in conservation
- ♻️ **3,000kg waste recycled** through community programs

---

## 📖 **Getting Started**

### **Step 1: 🏢 NGO Profile Setup**
<table>
<tr>
<td width="60%">

Configure your organization's foundation:
- **Organization details** (name, location, founding year)
- **Primary sector** selection from 7+ categories
- **SDG goal alignment** (choose from all 17 UN goals)
- **Mission description** for context

</td>
<td width="40%">

```python
# Example: Environmental NGO
profile = NGOProfile(
    name="Green Future Foundation",
    sector="environment", 
    sdg_goals=[13, 14, 15, 6],
    location="Nairobi, Kenya"
)
```

</td>
</tr>
</table>

### **Step 2: 📊 KPI Configuration**
<table>
<tr>
<td width="40%">

```python
# Smart KPI suggestions by sector
kpi = KPI(
    name="Trees Planted",
    target_value=10000,
    sdg_alignment=[13, 15],
    unit="trees"
)
```

</td>
<td width="60%">

**Intelligent KPI Management:**
- **Sector-specific suggestions** (auto-generated based on your focus)
- **SDG alignment mapping** (smart recommendations)
- **Target setting** with progress tracking
- **Custom metrics** for unique programs

</td>
</tr>
</table>

### **Step 3: 📝 Impact Data Entry**
- **Regular data input** through intuitive forms
- **Beneficiary tracking** with demographic insights  
- **Location tagging** for geographic analysis
- **Contextual notes** for qualitative insights

### **Step 4: 📈 Dashboard Analytics**
- **Real-time KPI progress** against targets
- **Trend analysis** over time periods
- **SDG alignment visualization** 
- **Beneficiary impact summaries**

---

## 🎯 **Sector Expertise**

<div align="center">

| 🎓 **Education** | 🏥 **Health** | 🌱 **Environment** | 💰 **Poverty** |
|:---:|:---:|:---:|:---:|
| Student enrollment | Patients treated | Trees planted | Families supported |
| Graduation rates | Vaccination coverage | Carbon reduction | Income increase |
| Literacy improvement | Health screenings | Waste recycling | Microloans |
| Teacher training | Community health workers | Clean energy projects | Job placements |

| ⚖️ **Human Rights** | 🚨 **Disaster Relief** | 🏘️ **Community Dev** | 🤝 **Partnerships** |
|:---:|:---:|:---:|:---:|
| Legal aid cases | Emergency responses | Infrastructure projects | Coalition building |
| Advocacy campaigns | People assisted | Community centers | Capacity building |
| Policy changes | Shelter provided | Local governance | Knowledge sharing |
| Rights awareness | Relief distribution | Economic development | Resource mobilization |

</div>

---

## 🌍 **UN SDG Integration**

<details>
<summary><strong>🎯 All 17 Sustainable Development Goals Supported</strong></summary>

| SDG | Goal | Common NGO Applications |
|:---:|:---|:---|
| 1️⃣ | **No Poverty** | Microfinance, income generation, social protection |
| 2️⃣ | **Zero Hunger** | Food security, nutrition programs, agricultural training |
| 3️⃣ | **Good Health** | Healthcare access, disease prevention, health education |
| 4️⃣ | **Quality Education** | School enrollment, literacy, teacher training |
| 5️⃣ | **Gender Equality** | Women's empowerment, gender-based violence prevention |
| 6️⃣ | **Clean Water** | Water access, sanitation, hygiene education |
| 7️⃣ | **Clean Energy** | Renewable energy, energy access, efficiency |
| 8️⃣ | **Decent Work** | Job creation, skills training, economic growth |
| 9️⃣ | **Innovation** | Infrastructure, technology access, innovation |
| 🔟 | **Reduced Inequalities** | Social inclusion, marginalized communities |
| 1️⃣1️⃣ | **Sustainable Cities** | Urban development, housing, transportation |
| 1️⃣2️⃣ | **Responsible Consumption** | Waste management, sustainable practices |
| 1️⃣3️⃣ | **Climate Action** | Climate adaptation, mitigation, awareness |
| 1️⃣4️⃣ | **Life Below Water** | Marine conservation, sustainable fishing |
| 1️⃣5️⃣ | **Life on Land** | Forest conservation, biodiversity, land restoration |
| 1️⃣6️⃣ | **Peace & Justice** | Governance, rule of law, conflict resolution |
| 1️⃣7️⃣ | **Partnerships** | Multi-stakeholder collaboration, capacity building |

</details>

---

## 🛠️ **Technical Architecture**

<div align="center">

### **Modern Python Stack**

| Component | Technology | Purpose |
|:---:|:---:|:---|
| 🎨 **Frontend** | Streamlit 1.49+ | Interactive web interface |
| 📊 **Visualization** | Plotly | Professional charts & graphs |
| 🔢 **Data Processing** | Pandas, NumPy | Data manipulation & analysis |
| 📦 **Package Management** | uv | Fast, reliable dependency management |
| 🗄️ **Data Storage** | In-memory (extensible) | Quick start, database-ready |

</div>

### **Project Structure**
```
ngo-impact-dashboard/
├── 🎯 src/                     # Core application modules
│   ├── config.py              # SDG goals & sector configurations  
│   ├── data_models.py         # Data structures & business logic
│   ├── dashboard_components.py # Streamlit UI components
│   └── setup_wizard.py        # NGO onboarding & KPI setup
├── 📊 data/
│   └── sample_data.py         # Demo data (Green Future Foundation)
├── 🚀 main.py                 # Main application entry point
├── 🎪 demo.py                 # Demo with pre-loaded sample data
├── ⚡ run_dashboard.py        # Easy launcher (fresh start)
└── 🌱 run_demo.py            # Demo launcher (sample data)
```

---

## 📊 **Screenshots & Demo**

<div align="center">

### **Dashboard Overview**
*Real-time KPI tracking with progress indicators*

### **Impact Trends** 
*Time-series analysis of your organization's growth*

### **SDG Alignment**
*Visual mapping of your work to UN Sustainable Development Goals*

### **Beneficiary Analytics**
*Understand who you're reaching and how*

</div>

---

## 🔧 **Customization & Extensions**

### **For NGO Consultants**
- 🎨 **White-label ready** - Customize branding for clients
- 📊 **Custom KPI frameworks** - Adapt to any M&E methodology  
- 🔌 **API integrations** - Connect to existing data sources
- 📈 **Advanced analytics** - Add predictive modeling capabilities

### **Technical Extensions**
```python
# Easy to extend with new sectors
CUSTOM_SECTOR_KPIS = {
    "microfinance": [
        "Loans disbursed",
        "Repayment rate", 
        "New businesses started",
        "Women entrepreneurs supported"
    ]
}
```

---

## 🤝 **Contributing & Community**

<div align="center">

**Built for the NGO community, by impact measurement professionals**

| 🌟 **Star this repo** | 🐛 **Report issues** | 💡 **Suggest features** | 🤝 **Contribute code** |
|:---:|:---:|:---:|:---:|
| Help others discover it | Help us improve | Share your M&E expertise | Join the development |

</div>

### **Contribution Areas**
- 📊 **New sector KPIs** - Share your domain expertise
- 🌍 **SDG mappings** - Improve alignment suggestions  
- 🎨 **UI/UX improvements** - Make it more intuitive
- 🔌 **Integrations** - Connect to popular NGO tools
- 📖 **Documentation** - Help others get started

---

## 📞 **Professional Services**

<div align="center">

### **NGO Consulting & Customization**

**Transform this open-source foundation into your organization's M&E powerhouse**

| 🎯 **Custom Implementation** | 📊 **Advanced Analytics** | 🔧 **Integration Services** |
|:---:|:---:|:---:|
| Tailored to your M&E framework | Predictive impact modeling | Connect existing data sources |
| Branded for your organization | Advanced reporting capabilities | API development & maintenance |
| Sector-specific customizations | Donor reporting automation | Training & capacity building |

</div>

---

<div align="center">

## 🌟 **Ready to Transform Your Impact Measurement?**

### [🚀 **Start Demo**](python run_demo.py) • [📖 **Documentation**](#-getting-started) • [💬 **Get Support**](#-professional-services)

---

*Made with ❤️ for the global NGO community*

**Empowering organizations to measure, visualize, and amplify their impact on the world's most pressing challenges.**

</div>