import pandas as pd
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title='Privacy Data Mapping Platform', layout='wide')
st.title('Privacy Data Mapping Platform')
st.write('Load a system flow file to visualize personal-data movement across your environment.')

uploaded = st.file_uploader('Upload CSV', type=['csv'])
df = pd.read_csv(uploaded) if uploaded else pd.read_csv('data/sample_flows.csv')

st.subheader('Transfer Inventory')
st.dataframe(df, use_container_width=True)

G = nx.DiGraph()
for _, row in df.iterrows():
    G.add_edge(
        row['source_system'],
        row['destination_system'],
        label=row['data_categories'],
        cross_border=str(row['cross_border']).lower() == 'true',
        vendor=str(row['vendor']).lower() == 'true',
    )

col1, col2 = st.columns([2, 1])
with col1:
    fig, ax = plt.subplots(figsize=(10, 6))
    pos = nx.spring_layout(G, seed=42)
    nx.draw(G, pos, with_labels=True, node_size=2500, font_size=9, ax=ax)
    edge_labels = {(u, v): data['label'] for u, v, data in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7, ax=ax)
    st.pyplot(fig)

with col2:
    st.subheader('Risk Summary')
    cross_border_count = int(df['cross_border'].astype(str).str.lower().eq('true').sum())
    vendor_count = int(df['vendor'].astype(str).str.lower().eq('true').sum())
    st.metric('Cross-border transfers', cross_border_count)
    st.metric('Vendor-connected flows', vendor_count)
    st.write('Suggested next steps:')
    st.write('- Validate transfer mechanism and security controls')
    st.write('- Confirm legal basis / contractual terms')
    st.write('- Review retention and minimization for each path')
