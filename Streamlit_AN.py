#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 09:08:44 2026

@author: abulelenogaya
"""

import streamlit as st
import pandas as pd
import numpy as np
import emoji as em

# Title of the app
st.title("Researcher Profile Page")

# Collect basic information
name = "Abulele Nogaya"
field = "Chemical Engineering"
institution = "University of Stellenbosch"

# Display basic profile information
st.header("Researcher Overview")
st.write(f"**Name:** {name}")
st.write(f"**Field of Research:** {field}")
st.write(f"**Institution:** {institution}")

st.divider()

#st.image(
    #"https://cdn.pixabay.com/photo/2015/04/23/22/00/tree-736885_1280.jpg",
   # caption="Nature (Pixabay)"
#)

# Add a section for publications
st.header("Profile")
st.write("First-year Master’s student in Chemical Engineering specializing in process modeling and machine learning. Experienced in developing mathematical and data-driven models for chemical processes, with a strong background in core chemical engineering principles and computational methods. Highly motivated to apply machine learning techniques to process optimization, simulation, and decision-making in research and industrial settings.")
                
st.divider()
st.header("Education")
st.write("Bachelof of Engineering (Chemical) - Stellenbosch University")
st.write("Green Hydrogen Technology Short Course - Stellenbosch University")

st.divider()
st.header("Projects")
st.subheader("**7MW Solar PV Plant**")
st.write("Engineering, Procurement, and Construction of a ground-mounted Solar PV Facility")
st.subheader("**Continuous Ash Dump Facility**")
st.write("Engineering, Procurement, and Construction of a Low-Pressure Services Plant for dust suppression and irrigation on the ash dump")
#st.subheader("OCGT Plant)
st.subheader("OCGT Plant")
#st.write("Procurement, and Construction of a Combustion Gas Turbine Generator")
st.write("Engineering, Procurement, and Construction of a Combustion Gas Turbine Generator")

st.divider()
st.header("Employment History")
st.subheader("**Product Engineer, Wetility**")
st.write("Product Engineer responsible for process optimization, technical problem-solving, and cross-functional support across product development and manufacturing.")
st.subheader("**Project Engineer, Lesedi Nuclear Services**")
st.write("Project Engineer in the Renewable Business Unit and Oil, Gas, and Power Business Unit for Business Development and Project Execution.")
st.subheader("**Engineer in Training, Koeberg Nuclear Power Station**")
st.write("System Engineer for the potable water treatment and demineralized water distribution systems for the nuclear and conventional islands.")

st.divider()
st.header("Skills")

st.write("Microsoft Office Suite")
st.write("Team Player")
st.write("Problem-Solving")
st.write("Time management")
st.write("Adaptability")

st.divider()
st.header("References")
st.write("References are available upon request")

st.divider()
# Add a contact section
st.header("Contact Information")
email = "abulele.nogaya@gmail.com"
number ="076 438 3793"
st.write(f"Email - {email}")
st.write(f"Contact Number - {number}")



