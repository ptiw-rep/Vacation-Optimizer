import streamlit as st
import json
from datetime import date
from typing import Dict, Any
from source import optimize, format_report

st.set_page_config(page_title="Vacation Optimizer", layout="wide")

st.title("✈️ Vacation Optimizer")
st.markdown("Maximize your time off by strategically combining PTO with weekends and holidays!")

# Input form
with st.form("vacation_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        year = col1.number_input("Year", min_value=2024, max_value=2030, value=2026)
        pto_days = col1.number_input("Paid Leave Days (PTO)", min_value=1, max_value=100, value=10)
    
    with col2:
        # Public holidays input
        st.subheader("Public Holidays")
        holiday_count = st.number_input("Number of holidays", min_value=0, max_value=20, value=1)
        holidays = []
        for i in range(holiday_count):
            holiday_date = st.date_input(f"Holiday {i+1} date", value=date(2026, 1, 26), key=f"hol_date_{i}")
            holiday_name = st.text_input(f"Holiday {i+1} name", value="Republic Day", key=f"hol_name_{i}")
            holidays.append({"date": holiday_date.strftime("%Y-%m-%d"), "name": holiday_name})
        
        # Company days off input
        st.subheader("Company Days Off")
        company_count = st.number_input("Number of company days", min_value=0, max_value=20, value=1)
        company_days = []
        for i in range(company_count):
            comp_date = st.date_input(f"Company Day {i+1} date", value=date(2026, 2, 14), key=f"comp_date_{i}")
            comp_name = st.text_input(f"Company Day {i+1} name", value="Company Retreat", key=f"comp_name_{i}")
            company_days.append({"date": comp_date.strftime("%Y-%m-%d"), "name": comp_name})

    # Advanced options (collapsible)
    with st.expander("🔧 Advanced Options (Break Configuration)"):
        adv_col1, adv_col2, adv_col3 = st.columns(3)
        with adv_col1:
            min_break = st.number_input(
                "Min Break Length (days)",
                min_value=2,
                max_value=30,
                value=4,
                help="Minimum total length (including weekends/holidays) for a vacation block to be considered"
            )
        with adv_col2:
            max_break = st.number_input(
                "Max Break Length (days)",
                min_value=min_break,
                max_value=60,
                value=9,
                help="Maximum total length of a vacation block"
            )
        with adv_col3:
            spacing = st.number_input(
                "Spacing Between Breaks (days)",
                min_value=0,
                max_value=90,
                value=21,
                help="Minimum gap (in days) required between the end of one break and start of the next"
            )

    submitted = st.form_submit_button("Optimize My Vacation!")

if submitted:
    # Prepare parameters
    params = {
        "numberOfDays": pto_days,
        "year": year,
        "holidays": holidays,
        "companyDaysOff": company_days,
        "minBreakLength": min_break,
        "maxBreakLength": max_break,
        "spacingBetweenBreaks": spacing,
    }
    
    # Validate dates are in the correct year
    valid_input = True
    for h in holidays:
        if h["date"][:4] != str(year):
            st.error(f"Holiday date {h['date']} is not in {year}")
            valid_input = False
    
    for c in company_days:
        if c["date"][:4] != str(year):
            st.error(f"Company day {c['date']} is not in {year}")
            valid_input = False
    
    if valid_input:
        try:
            # Run optimization
            result = optimize(params)
            report = format_report(result, params)
            
            # Display results
            st.success("Optimization completed!")
            
            # Summary metrics
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Days Off", result.stats.total_days_off)
            col2.metric("PTO Used", result.stats.total_paid_leave)
            col3.metric("Weekends", result.stats.total_weekends)
            col4.metric("Holidays", result.stats.total_public_holidays)
            
            if result.stats.total_company_days > 0:
                st.metric("Company Days", result.stats.total_company_days)
            
            # Breaks details
            st.subheader("Recommended Breaks")
            if result.breaks:
                for i, brk in enumerate(result.breaks):
                    with st.expander(f"Break {i+1}: {brk.start_date} → {brk.end_date} ({brk.total_days} days)"):
                        st.write(f"**Paid Leave Used:** {brk.pto_days}")
                        st.write(f"**Weekends:** {brk.weekends}")
                        st.write(f"**Public Holidays:** {brk.public_holidays}")
                        if brk.company_days:
                            st.write(f"**Company Days:** {brk.company_days}")
                        
                        pto_dates = [d.date for d in brk.days if d.is_pto]
                        if pto_dates:
                            st.write(f"**PTO Dates:** {', '.join(pto_dates)}")
            else:
                st.info("No breaks were scheduled.")
            
            # Full report in text area
            st.subheader("Full Report")
            st.text_area("Report", report, height=400)
            
            # JSON output
            st.subheader("JSON Output")
            output_dict = {
                "breaks": [
                    {
                        "start_date": b.start_date,
                        "end_date": b.end_date,
                        "total_days": b.total_days,
                        "pto_days": b.pto_days,
                        "weekends": b.weekends,
                        "public_holidays": b.public_holidays,
                        "company_days": b.company_days
                    } for b in result.breaks
                ],
                "stats": {
                    "total_days_off": result.stats.total_days_off,
                    "total_paid_leave": result.stats.total_paid_leave,
                    "total_public_holidays": result.stats.total_public_holidays,
                    "total_weekends": result.stats.total_weekends,
                    "total_company_days": result.stats.total_company_days
                },
                "parameters_used": {
                    "minBreakLength": min_break,
                    "maxBreakLength": max_break,
                    "spacingBetweenBreaks": spacing,
                }
            }
            st.json(output_dict)
            
        except Exception as e:
            st.error(f"An error occurred during optimization: {str(e)}")
            st.exception(e)