import plotly.graph_objects as go

import plotly.express as px
from functions.data import download_data

ticker = 'NVDA'
df = download_data(ticker)

df['ME9'] = df['Close'].rolling(9).mean()
df['ME72'] = df['Close'].rolling(72).mean()

fig = go.Figure()

fig = px.line(
    df, 
    x = 'Date', 
    y = ['Close', 'ME9', 'ME72'], 
    title = f'{ticker} stock price.'
    )

fig.show()
