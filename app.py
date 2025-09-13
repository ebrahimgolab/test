import streamlit as st
import pandas as pd

st.set_page_config(page_title="Autotrading Dashboard (test)")
st.title("✅ Streamlit up & running")
st.write("If you see this, the deploy path and permissions are correct.")

# یک نمودار تستی کوچک
df = pd.DataFrame({"x":[1,2,3,4,5], "y":[1,4,9,16,25]})
st.line_chart(df.set_index("x"))
