# To optimize branch performance, member experience, and 
# revenue generation by using data-driven insights from 
# the Friskis & Svettis gym and wellness network.

### Your business questions are designed to help Friskis & Svettis:

## 1- Increase operational efficiency

## 2- Improve customer satisfaction and loyalty

## 3- Make data-backed decisions across staffing, inventory, and services

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine

host = 'localhost'
database = 'FriskisandSvettis'
username = 'root'
password = '12345'

# MySQL connection string
connection_string = f"mysql+mysqlconnector://{username}:{password}@{host}/{database}"

# Create the engine
engine = create_engine(connection_string)

# Business Questions 
# Streamlit App Setup 
# st.set_page_config(page_title="FriskisandSvettis Dashboard", layout="wide")

st.title("📊 FriskisandSvettis Data-Driven Business Insights")

# Dictionary of queries
queries = {
    "1. Active Members by Branch": """
        SELECT b.branches_name, COUNT(m.members_ID) AS active_member_C
        FROM members m 
        JOIN branches b ON b.branches_ID = m.branches_ID
        WHERE m.status = "Active"
        GROUP BY b.branches_name
        ORDER BY active_member_C DESC
        LIMIT 5
    """,

    "2. Membership Type Distribution": """
        SELECT member_type, COUNT(*) as total_members
        FROM membership
        GROUP BY member_type
        ORDER BY total_members DESC
    """,

    "3. Total Sales by Product Category": """
        SELECT Product_categories, SUM(total_amount) as total_sales
        FROM Sales s
        JOIN Product p ON s.Product_ID = p.Product_ID
        GROUP BY Product_categories
        ORDER BY total_sales DESC
    """,

    "4. Top 5 Best-Selling Products": """
        SELECT p.Product_name, SUM(s.quantity) as total_quantity
        FROM Sales s
        JOIN Product p ON s.Product_ID = p.Product_ID
        GROUP BY p.Product_name
        ORDER BY total_quantity DESC
        LIMIT 5
    """,

    "5. Monthly New Member Registration": """
        SELECT DATE_FORMAT(join_date, '%Y-%m') as month, COUNT(*) as new_members
        FROM members
        GROUP BY month
        ORDER BY month ASC
    """,

    "6. Instructor Specializations": """
        SELECT specialty, COUNT(*) as count
        FROM instructor
        GROUP BY specialty
        ORDER BY count DESC
    """,

    "7. Equipment Status Overview": """
        SELECT equipment_status, COUNT(*) as count
        FROM equipment
        GROUP BY equipment_status
    """,

    "8. Average Class Capacity by Type": """
        SELECT class_type, AVG(max_participants) as avg_capacity
        FROM class
        GROUP BY class_type
        ORDER BY avg_capacity DESC
    """,

    "9. Top Revenue-Generating Branches (Membership)": """
        SELECT b.branches_name, SUM(m.price) as total_revenue
        FROM membership m
        JOIN branches b ON m.branches_ID = b.branches_ID
        GROUP BY b.branches_name
        ORDER BY total_revenue DESC
        LIMIT 5
    """,

    "10. Member Gender Distribution": """
        SELECT gender, COUNT(*) as count
        FROM members
        GROUP BY gender
    """,
    
}

# Streamlit tabs
tabs = st.tabs(list(queries.keys()))

for i, (title, query) in enumerate(queries.items()):
    with tabs[i]:
        st.subheader(title)
        df = pd.read_sql_query(query, con=engine)

        # Choose chart type based on data structure
        if "month" in df.columns:
            fig = px.line(df, x='month', y=df.columns[1], markers=True)
        elif "branches_name" in df.columns:
            fig = px.bar(df, x='branches_name', y=df.columns[1])
        elif "Product_name" in df.columns or "specialty" in df.columns or "class_type" in df.columns:
            fig = px.bar(df, x=df.columns[0], y=df.columns[1])
        elif "gender" in df.columns:
            fig = px.pie(df, names='gender', values='count', hole=0.4)
        else:
            fig = px.bar(df, x=df.columns[0], y=df.columns[1])

        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df)







