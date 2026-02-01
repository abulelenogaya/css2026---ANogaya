#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Feb  1 09:08:44 2026

@author: abulelenogaya
"""

import streamlit as st
import pandas as pd
import numpy as np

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

#st.image(
    #"https://cdn.pixabay.com/photo/2015/04/23/22/00/tree-736885_1280.jpg",
   # caption="Nature (Pixabay)"
#)

# Add a section for publications
st.header("Profile")
st.write(f"First-year Master’s student in Chemical Engineering specializing in process modeling and machine learning. Experienced in developing mathematical and data-driven models for chemical processes, with a strong background in core chemical engineering principles and computational methods. Highly motivated to apply machine learning techniques to process optimization, simulation, and decision-making in research and industrial settings.")
                
st.header("Education")
st.write(f"Bachelof of Engineering (Chemical) - Stellenbosch University")
st.write(f"Green Hydrogen Technology Short Course")

st.header("Projects")
st.write(f"7MW Solar PV Plant: Engineering, Procurement, and Construction of a ground-mounted Solar PV Facility")
st.write(f"Continuous Ash Dump Facility: Engineering, Procurement, and Construction of a Low-Pressure Services Plant for dust suppression and irrigation on the ash dump")
st.write(f"ATKSS Power Plant: Engineering, Procurement, and Construction of a Combustion Gas Turbine Generator")

st.header("Employment History")
st.write(f"Product Engineer, Wetility")
st.write(f"Product Engineer responsible for process optimization, technical problem-solving, and cross-functional support across product development and manufacturing.")
st.write(f"Project Engineer, Lesedi Nuclear Services")
st.write(f"Project Engineer in the Renewable Business Unit and Oil, Gas, and Power Business Unit for Business Development and Project Execution.")
st.write(f"Engineer in Training, Koeberg Nuclear Power Station")
st.write(f"System Engineer for the potable water treatment and demineralized water distribution systems for the nuclear and conventional islands.")

st.header(f"Skills")
st.write(f"Problem-Solving")
st.write(f"Time management")
st.write("")


st.header("References")
st.write(f"References are available upon request")


# Add a contact section
st.header("Contact Information")
email = "abulele.nogaya@gmail.com"
st.write(f"{email}.")