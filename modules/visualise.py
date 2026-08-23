import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from exceptions import ColumnNotFoundError, VisualizationError


def plot(df, kind="auto", x=None, y=None, target=None, x_size=10, y_size=6, title=None):
    if df is None or df.empty:
        raise VisualizationError("Cannot render plots on an empty DataFrame.")

    for col in [x, y]:
        if col not in df.columns:
            raise ColumnNotFoundError(col, df.columns)

    try:
        plt.figure(figsize=(x_size, y_size))
        kind = kind.lower()
        if kind == "auto":
            if x and y:
                kind = "scatter" if pd.api.types.is_numeric_dtype(df[x]) else "bar"
            elif x:
                kind = "hist" if pd.api.types.is_numeric_dtype(df[x]) else "count"

        if kind == "hist":
            sns.histplot(data=df, x=x, kde=True, hue=target)
        elif kind == "scatter":
            sns.scatterplot(data=df, x=x, y=y, hue=target)
        elif kind == "bar":
            sns.barplot(data=df, x=x, y=y, hue=target)
        elif kind == "correlation":
            num_df = df.select_dtypes(include=[np.number])
            sns.heatmap(num_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
        else:
            raise VisualizationError(
                f"Unsupported plot type: '{kind}'. Use 'hist', 'scatter', 'bar' or 'correlation'."
            )

        if title:
            plt.title(f"{kind.capitalize()} Plot" + (f" for {x}" if x else ""))
        else:
            plt.title(f"{kind.capitalize()} Plot" + (f" for {x}" if x else ""))
        plt.tight_layout()
        plt.show()
    except Exception as e:
        if isinstance(e, (VisualizationError, ColumnNotFoundError)):
            raise e
        raise VisualizationError(f"Plotting failed: {str(e)}") from e


def plot_dual_axis(
    df, x, y1, y2, y1_kind="line", y2_kind="line", x_size=12, y_size=7, title=None
):
    if df is None or df.empty:
        raise VisualizationError("Cannot render plots on an empty DataFrame.")

    for col in [x, y1, y2]:
        if col not in df.columns:
            raise ColumnNotFoundError(col, df.columns)

    valid_kinds = {"line", "bar"}
    if y1_kind not in valid_kinds:
        raise VisualizationError(
            f"Unsupported plot type for y1: '{y1_kind}'. Use 'line' or 'bar'."
        )
    if y2_kind not in valid_kinds:
        raise VisualizationError(
            f"Unsupported plot type for y2: '{y2_kind}'. Use 'line' or 'bar'."
        )

    try:
        fig, ax1 = plt.subplots(figsize=(x_size, y_size))
        ax2 = ax1.twinx()

        color1, color2 = "tab:blue", "tab:orange"

        # Plot Y1
        if y1_kind == "line":
            ax1.plot(df[x], df[y1], color=color1, label=y1, linewidth=2)
        elif y1_kind == "bar":
            ax1.bar(df[x], df[y1], color=color1, alpha=0.6, label=y1)
        else:
            raise VisualizationError(
                f"Unsupported plot type for y1: '{y1_kind}'. Use 'line' or 'bar'."
            )

        ax1.set_xlabel(x.capitalize(), fontweight="bold")
        ax1.set_ylabel(y1.capitalize(), color=color1, fontweight="bold")
        ax1.tick_params(axis="y", labelcolor=color1)

        # Plot Y2
        if y2_kind == "line":
            ax2.plot(df[x], df[y2], color=color2, label=y2, linewidth=2)
        elif y2_kind == "bar":
            ax2.bar(df[x], df[y2], color=color2, alpha=0.6, label=y2)
        else:
            raise VisualizationError(
                f"Unsupported plot type for y2: '{y2_kind}'. Use 'line' or 'bar'."
            )

        ax2.set_ylabel(y2.capitalize(), color=color2, fontweight="bold")
        ax2.tick_params(axis="y", labelcolor=color2)

        chart_title = (
            title
            or f"{y1.capitalize()} (Left) vs {y2.capitalize()} (Right) over {x.capitalize()}"
        )
        plt.title(chart_title, fontsize=14, fontweight="bold", pad=15)
        ax1.grid(True, linestyle="--", alpha=0.5)

        fig.tight_layout()
        plt.show()
    except Exception as e:
        if isinstance(e, (VisualizationError, ColumnNotFoundError)):
            raise e
        raise VisualizationError(f"Plotting failed: {str(e)}") from e
