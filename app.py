import streamlit as st
import pandas as pd

st.title("IT Inventory Manager")

# Initialize inventory list
if "inventory" not in st.session_state:
    st.session_state.inventory = []

# Add new device
st.header("Add New Device")
name = st.text_input("Device Name")
device_type = st.selectbox("Device Type", ["Laptop", "Monitor", "Keyboard", "Mouse", "Other"])
assigned_to = st.text_input("Assigned To (Employee)")
serial = st.text_input("Serial Number")

if st.button("Add Device"):
    if name and device_type:
        st.session_state.inventory.append({
            "Name": name,
            "Type": device_type,
            "Assigned To": assigned_to,
            "Serial": serial
        })
        st.success(f"{name} added to inventory!")

# Display inventory
st.header("Current Inventory")
if st.session_state.inventory:
    df = pd.DataFrame(st.session_state.inventory)
    st.table(df)
else:
    st.write("No devices in inventory yet.")