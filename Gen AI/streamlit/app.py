import streamlit as st
import pandas as pd
import numpy as np

# Title of the app
st.title("Hello Streamlit!")

# Add some content to test
st.write("This is a simple text")

## Create a Dataframe
df = pd.DataFrame({
    'first column': [1, 2, 3, 4],
    'second column': [10, 20, 30, 40]
})

# Display the DataFrame
st.write("Here is a DataFrame:")
st.dataframe(df)

# Display a line chart
st.write("Here is a line chart:")
chart_data = pd.DataFrame(
    np.random.randn(20,3), columns=['a', 'b', 'c']
)
st.line_chart(chart_data)