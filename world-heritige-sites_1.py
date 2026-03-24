import gradio as gr
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

sites = {
    2004: {"Norway" : 5, "Sweden" : 13, "Denmark" : 4},
    2022: {"Norway" : 8, "Sweden" : 15, "Denmark" : 10}
}

# TODO: start norway at the bottom (0) ///
# TODO: add color pink color with figma colors ///
# TODO: add 2004 as a second bar chart


with gr.Blocks(theme=gr.themes.Soft()) as app:
    gr.Markdown("## World Heritage Sites in Scandinavia")
    with gr.Row():
        bar_chart = gr.BarPlot(
            value=pd.DataFrame(
                {
                    "Country": list(sites[2022].keys()),
                    "Number of Sites": list(sites[2022].values()),
                }
            ),
            color="Country",
            color_map={"Norway": "#242C46", "Sweden": "#ff5999", "Denmark": "#EB4A38"},
            x="Country",
            y="Number of Sites",
            title="World Heritage Sites in 2022",
            x_title="Country",
            y_title="Number of Sites",
            y_lim=[0, max(sites[2022].values())],
            container=False,
            x_axis_labels_visible=False,

        )
        bar_chart = gr.BarPlot(
            value=pd.DataFrame(
                {
                    "Country": list(sites[2004].keys()),
                    "Number of Sites": list(sites[2004].values()),
                }
            ),
            color="Country",
            color_map={"Norway": "#242C46", "Sweden": "#2D69D3", "Denmark": "#EB4A38"},
            x="Country",
            y="Number of Sites",
            title="World Heritage Sites in 2004",
            x_title="Country",
            y_title="Number of Sites",
            y_lim=[0, None],

        )
app.launch()