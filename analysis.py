# 22f3001735@ds.study.iitm.ac.in

import marimo as mo

app = mo.App()

# --- Cell 1: Load or define dataset ---
@app.cell
def _(pd=__import__("pandas")):
    # Create simple dataset
    data = pd.DataFrame({
        "x": range(1, 11),
        "y": [i**2 for i in range(1, 11)]
    })
    # Data flows to next cells
    data
    return data

# --- Cell 2: Add interactive slider ---
@app.cell
def _(mo=mo):
    # Slider widget controlling number of points to show
    slider = mo.ui.slider(1, 10, value=5)
    slider
    return slider

# --- Cell 3: Use dependency on dataset + slider ---
@app.cell
def _(data, slider, mo=mo):
    # Filter dataset using slider value
    filtered = data.head(slider.value)

    # Dynamic markdown output
    md = mo.md(f"### Showing first {slider.value} rows 🟢" * slider.value)
    (filtered, md)
    return filtered, md
