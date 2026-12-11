import os
# the input of the different shuttle stops and number of people at each stop
shuttle_stops = [
    ("Grant Hall", 20),
    ("Union/Alfred", 10),
    ("Union/Albert", 15),
    ("Union/Victoria", 25)
]
# this function divides the list into halves, sorts them and merges them together
def merge_sort(stops):
    # this is the base case meaning a list with one or no elements is already sorted
    if len(stops) <= 1:
        return stops
    #this finds the midpoint and divides the list into 2 halves
    mid = len(stops) // 2
    left = stops[:mid]
    right = stops[mid:]
    #sorts both halves of the list
    left = merge_sort(left)
    right = merge_sort(right)
    #this will merge the 2 sorted halves together
    return merge(left, right)
# this function will merge the sorted halves into a new list in descending order
def merge(left,right):
    results = []
    # this will keep track of the current position in each half
    i = 0
    j = 0
    #this continues comparing while both halves remaining elements
    while i < len(left) and j < len(right):
        # this will compare the crowd number and add the larger one first
        if left[i][1] > right[j][1]:
            results.append(left[i])
            i += 1
        else:
            results.append(right[j])
            j += 1
    results.extend(left[i:])
    results.extend(right[j:])
    return results
#this will apply merge sort to order the shuttle stops by crowd number
stops_order = merge_sort(shuttle_stops)
print(stops_order)
print(f"Needs an extra shuttle: {stops_order[0]}")
print(f"Ordered shuttle stops: {stops_order}")

import gradio as gr
import time
from html import escape

shuttle_stops = [
    ("Grant Hall", 20),
    ("Union/Alfred", 10),
    ("Union/Albert", 15),
    ("Union/Victoria", 25)
]
def merge_sort(stops, steps):
    if len(stops) <= 1:
        return stops

    mid = len(stops) // 2
    left = stops[:mid]
    right = stops[mid:]

    steps.append(([], left, right, "Dividing the list"))

    left = merge_sort(left, steps)
    right = merge_sort(right, steps)

    return merge(left, right, steps)

def merge(left, right, steps):
    results = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        message = f"Comparing {left[i]} and {right[j]}"

        if left[i][1] >= right[j][1]:
            results.append(left[i])
            i += 1
        else:
            results.append(right[j])
            j += 1
        steps.append((
            results.copy(),
            left[i:],
            right[j:],
            message
        ))
    results.extend(left[i:])
    results.extend(right[j:])


    steps.append((
        results.copy(),
        [],
        [],
        "Merge completed"
    ))
    return results

def create_visual(merged, left, right):

    display = ""

    for name, count in merged:
        display += f"<p style='background:green; color:white; padding:15px'>{escape(name)}: {count}</p>"

    for name, count in left:
        display += f"<p style='background:steelblue; color:white; padding:15px'>{escape(name)}: {count}</p>"

    for name, count in right:
        display += f"<p style='background:orange; color:black; padding:15px'>{escape(name)}: {count}</p>"

    return display

def simulate_merge_sort(stops):

    if not stops:
        raise gr.Error("Enter at least one shuttle stop.")

    validated = []

    for name, count in stops:

        if not isinstance(name, str) or not name.strip():
            raise gr.Error("Enter a valid shuttle stop name.")

        try:
            count = float(count)
        except (TypeError, ValueError):
            raise gr.Error("Enter a valid crowd count.")

        if count < 0 or not count.is_integer():
            raise gr.Error("Crowd counts must be positive whole numbers or zero.")

        validated.append((name.strip(), int(count)))

    steps = []

    steps.append(([], validated.copy(), [], "Original list"))

    ranked_stops = merge_sort(validated, steps)

    for merged, left, right, message in steps:

        visual = create_visual(merged, left, right)

        yield visual, message, ""

        time.sleep(1)

    if ranked_stops[0][1] == 0:
        recommendation = "No extra shuttle is needed."
    else:
        recommendation = f"Send an extra shuttle to {ranked_stops[0][0]}."

    yield (
        create_visual(ranked_stops, [], []),
        "Sorting complete!",
        recommendation
    )

demo = gr.Interface(
    fn=simulate_merge_sort,

    inputs=gr.Dataframe(
        headers=["Shuttle Stop", "Crowd Count"],
        datatype=["str", "number"],
        type="array",
        value=shuttle_stops,
        label="Enter Stop Information"
    ),

    outputs=[
        gr.HTML(label="Merge Sort Simulation"),
        gr.Textbox(label="Current Step"),
        gr.Textbox(label="Recommendation")
    ],

    title="Shuttle Bus Crowd Ranking",

    description="Watch Merge Sort rank shuttle stops from most crowded to least crowded."
)
demo.queue().launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
