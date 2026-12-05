
import pandas as pd
import plotly.express as px


def recommend_chart(df, x_column=None, y_column=None):

    if x_column is None or x_column not in df.columns:
        return "histogram"

    if y_column is None or y_column not in df.columns:
        return "bar"

    x_is_numeric = pd.api.types.is_numeric_dtype(
        df[x_column]
    )

    y_is_numeric = pd.api.types.is_numeric_dtype(
        df[y_column]
    )

    if x_is_numeric and y_is_numeric:
        return "scatter"

    if not x_is_numeric and y_is_numeric:
        return "bar"

    return "bar"


def create_chart(df, chart_type, x_column, y_column=None):

    if x_column not in df.columns:
        raise ValueError("Selected X column does not exist.")

    if y_column is not None and y_column not in df.columns:
        raise ValueError("Selected Y column does not exist.")

    if chart_type == "bar":

        if y_column is None:
            raise ValueError("Bar chart requires a Y column.")

        chart_df = df.groupby(x_column)[y_column].sum().reset_index()

        fig = px.bar(
            chart_df,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}"
        )

    elif chart_type == "line":

        if y_column is None:
            raise ValueError("Line chart requires a Y column.")

        chart_df = df.groupby(x_column)[y_column].sum().reset_index()

        fig = px.line(
            chart_df,
            x=x_column,
            y=y_column,
            title=f"{y_column} Trend"
        )

    elif chart_type == "scatter":

        if y_column is None:
            raise ValueError("Scatter chart requires a Y column.")

        fig = px.scatter(
            df,
            x=x_column,
            y=y_column,
            title=f"{x_column} vs {y_column}"
        )

    elif chart_type == "histogram":

        fig = px.histogram(
            df,
            x=x_column,
            title=f"Distribution of {x_column}"
        )

    elif chart_type == "box":

        fig = px.box(
            df,
            x=x_column,
            y=y_column,
            title=f"{y_column} by {x_column}"
        )

    else:

        raise ValueError("Unsupported chart type.")

    fig.update_layout(
        template="plotly_dark",
        height=500
    )

    return fig
