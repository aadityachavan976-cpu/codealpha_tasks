
import plotly.graph_objects as go
from collections import Counter


def get_top_objects(detections, limit=10):
    counts = Counter(detections)
    return counts.most_common(limit)


def create_object_chart(detections):
    top_objects = get_top_objects(detections)

    if not top_objects:
        return None

    labels = [item[0] for item in top_objects]
    values = [item[1] for item in top_objects]

    fig = go.Figure(
        data=[
            go.Bar(
                x=labels,
                y=values,
                text=values,
                textposition="auto"
            )
        ]
    )

    fig.update_layout(
        title="Object Detection Analytics",
        xaxis_title="Object Class",
        yaxis_title="Detection Count",
        template="plotly_dark",
        showlegend=False
    )

    return fig
