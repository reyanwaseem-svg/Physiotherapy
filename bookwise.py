import streamlit as st

st.set_page_config(page_title="ARJ Vertex - Physiotherapy", page_icon="💪", layout="centered")

# Golden + Green Animated Background
st.markdown("""
<style>
.stApp {
    background: linear-gradient(-45deg, #1a1a2e, #16213e, #0f3460, #e94560, #f6c453);
    background-size: 400% 400%;
    animation: gradient 15s ease infinite;
    color: white;
}
@keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
</style>
""", unsafe_allow_html=True)

try:
    st.image("logo.jpg", width=200)
except:
    pass

st.title("💪 ARJ Vertex Physiotherapy")
st.write("Book your appointment in 30 seconds")
st.divider()

name = st.text_input("Your Name")
phone = st.text_input("Your Phone Number")
doctor = st.selectbox("Select Physiotherapist", ["Dr. Ayesha Khan", "Dr. Bilal Ahmed", "Dr. Sana Malik"])
service = st.selectbox("Select Service", ["Back Pain", "Knee Pain", "Shoulder Pain", "Sports Injury", "Slip Disc", "Sciatica", "Paralysis Recovery"])
date = st.date_input("Select Date")
time = st.selectbox("Select Time", ["10:00 AM", "11:00 AM", "12:00 PM", "2:00 PM", "4:00 PM", "6:00 PM", "8:00 PM"])

st.divider()

if st.button("✅ Confirm Booking on WhatsApp", use_container_width=True):
    if name and phone:
        message = f"Assalamualaikum, I want to book an appointment.%0AName: {name}%0APhone: {phone}%0APhysiotherapist: {doctor}%0AService: {service}%0ADate: {date}%0ATime: {time}"
        whatsapp_link = f"https://wa.me/923000000000?text={message}"
        st.success(f"Thank you {name}! Your booking is ready.")
        st.markdown(f"[👉 Click here to send on WhatsApp]({whatsapp_link})")
    else:
        st.error("Please enter your Name and Phone Number")

st.caption("Powered by ARJ Vertex")
