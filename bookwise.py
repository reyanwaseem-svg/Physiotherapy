import streamlit as st
from datetime import date

st.set_page_config(page_title="ARJ Vertex - Physiotherapy", page_icon="💪", layout="centered")

st.title("💪 ARJ Vertex - Physiotherapy Clinic")
st.write("Treatment for Back Pain, Knee Pain and Shoulder Pain - Book Your Session")

st.divider()

# --- Doctors ---
st.subheader("👨‍⚕️ Our Physiotherapists")

doctors = {
    "Dr. Ayesha Khan - Back Pain Specialist": ["Back Pain", "Slip Disc", "Sciatica"],
    "Dr. Bilal Ahmed - Sports Injury Specialist": ["Sports Injury", "Knee Pain", "Shoulder Pain"],
    "Dr. Sana Malik - Neuro Physio": ["Paralysis Recovery", "Stroke Rehab", "Balance Issue"],
}

doctor = st.selectbox("Select Doctor", list(doctors.keys()))

st.write("**Speciality:**")
for s in doctors[doctor]:
    st.write(f"- {s}")

st.divider()

# --- Booking ---
st.subheader("📅 Book Your Session")

name = st.text_input("Enter Your Name")
phone = st.text_input("Mobile Number")
service = st.selectbox("What Is Your Problem?", doctors[doctor])
book_date = st.date_input("Select Date", date.today())
book_time = st.selectbox("Select Time", ["10:00 AM", "11:00 AM", "12:00 PM", "04:00 PM", "05:00 PM", "06:00 PM", "07:00 PM"])
sessions = st.selectbox("How Many Sessions?", ["1 Session - Rs. 1500", "5 Sessions - Rs. 6500", "10 Sessions - Rs. 12000"])

if st.button("✅ Confirm Booking", use_container_width=True):
    if name == "" or phone == "":
        st.error("Please enter your Name and Mobile Number first!")
    else:
        st.success(f"Thank you {name}! Your booking is confirmed.")
        st.info(f"**Doctor:** {doctor}\n\n**Service:** {service}\n\n**Date:** {book_date}\n\n**Time:** {book_time}\n\n**Package:** {sessions}")
        st.write("We will confirm you on WhatsApp.")

st.divider()
st.caption("ARJ Vertex - Clean & Simple Booking System")
