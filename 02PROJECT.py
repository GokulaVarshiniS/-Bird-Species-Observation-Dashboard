import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# ---------- 1. FILE PATHS ----------
file_paths = [
    "D:/GUVI/MINI PROJECT/GUVI-Prj02/Bird_Monitoring_Data_FOREST.XLSX",
    "D:/GUVI/MINI PROJECT/GUVI-Prj02/Bird_Monitoring_Data_GRASSLAND.XLSX",
    "D:/GUVI/MINI PROJECT/GUVI-Prj02/NCRN LAND Bird Monitoring Data 2007 - 2017_Public (1).xlsx"
]

# ---------- 2. DATA LOADING ----------
def load_all_data(file_paths):
    """Loads and combines all sheets from Excel files into a dictionary."""
    combined_data = {}
    for path in file_paths:
        if not os.path.exists(path):
            st.warning(f"File not found: {path}")
            continue
        try:
            xls = pd.ExcelFile(path)
            for sheet in xls.sheet_names:
                df = xls.parse(sheet)
                if not df.empty:
                    key = f"{os.path.basename(path)} - {sheet}"
                    combined_data[key] = df
        except Exception as e:
            st.error(f"Error loading {path}: {e}")
    return combined_data

# ---------- 3. DATA CLEANING ----------
def clean_data(df):
    """Drops empty rows, duplicates, and fixes dates."""
    df = df.dropna(how='all').drop_duplicates()
    df = df[df.get('Year').notnull()] if 'Year' in df.columns else df
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    return df

# ---------- 4. DASHBOARD (ANALYSIS & VISUALS) ----------
def main_dashboard(df_selected, selected_habitat):
    st.subheader(f"📌 Top Bird Species Observed in {selected_habitat}")
    col1, col2 = st.columns([2, 1])
    if 'Common_Name' in df_selected.columns and not df_selected['Common_Name'].dropna().empty:
        species_count = df_selected['Common_Name'].value_counts().head(10)
        with col1:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.barplot(x=species_count.values, y=species_count.index, palette='viridis', ax=ax)
            ax.set_xlabel("Number of Observations")
            ax.set_ylabel("Bird Species")
            ax.set_title("Top 10 Observed Bird Species")
            st.pyplot(fig)
        with col2:
            st.metric("Unique Species Count", df_selected['Scientific_Name'].nunique())
    else:
        st.warning("No bird species data available for visualization.")

    # ----- EDITED YEARLY OBSERVATIONS CHART -----
    st.subheader(f"📅 Yearly Bird Observations in {selected_habitat}")
    if 'Year' in df_selected.columns and not df_selected['Year'].dropna().empty:
        yearly_counts = df_selected['Year'].value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(11, 6))
        sns.lineplot(x=yearly_counts.index, y=yearly_counts.values, marker='o', linewidth=3, color='#0072B5', ax=ax)
        ax.set_xlabel("Year", fontsize=15, fontweight='bold')
        ax.set_ylabel("Number of Observations", fontsize=15, fontweight='bold')
        ax.set_title("Yearly Bird Observations Trend", fontsize=18, fontweight='bold')
        ax.grid(True, linestyle='--', alpha=0.6)
        for x, y in zip(yearly_counts.index, yearly_counts.values):
            ax.text(x, y, str(y), ha='center', va='bottom', fontsize=14, color='#0072B5', fontweight='bold')
        st.pyplot(fig)
        st.caption("Each point shows total bird observations for that year.")
    else:
        st.warning("Year column not found or empty.")

    # ----- EDITED INITIAL THREE-MINUTE COUNT CHART -----
    st.subheader("🌡️ Environmental Effects on Bird Counts")
    if {'Temperature', 'Initial_Three_Min_Cnt'}.issubset(df_selected.columns):
        fig, ax = plt.subplots(figsize=(9,6))
        sns.scatterplot(x='Temperature', y='Initial_Three_Min_Cnt', data=df_selected, ax=ax, color='teal')
        ax.set_xlabel("Temperature (°C)", fontsize=15)
        ax.set_ylabel("Initial Three-Minute Count", fontsize=15)
        ax.set_title("Initial 3-Min Bird Count vs. Temperature", fontsize=18)
        ax.grid(True, linestyle='--', alpha=0.6)
        st.pyplot(fig)
        st.caption("Shows how initial bird counts relate to observed temperatures.")
    else:
        st.info("Temperature or count data unavailable.")

    # Conservation Priority
    st.subheader("🦅 Conservation Priority - Watchlist & Stewardship")
    if {'Common_Name', 'PIF_Watchlist_Status', 'Regional_Stewardship_Status'}.issubset(df_selected.columns):
        priority_birds = df_selected[
            (df_selected['PIF_Watchlist_Status'] == True) |
            (df_selected['Regional_Stewardship_Status'] == True)
        ]
        st.write(f"At-risk species observed: {priority_birds['Common_Name'].nunique()}")
        st.dataframe(priority_birds[[
            'Common_Name', 'Scientific_Name', 'PIF_Watchlist_Status', 'Regional_Stewardship_Status'
        ]].drop_duplicates())
    else:
        st.info("Watchlist/Stewardship data unavailable.")

    # Observer Trends
    st.subheader("👤 Observer Trends")
    if 'Observer' in df_selected.columns:
        observer_counts = df_selected['Observer'].value_counts().head(10)
        st.bar_chart(observer_counts)
    else:
        st.info("Observer column missing.")

    # Visit Patterns
    st.subheader("🔁 Visit Patterns Effect on species count")
    if {'Visit', 'Scientific_Name'}.issubset(df_selected.columns):
        visit_trends = df_selected.groupby('Visit')['Scientific_Name'].nunique()
        fig, ax = plt.subplots()
        sns.lineplot(x=visit_trends.index, y=visit_trends.values, marker="o", ax=ax)
        ax.set_title("Unique Species per Visit Number")
        st.pyplot(fig)
    else:
        st.info("Visit/Species data unavailable.")

    # Flyover and behavior
    st.subheader("✈️ Flyover Observations & Activity")
    if 'Flyover_Observed' in df_selected.columns:
        flyover_counts = df_selected['Flyover_Observed'].value_counts()
        st.write(f"Flyover Detected: {flyover_counts.to_dict()}")
    if {'ID_Method', 'Interval_Length'}.issubset(df_selected.columns):
        id_counts = df_selected['ID_Method'].value_counts()
        int_counts = df_selected['Interval_Length'].value_counts()
        st.write("ID Methods:", id_counts)
        st.write("Observation Intervals:", int_counts)

    # Distance analysis
    st.subheader("📏 Distance Analysis")
    if 'Distance' in df_selected.columns:
        distance_counts = df_selected['Distance'].value_counts()
        st.bar_chart(distance_counts)

