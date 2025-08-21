import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import io

# Page config
st.set_page_config(
    page_title="LumAI Staff Optimizer", 
    page_icon="⛷️", 
    layout="wide"
)

# Header
st.title("🎿 LumAI Staff Optimization Dashboard")
st.markdown("*AI-powered staff scheduling for activity businesses*")

# Sidebar
st.sidebar.header("📊 Data Upload")
uploaded_file = st.sidebar.file_uploader(
    "Upload your booking data", 
    type=['xlsx', 'csv']
)

if uploaded_file is not None:
    # Load data
    if uploaded_file.name.endswith('.xlsx'):
        df = pd.read_excel(uploaded_file)
    else:
        df = pd.read_csv(uploaded_file)
    
    st.sidebar.success(f"✅ Loaded {len(df)} records")
    
    # Main dashboard tabs
    tab1, tab2, tab3, tab4 = st.tabs([
        "📈 Overview", 
        "👥 Staff Analysis", 
        "🔮 Predictions", 
        "⚡ Optimizer"
    ])
    
    with tab1:
        st.header("Business Performance Overview")
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Hours", "3,691.5", "↑ 10.8%")
        with col2:
            st.metric("Request Rate", "13.95%", "↓ 2.1%")
        with col3:
            st.metric("Revenue", "£438,488", "↑ 19.1%")
        with col4:
            st.metric("Avg Hourly Rate", "£118.82", "↑ 7.5%")
        
        # Revenue by week chart
        st.subheader("📊 Weekly Performance")
        
        # Sample data for demo
        weeks = list(range(50, 53)) + list(range(1, 16))
        revenue = [775, 22827, 28553, 49289, 16698, 12019, 30782, 11876, 
                  15741, 74563, 42744, 20413, 16027, 14015, 9219, 25487, 42627, 5140]
        
        fig = px.line(
            x=weeks[:len(revenue)], 
            y=revenue,
            title="Weekly Revenue Trend",
            labels={'x': 'Week Number', 'y': 'Revenue (£)'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.header("👥 Staff Performance Analysis")
        
        # Staff data
        staff_data = {
            'Instructor': ['ALEX', 'CHRIS', 'DAVID', 'GEORGE', 'HUW', 'MARC', 'RORY'],
            'Total Hours': [441, 411, 326.5, 263, 299.5, 504, 426.5],
            'Request Hours': [33.5, 85.5, 131, 49, 30, 128.5, 34],
            'Request Rate': [7.6, 20.8, 40.1, 18.6, 10.0, 25.5, 8.0]
        }
        
        staff_df = pd.DataFrame(staff_data)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Request rate by instructor
            fig = px.bar(
                staff_df, 
                x='Instructor', 
                y='Request Rate',
                title="Request Rate by Instructor (%)",
                color='Request Rate',
                color_continuous_scale='Reds'
            )
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Total hours vs requests
            fig = px.scatter(
                staff_df,
                x='Total Hours',
                y='Request Hours',
                size='Request Rate',
                hover_name='Instructor',
                title="Hours vs Request Pattern"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Staff optimization recommendations
        st.subheader("🎯 AI Recommendations")
        
        high_request = staff_df[staff_df['Request Rate'] > 20]['Instructor'].tolist()
        
        if high_request:
            st.warning(f"⚠️ High request rate detected for: {', '.join(high_request)}")
            st.info("💡 **Recommendation:** Consider pre-scheduling these popular instructors during peak weeks")
    
    with tab3:
        st.header("🔮 Demand Predictions")
        
        st.subheader("Weekly Demand Forecast")
        
        # Generate sample prediction data
        future_weeks = list(range(16, 26))
        predicted_hours = np.random.normal(200, 50, len(future_weeks))
        confidence_upper = predicted_hours + 30
        confidence_lower = predicted_hours - 30
        
        fig = go.Figure()
        
        # Add prediction line
        fig.add_trace(go.Scatter(
            x=future_weeks,
            y=predicted_hours,
            mode='lines+markers',
            name='Predicted Hours',
            line=dict(color='blue')
        ))
        
        # Add confidence interval
        fig.add_trace(go.Scatter(
            x=future_weeks + future_weeks[::-1],
            y=list(confidence_upper) + list(confidence_lower[::-1]),
            fill='toself',
            fillcolor='rgba(0,100,80,0.2)',
            line=dict(color='rgba(255,255,255,0)'),
            name='Confidence Interval'
        ))
        
        fig.update_layout(title="Next 10 Weeks Demand Forecast")
        st.plotly_chart(fig, use_container_width=True)
        
        # Peak period alerts
        st.subheader("📅 Peak Period Alerts")
        st.info("🔥 **High Demand Expected:** Week 20-22 (Easter holidays)")
        st.success("✅ **Optimal Staffing:** Week 18-19 (Normal demand)")
    
    with tab4:
        st.header("⚡ Staff Schedule Optimizer")
        
        st.subheader("Optimization Parameters")
        
        col1, col2 = st.columns(2)
        
        with col1:
            target_request_rate = st.slider(
                "Target Request Rate (%)", 
                min_value=5, 
                max_value=20, 
                value=8
            )
            
            max_hours_per_instructor = st.slider(
                "Max Hours per Instructor/Week", 
                min_value=20, 
                max_value=60, 
                value=40
            )
        
        with col2:
            priority_instructors = st.multiselect(
                "Priority Instructors",
                options=['ALEX', 'CHRIS', 'DAVID', 'MARC'],
                default=['DAVID', 'MARC']
            )
            
            optimization_goal = st.selectbox(
                "Optimization Goal",
                ["Minimize Requests", "Maximize Revenue", "Balance Workload"]
            )
        
        if st.button("🚀 Run Optimization", type="primary"):
            with st.spinner("Running AI optimization..."):
                # Simulate optimization
                import time
                time.sleep(2)
                
                st.success("✅ Optimization Complete!")
                
                # Show results
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Predicted Request Rate", "7.2%", "↓ 6.75%")
                with col2:
                    st.metric("Revenue Improvement", "£15,420", "↑ 3.5%")
                with col3:
                    st.metric("Staff Utilization", "87.3%", "↑ 12.1%")
                
                # Download optimized schedule
                st.download_button(
                    "📥 Download Optimized Schedule",
                    data="Sample optimized schedule data...",
                    file_name="optimized_schedule.csv",
                    mime="text/csv"
                )

else:
    # Welcome screen
    st.markdown("""
    ## Welcome to LumAI Staff Optimizer! 🎿
    
    Upload your booking data to get started with AI-powered staff optimization.
    
    ### What you'll get:
    - 📊 **Performance Analytics** - Deep insights into your booking patterns
    - 👥 **Staff Analysis** - Identify optimization opportunities  
    - 🔮 **Demand Forecasting** - Predict future booking trends
    - ⚡ **Smart Scheduling** - AI-optimized staff assignments
    
    ### Supported file formats:
    - Excel (.xlsx)
    - CSV (.csv)
    
    **Ready to optimize your business?** Upload your data using the sidebar! 👈
    """)
    
    # Demo button
    if st.button("🎯 Try Demo with Sample Data"):
        st.info("Demo mode activated! This shows how your data would look.")

# Footer
st.markdown("---")
st.markdown("*Powered by LumAI - Making activity booking smarter* 🚀")
