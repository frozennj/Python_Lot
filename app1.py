from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>จัดเรียงข้อมูลตามเวลา</title>
</head>
<body>
    <h2>จัดรูปแบบและเรียงข้อมูลหวยตามเวลา</h2>
    <form action="/rearrange" method="POST">
        <h3>กรอกข้อมูลหวย:</h3>
        <textarea name="data" rows="10" cols="70" placeholder="กรอกข้อมูลหวยที่นี่..."></textarea><br><br>
        <h3>กรอกข้อมูลเวลาที่กำหนด:</h3>
        <textarea name="time_data" rows="10" cols="70" placeholder="กรอกข้อมูลเวลา..."></textarea><br><br>
        <button type="submit">จัดเรียงข้อมูล</button>
    </form>
    {% if rearranged_result %}
    <h3>ผลลัพธ์ที่จัดเรียงแล้ว:</h3>
    <pre>{{ rearranged_result }}</pre>
    {% endif %}
</body>
</html>
"""

def map_and_sort_data(prize_data, time_data):
    # Process prize data
    prize_lines = prize_data.strip().split("\n")
    prize_entries = []
    for i in range(0, len(prize_lines), 5):  # Each prize has 5 lines
        name = prize_lines[i].strip()
        three_digit_label = prize_lines[i + 1].strip()
        three_digit_number = prize_lines[i + 2].strip()
        two_digit_label = prize_lines[i + 3].strip()
        two_digit_number = prize_lines[i + 4].strip()
        prize_entries.append({
            "name": name,
            "output": f"{name},{three_digit_label},{three_digit_number},{two_digit_label},{two_digit_number}"
        })

    # Process time data
    time_lines = time_data.strip().split("\n")
    time_map = {}
    for line in time_lines:
        if "\t" in line:
            name, time = line.rsplit("\t", 1)  # Split by the last tab
            time_map[name.strip()] = time.strip()

    # Match time with prize data
    matched_data = []
    for entry in prize_entries:
        name = entry["name"]
        if name in time_map:
            matched_data.append({
                "time": time_map[name],
                "output": entry["output"]
            })

    # Sort by time
    sorted_data = sorted(matched_data, key=lambda x: x["time"])

    # Format the sorted output
    return "\n".join([item["output"] for item in sorted_data])

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/rearrange', methods=['POST'])
def rearrange():
    prize_data = request.form.get('data')
    time_data = request.form.get('time_data')
    rearranged_result = None
    if prize_data and time_data:
        rearranged_result = map_and_sort_data(prize_data, time_data)
    return render_template_string(HTML_TEMPLATE, rearranged_result=rearranged_result)

if __name__ == '__main__':
    app.run(debug=True)
