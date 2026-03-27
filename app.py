import streamlit as st
from datetime import date

# --- APP CONFIG ---
st.set_page_config(page_title="Surgery Ordering System", layout="centered")
st.title("🏥 Surgery Input & Ordering")
st.subheader("Novus Team Territory Management")

# --- FORM SECTIONS ---
with st.form("surgery_form"):
    st.write("### 1. Case Details")
    
    # Dropdowns for fixed selections
    location = st.selectbox("Location", ["North Pointe Lancaster (NPT)", "North Pointe Lebanon (NL)", "Lancaster General Hospital (LGH)"])
    doctor = st.selectbox("Doctor", ["Horning", "Stabile", "Brislin", "Sherman"])
    surgery_type = st.selectbox("Surgery Type", ["Quad ACL", "Rotator Cuff Repair", "Labral Repair"])
    
    # Date Picker
    case_date = st.date_input("Surgery Date", value=date.today())

    st.write("---")
    st.write("### 2. The 'Drops' (Ordering Menu)")
    st.info("Select the items needed for this case. Leave blank if none are required.")

    # Subsection: Sports
    st.write("**Sports Section**")
    sports_drops = st.multiselect("Select Sports Items:", ["4.75 SL", "Quad ACL kit"])

    # Subsection: FAAT
    st.write("**FAAT Section**")
    faat_drops = st.multiselect("Select FAAT Items:", ["Ti ankle tray", "5.0/7.0", "Dx instability kit"])

    # Submission Button
    submitted = st.form_submit_button("Create Surgery & Sync to Calendar")

# --- DATA PROCESSING ---
if submitted:
    # Logic to handle "None" or empty selections
    all_drops = sports_drops + faat_drops
    drops_summary = ", ".join(all_drops) if all_drops else "None"

    # Preview of what would be sent to the calendar
    st.success("✅ Surgery Request Captured!")
    st.write(f"**Calendar Event:** {doctor} | {surgery_type}")
    st.write(f"**Location:** {location}")
    st.write(f"**Date:** {case_date}")
    st.write(f"**Items to Bring:** {drops_summary}")
    
    # NEXT STEP: Integration with Google/Outlook Calendar API
