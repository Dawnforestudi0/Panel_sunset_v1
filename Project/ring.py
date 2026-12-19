import plotly.graph_objects as go

# (label, start angle, end angle, color)
STAGES = [
    ("Purchase<br>& install", 0, 30, "#6C9CF2"),
    ("In use", 30, 240, "#4FD1C5"),
    ("End<br>of life", 240, 285, "#F28B6E"),
    ("Collect", 285, 320, "#A78BFA"),
    ("Recycle<br>/ reuse", 320, 360, "#7BD88F"),
]

def stage_ring(angle=None, median_angle=None, year=None, install_year=None, median_year=None):
    fig = go.Figure()
    for label, a, b, color in STAGES:
        fig.add_trace(go.Barpolar(
            marker_line_color="white", marker_line_width=3,
            r=[1],
            theta=[(a + b) / 2],     # centre of this wedge
            width=[b - a],           # size of this wedge             
            marker_color=color,
            hoverinfo="skip",
            showlegend=False,
        ))
        # stage label drawn on top of the wedge
        label_angle = 80 if label == "In use" else (a + b) / 2
        fig.add_trace(go.Scatterpolar(
            r=[0.78], theta=[label_angle], mode="text", text=[label],
            textfont=dict(color="#0E1320", size=13),
            hoverinfo="skip", showlegend=False,
        ))

    if angle is not None:                               # star + note
        fig.add_trace(go.Scatterpolar(
            r=[0.3], theta=[angle], mode="markers+text",
            marker=dict(symbol="star", size=24, color="#F6B73C",
                        line=dict(color="#0E1320", width=1.5)),
            text=[f"Your panel"],       
            textposition="bottom center",
            textfont=dict(size=12, color="#1B2340"),
            hoverinfo="skip", showlegend=False,
        ))

        
    if median_angle is not None:                        # diamond + note
        fig.add_trace(go.Scatterpolar(
            r=[0.85], theta=[median_angle], mode="markers+text",
            marker=dict(symbol="diamond", size=16, color="#FFFFFF",
                        line=dict(color="#1B2340", width=1.5)),
            text=[f"Postcode median"],
            textposition="top center",
            textfont=dict(size=12, color="#1B2340"),
            hoverinfo="skip", showlegend=False,
        ))



    if year is not None:                                      # NEW: year label in the centre
        fig.add_annotation(
            text=f"<b>{year}</b>", x=0.5, y=0.5, xref="paper", yref="paper",
            showarrow=False, font=dict(size=30, color="#C98A00"),
        )


    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        polar=dict(
            hole=0.45,                                        # empty centre (the sun goes here later)
            radialaxis=dict(visible=False, range=[0, 1]),
            angularaxis=dict(rotation=90, direction="clockwise",   # 0 deg at the top, clockwise
                             showticklabels=False, showgrid=False, showline=False, ticks=""),
            bgcolor="rgba(0,0,0,0)",
        ),
        margin=dict(l=10, r=10, t=10, b=10),
        height=420,
    )
    return fig