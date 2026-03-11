# Privacy Data Mapping Platform

A Streamlit application for building and visualizing privacy-focused data flows.

## What it does
Teams often know their systems, but not the paths personal data takes between them. This app turns a CSV of data transfers into an interactive graph that supports inventory, mapping, and vendor review conversations.

## Features
- Loads system-to-system transfer records from CSV
- Builds a directed graph of data flows
- Highlights external vendors and high-risk transfers
- Shows transfer summaries, legal basis placeholders, and common control gaps

## Stack
- Python 3.11
- Streamlit
- Pandas
- NetworkX
- Matplotlib

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Sample data fields
- source_system
- destination_system
- data_categories
- transfer_mechanism
- vendor
- cross_border

## Interview angle
This repo demonstrates how privacy engineering can support RoPA work, transfer mapping, vendor reviews, and privacy-by-design discovery sessions.
