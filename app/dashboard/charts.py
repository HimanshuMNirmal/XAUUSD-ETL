import plotly.graph_objects as go
import plotly.express as px

def create_price_chart(df):

    sorted_df = df.sort_values(by='timestamp')
    figure = go.Figure(
        data=[
            go.Candlestick(
                x=sorted_df["timestamp"],
                open=sorted_df["open_price"],
                high=sorted_df["high_price"],
                low=sorted_df["low_price"],
                close=sorted_df["close_price"]
            )
        ]
    )

    figure.update_layout(
        title="XAU/USD Candlestick Chart",
        xaxis_title="Time",
        yaxis_title="Price",
    )
    return figure

def create_sma_chart(df, period=10):
    sorted_df = df.sort_values(by='timestamp')
    figure = px.line(sorted_df, x='timestamp', y=f'sma_{period}')
    figure.update_layout(
        title=f"SMA {period} Chart",
        xaxis_title="Time",
        yaxis_title="Price",
    )
    return figure


def create_volatility_chart(df):
    sorted_df = df.sort_values(by='timestamp')
    figure = px.line(sorted_df, x='timestamp', y='volatility_percent')
    figure.update_layout(
        title="Volatility Chart",
        xaxis_title="Time",
        yaxis_title="Volatility %",
    )
    return figure

def create_direction_chart(df):

    direction_counts = df['candle_direction'].value_counts()
    figure = px.pie(values=direction_counts.values, names=direction_counts.index)
    figure.update_layout(
        title="Direction Chart",
        xaxis_title="Time",
        yaxis_title="Direction",
    )
    return figure

def create_wick_chart(df):

    sorted_df = df.sort_values(by="timestamp")

    figure = go.Figure()

    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["upper_wick"],
            mode="lines",
            name="Upper Wick"
        )
    )

    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["lower_wick"],
            mode="lines",
            name="Lower Wick"
        )
    )

    figure.update_layout(
        title="Wick Chart",
        xaxis_title="Time",
        yaxis_title="Wick",
    )

    return figure

def create_body_range_chart(df):
    sorted_df = df.sort_values(by="timestamp")
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["candle_body"],
            mode="lines",
            name="Candle Body"
        )
    )
    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["range_size"],
            mode="lines",
            name="Full Range"
        )
    )
    figure.update_layout(
        title="Candle Body vs Full Range",
        xaxis_title="Time",
        yaxis_title="Price Movement"
    )
    return figure

def create_spread_histogram(df):
    figure = px.histogram(
        df,
        x="spread",
        nbins=30,
        title="Spread Distribution"
    )
    return figure

def create_moving_average_chart(df):
    sorted_df = df.sort_values(by="timestamp")
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["close_price"],
            mode="lines",
            name="Close Price"
        )
    )
    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["ma_5"],
            mode="lines",
            name="MA 5"
        )
    )
    figure.add_trace(
        go.Scatter(
            x=sorted_df["timestamp"],
            y=sorted_df["ma_20"],
            mode="lines",
            name="MA 20"
        )
    )
    figure.update_layout(
        title="Moving Average Analysis",
        xaxis_title="Time",
        yaxis_title="Price"
    )
    return figure

def create_volatility_chart(df):
    sorted_df = df.sort_values(by="timestamp")
    figure = go.Figure()
    figure.add_trace(
        go.Bar(
            x=sorted_df["timestamp"],
            y=sorted_df["volatility_percent"],
            name="Volatility %"
        )
    )
    figure.update_layout(
        title="Volatility Analysis",
        xaxis_title="Time",
        yaxis_title="Volatility %"
    )
    return figure