# ---------- 5. APP LOGIC ----------
def app():
    st.set_page_config(page_title="Enhanced Bird Species Observation Dashboard", layout="wide")
    st.title("🦉 Enhanced Bird Species Observation Dashboard")
    st.markdown("This dashboard supports species, habitat, environmental, conservation, and observer analysis for ecological studies.")

    st.sidebar.header("📊 Data Selection")
    raw_data = load_all_data(file_paths)
    data_cleaned = {name: clean_data(df) for name, df in raw_data.items() if not df.empty}

    if not data_cleaned:
        st.error("No valid sheets with data found.")
        st.stop()
    sheet_name = st.sidebar.selectbox("Select Dataset", list(data_cleaned.keys()))
    df_selected = data_cleaned.get(sheet_name, pd.DataFrame())
    if df_selected.empty:
        st.warning("No data available for the selected sheet.")
        st.stop()

    if st.sidebar.checkbox("Show Raw Data"):
        st.subheader("Raw Data Preview")
        st.dataframe(df_selected)

    st.sidebar.subheader("🌿 Habitat Filter")
    habitat_types = list(df_selected['Location_Type'].dropna().unique()) if 'Location_Type' in df_selected.columns else []
    selected_habitat = st.sidebar.radio("Select Habitat Type", habitat_types) if habitat_types else "Forest"
    if 'Location_Type' in df_selected.columns:
        df_selected = df_selected[df_selected['Location_Type'] == selected_habitat]

    main_dashboard(df_selected, selected_habitat)

# ---------- 6. LAUNCH ----------
if __name__ == "__main__":
    app()
