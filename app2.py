from flask import Flask, request, render_template_string

app = Flask(__name__)

# Fixed time data (predefined and unchangeable)
TIME_DATA = """
ดาวโจนส์ VIP	 00:00
ดาวโจนส์ VISA	 00:05
หุ้นดาวโจนส์	 01:30
สาละวัน VISA	 05:05
หวยลาวประตูชัย	 05:40
หลวงพระบาง VISA	 06:05
หวยลาวสันติภาพ	 06:40
เวียงจันทร์ VISA	 07:05
หวยประชาชนลาว	 07:40
ลาว VISA	 08:05
ลาว(EXTRA)	 08:20
หวยลาวเช้า	 08:20
นิเคอิ VIP เช้า	 09:00
นิเคอิ VISA (เช้า)	 09:05
หุ้นนิเคอิรอบเช้า	 09:20
จีน VIP เช้า	 10:00
จีน VISA (เช้า)	 10:05
ลาว TV	 10:10
จีนรอบเช้า	 10:20
ฮั่งเส็ง VIP เช้า	 10:30
ฮั่งเส็งรอบเช้า	 10:50
ฮั่งเส็ง VISA (เช้า)	 11:05
ไต้หวัน VIP	 11:30
ลาวพิเศษ	 11:50
ฮานอยสตาร์	 12:00
ฮ่องกง VISA	 12:05
หุ้นไต้หวัน	 12:10
เกาหลี VIP	 12:30
หุ้นเกาหลี	 12:50
นิเคอิปิดบ่าย	 12:50
นิเคอิ VISA (บ่าย)	 13:05
นิเคอิ VIP บ่าย	 13:20
จีนปิดรอบบ่าย	 13:45
จีน VISA (บ่าย)	 14:05
ฮานอย TV	 14:10
จีน VIP บ่าย	 14:20
ฮั่งเส็งปิดบ่าย	 14:50
ฮั่งเส็ง VISA (บ่าย)	 15:05
ฮั่งเส็ง VIP บ่าย	 15:20
หวยลาวสตาร์	 15:30
ฮานอย VISA	 15:45
หุ้นสิงคโปร์	 15:50
ฮานอยกาชาด	 16:10
หุ้นอินเดีย	 16:50
สิงคโปร์ VIP	 17:00
ฮานอยพิเศษ	 17:05
หุ้นอิยิปต์	 18:00
หวยมาเลย์	 18:05
หวยฮานอย	 18:10
ฮานอย(VIP)	 19:05
ฮานอยพัฒนา	 19:10
หวยลาวสามัคคี	 20:10
หวยลาว (ลาวพัฒนา)	 20:20
อังกฤษ VISA	 21:05
หวยลาวสามัคคี(VIP)	 21:20
อังกฤษ VIP	 21:40
หวยลาวสตาร์(VIP)	 21:45
หุ้นรัสเซีย	 22:00
หุ้นเยอรมัน	 22:00
หุ้นอังกฤษ	 22:00
เยอรมัน VISA	 22:05
เยอรมัน VIP	 22:40
รัสเซีย VISA	 23:05
ลาวกาชาด	 23:20
รัสเซีย VIP	 23:40
"""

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
        three_digit_number = prize_lines[i + 2].strip()  # Only take the number
        two_digit_number = prize_lines[i + 4].strip()  # Only take the number
        prize_entries.append({
            "name": name,
            "output": f"{name},{three_digit_number},{two_digit_number}"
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
    rearranged_result = None
    if prize_data:
        rearranged_result = map_and_sort_data(prize_data, TIME_DATA)
    return render_template_string(HTML_TEMPLATE, rearranged_result=rearranged_result)

if __name__ == '__main__':
    app.run(debug=True)
