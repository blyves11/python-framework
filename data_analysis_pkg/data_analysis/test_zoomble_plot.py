import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

def create_interactive_plot(x, y, output_filename):




    # Create a Plotly figure with subplots (you can also use go.Figure() for single plots)
    fig = make_subplots(rows=1, cols=1, subplot_titles=["Zoomable and Interactable Plot"])

    # Add a scatter plot to the figure
    fig.add_trace(go.Scatter(x=x, y=y, mode='markers', marker=dict(size=6, color='blue'), name='Data'))



    fig.update_layout(
        title="Interactive Plot",
        xaxis_title="X Axis Title",
        yaxis_title="Y Axis Title",
        font=dict(
            family="Poppins",
            size=16,
            color="grey"
        ),
        legend=dict(
            font=dict(
                size=16,
                color="grey"
            ),
            bordercolor='rgba(0,0,0,0)'
        ),
        xaxis=dict(
            title=dict(
                font=dict(
                    size=16,
                    color="grey"
                )
            ),
            color="grey"
        ),
        yaxis=dict(
            title=dict(
                font=dict(
                    size=16,
                    color="grey"
                )
            ),
            color="grey"
        ),
        width=800,
        height=600,
    )

    pio.write_html(fig, file='interactive_plot.html', auto_open=True)




# Example usage:
x = np.linspace(0, 10, 100)
y = np.sin(x)

output_filename = "interactive_plot.html"
create_interactive_plot(x, y, output_filename)