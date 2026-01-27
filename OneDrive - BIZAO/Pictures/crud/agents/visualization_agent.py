
import os
import matplotlib.pyplot as plt
import pandas as pd

class VisualizationAgent:
    def visualize(self, data_source):
        """
        Visualizes the data from the given CSV file and saves a plot.
        Returns the path to the generated plot.
        """
        if not os.path.exists(data_source):
            return f"Data source not found: {data_source}"
        try:
            df = pd.read_csv(data_source)
        except Exception as e:
            return f"Failed to read data: {e}"

        # For demo: plot the first two columns if possible
        if df.shape[1] < 2:
            return "Not enough columns to plot."

        x_col, y_col = df.columns[:2]
        plt.figure(figsize=(8, 5))
        plt.plot(df[x_col], df[y_col], marker='o')
        plt.title(f"{y_col} vs {x_col}")
        plt.xlabel(x_col)
        plt.ylabel(y_col)
        plt.grid(True)
        plot_path = f"dashboard_{x_col}_vs_{y_col}.png"
        plt.savefig(plot_path)
        plt.close()
        return f"Visualization saved to {plot_path}"
