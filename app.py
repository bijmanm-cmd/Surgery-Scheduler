import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# --- CONFIG & SESSION STATE ---
st.set_page_config(page_title="Novus Surgery Portal", layout="wide")

if "page" not in st.session_state:
    st.session_state.page = "main"
if "surgeries" not in st.session_state:
    st.session_state.surgeries = [] # Database of cases

# Navigation Functions
def go_to(page_name):
    st.session_state.page = page_name

# --- MAIN PAGE ---
if st.session_state.page == "main":
    st.title("🏥 Novus Territory Portal")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("📅 View Calendar", use_container_width=True):
            go_to("calendar")
    with col2:
        if st.button("📦 Drops List", use_container_width=True):
            go_to("drops")
    with col3:
        if st.button("➕ Add New Surgery", use_container_width=True):
            go_to("add")

# --- ADD NEW SURGERY PAGE ---
elif st.session_state.page == "add":
    st.button("⬅️ Back", on_click=go_to, args=("main",))
    st.header("New Surgery Entry")
    
    with st.form("new_case"):
        team = st.selectbox("Team", ["Legacy", "Reading", "United"])
        doctor = st.selectbox("Doctor", ["Horning", "Stabile", "Brislin", "Sherman"])
        location = st.selectbox("Location", ["NPT", "NL", "LGH"])
        surgery = st.selectbox("Surgery", ["Quad ACL", "Rotator Cuff Repair", "Labral Repair"])
        case_date = st.date_input("Surgery Date")
        
        st.write("**Select Drops (Select multiple)**")
        # Multiselect allows "Bacon" and "Pepperoni" logic
        s_drops = st.multiselect("Sports:", ["4.75 SL", "Quad ACL kit"])
        f_drops = st.multiselect("FAAT:", ["Ti ankle tray", "5.0/7.0", "Dx instability kit"])
        
        notes = st.text_input("Notes")
        
        if st.form_submit_button("Submit"):
            new_entry = {
                "team": team, "doctor": doctor, "location": location,
                "surgery": surgery, "date": case_date, 
                "drops": s_drops + f_drops, "notes": notes
            }
            st.session_state.surgeries.append(new_entry)
            st.success("Case Added!")

# --- DROPS LIST PAGE (The Logistics View) ---
elif st.session_state.page == "drops":
    st.button("⬅️ Back", on_click=go_to, args=("main",))
    
    # Date Pagination
    if "view_date" not in st.session_state:
        st.session_state.view_date = datetime.now().date()
    
    c1, c2, c3 = st.columns([1,2,1])
    with c1: 
        if st.button("⬅️ Previous Day"): st.session_state.view_date -= timedelta(days=1)
    with c2: 
        st.header(f"Packing List for: {st.session_state.view_date}")
    with c3: 
        if st.button("Next Day ➡️"): st.session_state.view_date += timedelta(days=1)

    # Filter logic: Surgery date must be view_date + 1
    target_surgery_date = st.session_state.view_date + timedelta(days=1)
    daily_cases = [s for s in st.session_state.surgeries if s['date'] == target_surgery_date]
    
    # Sort by Team Priority (Legacy > Reading > United)
    team_order = {"Legacy": 0, "Reading": 1, "United": 2}
    daily_cases.sort(key=lambda x: team_order.get(x['team'], 3))

    if daily_cases:
        # Resource Inventory Check (3+ items)
        all_drops_today = []
        for c in daily_cases: all_drops_today.extend(c['drops'])
        
        st.table(pd.DataFrame(daily_cases)[['team', 'doctor', 'location', 'drops', 'notes']])
        
        st.subheader("⚠️ High Demand Alerts")
        counts = pd.Series(all_drops_today).value_counts()
        high_demand = counts[counts >= 3]
        if not high_demand.empty:
            for item, count in high_demand.items():
                st.error(f"RESOURCE ALERT: {item} requested {count} times today!")
        else:
            st.write("No high-demand items for this date.")
    else:
        st.info("No drops scheduled to be packed today.")

# --- CALENDAR VIEW ---
elif st.session_state.page == "calendar":
    st.button("⬅️ Back", on_click=go_to, args=("main",))
    st.header("Team Calendar")
    # In a real app, we'd use a calendar component here
    st.write("Displaying all upcoming cases:")
    if st.session_state.surgeries:
        df = pd.DataFrame(st.session_state.surgeries)
        st.dataframe(df.sort_values("date"))
    else:
        st.write("Calendar is empty.")
