# 🐦 Bird Species Observation Dashboard

This is a **Streamlit-based web application** designed to help users explore and analyze bird observation data collected between **2007 and 2017**. It provides interactive visualizations and filtering tools to understand bird species distribution across different habitats and seasons.

---

## 📊 Features

- **Data Loading & Cleaning**
  - Reads multiple sheets from Excel files
  - Removes empty rows and duplicates
  - Converts date columns for time-based analysis

- **Dataset Selection**
  - Choose between forest and grassland datasets

- **Filtering Options**
  - By Habitat Type: Forest or Grassland
  - By Season: Winter, Spring, Summer, Fall

- **Visualizations**
  - Top 10 Bird Species (Bar Chart & Pie Chart)
  - Yearly Observation Trends (Line Chart)

- **Raw Data View**
  - Toggle to inspect the original dataset directly

---

## 🏗️ Installation & Setup

### 1️⃣ Prerequisites
Make sure you have:
- Python 3.x
- pip (Python package manager)
- Streamlit

### 2️⃣ Install Required Packages
```bash
pip install pandas streamlit matplotlib seaborn
