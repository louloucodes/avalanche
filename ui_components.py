import streamlit as st
import pandas as pd
import plotly.graph_objects as go

def product_filter_ui() -> pd.DataFrame:
    """UI for filtering data by product and displaying a sample."""
    st.subheader("🔎 Filter sample data by product type")
    products = st.session_state['data']['product'].unique().tolist()
    product = st.selectbox("Select a product to filter by", options=["All"] + products)
    st.subheader("📂 Dataset Sample Preview")
    if product != "All":
        filtered_data = st.session_state['data'][st.session_state['data']['product'] == product]
    else:
        filtered_data = st.session_state['data']
    
    sample_size = min(5, len(filtered_data))
    if sample_size > 0:
        st.dataframe(filtered_data.sample(sample_size))
    else:
        st.write("No data to display for this filter.")
    return filtered_data

def visualize_scores(df: pd.DataFrame):
    """UI for visualizing sentiment scores with a Plotly histogram."""
    st.subheader("📊 Sentiment Score Distribution")
    product_to_highlight = st.selectbox(
        "Select a product to highlight in the chart",
        options=["None"] + df['product'].unique().tolist()
    )
    fig = go.Figure()
    fig.add_trace(go.Histogram(x=df['sentiment_score'], name='All Products', marker_color='#B0C4DE', histnorm='percent'))
    if product_to_highlight != "None":
        highlight_df = df[df['product'] == product_to_highlight]
        fig.add_trace(go.Histogram(x=highlight_df['sentiment_score'], name=product_to_highlight, marker_color='#FF6347', histnorm='percent'))
    fig.update_layout(barmode='overlay', title_text=f'Sentiment Distribution (Highlighting: {product_to_highlight})', xaxis_title_text='Sentiment Score', yaxis_title_text='Percentage of Reviews (%)', bargap=0.1)
    fig.update_traces(opacity=0.75)
    st.plotly_chart(fig, use_container_width=True)