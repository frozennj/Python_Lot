from flask import Flask, request, render_template_string
from itertools import combinations, permutations
from collections import Counter
import numpy as np
import random
import heapq

app = Flask(__name__)

def calculate_probabilities(numbers):
    all_digits = [int(digit) for number in numbers for digit in str(number)]
    digit_counts = Counter(all_digits)
    total_digits = sum(digit_counts.values())
    digit_probabilities = {digit: count / total_digits for digit, count in digit_counts.items()}
    return digit_probabilities

def generate_predictions(numbers, count=50):
    mean_value = np.mean(numbers)
    std_dev = np.std(numbers)
    predictions = [int(random.normalvariate(mean_value, std_dev)) for _ in range(count)]
    return predictions
    
def rearrange_data(data):
    # แบ่งข้อมูลเป็นบรรทัด
    lines = data.strip().split("\n")
    
    # จัดเก็บข้อมูลที่จัดเรียงแล้ว
    result = []
    
    # วน loop ทีละบรรทัด
    i = 0
    while i < len(lines):
        # รับชื่อหวย
        name = lines[i].strip()
        i += 1
        
        # รับข้อมูล 3 ตัวบน
        three_digit_label = lines[i].strip()
        i += 1
        three_digit_number = lines[i].strip()
        i += 1
        
        # รับข้อมูล 2 ตัวล่าง
        two_digit_label = lines[i].strip()
        i += 1
        two_digit_number = lines[i].strip()
        i += 1
        
        # จัดรูปแบบข้อมูลใหม่
        formatted_data = f"{name},{three_digit_label},{three_digit_number},{two_digit_label},{two_digit_number}"
        result.append(formatted_data)
    
    return result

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

# HTML Template รวมทั้งสองฟีเจอร์
HTML_TEMPLATE = """
<!doctype html>
<html>
<head>
    <title>Multi-Function App</title>
</head>
<!--    <h1>คำนวณความน่าจะเป็นและทำนายตัวเลข</h1>   
        <form method="post" action="/calculate">
        <label for="numbers">กรุณาป้อนชุดตัวเลข:</label>
        <input type="text" id="numbers" name="numbers" onkeyup="formatInput()" required>
        <button type="submit">คำนวณ</button>
    </form>

        <script>
            function formatInput() {
                let input = document.getElementById("numbers");
                let numbers = input.value.replace(/[^0-9]/g, "").match(/.{1,3}/g);
                if (numbers) {
                    input.value = numbers.join(", ");
                }
            }
        </script>
-->
<body>
    <h1>Multi-Function App</h1>
   
    <h2 style="background-color:Gray; color:white;">จับวิน 2 ตัว</h2>
    <form method="post" action="/generate_pairs">
        <input type="text" id="numbers" name="numbers" placeholder="e.g., 01234567" required>
        <button type="submit">สร้างชุดเลข</button>
    </form>
    {% if pair_result %}
    <h3>คู่ตัวเลขที่สร้าง:</h3>
    <p>{{ pair_result }}</p>
    {% endif %}

    <h2 style="background-color:Gray; color:white;">จับวิน 3 ตัว</h2>
    <form action="/winthree" method="post">
        <label>กรอกเลขไม่ต่ำกว่า 3 ตัว:</label><br>
        <input type="text" name="numbers_three" placeholder="e.g., 01234567" required>
        <button type="submit">สร้างชุดเลข</button>
    
    {% if total_combinations3 %} 
    <p>จำนวนชุดทั้งหมด: <strong>{{ total_combinations3 }}</strong> ชุด</p>
    {% endif %}
    {% if result_three_text %}  
    <h3>ผลลัพธ์ชุดเลข 3 ตัว (เรียงตามลำดับ):</h3>
    <textarea id="resultBox" rows="10" cols="50" readonly>{{ result_three_text }}</textarea><br>
    <button onclick="copyResult()">คัดลอกผลลัพธ์</button><br>
    <script>
        function copyResult(){
            var copyText = document.getElementById("resultBox");
            copyText.select();
            document.execCommand("copy");
            alert("คัดลอกผลลัพธ์เรียบร้อย!");
        }
    </script>
    {% endif %}
    </form>
    
    <h2 style="background-color:Gray; color:white;">จับวิน 4 ตัว</h2>
    <form action="/generate" method="post">
        <label>กรอกเลขไม่ต่ำกว่า 4 ตัว:</label><br>
        <input type="text" name="numbers" placeholder="e.g., 01234567" required>
        <button type="submit">สร้างชุดเลข</button>
    
    {% if total_combinations %} 
    <p>จำนวนชุดทั้งหมด: <strong>{{ total_combinations }}</strong> ชุด</p>
    {% endif %}
    {% if result_text %}  
    <h3>ผลลัพธ์ชุดเลข 4 ตัว (เรียงตามลำดับ):</h3>
    <textarea id="resultBox" rows="10" cols="50" readonly>{{ result_text }}</textarea><br>
    <button onclick="copyResult()">คัดลอกผลลัพธ์</button><br>
        <script>
        function copyResult(){
            var copyText = document.getElementById("resultBox");
            copyText.select();
            document.execCommand("copy");
            alert("คัดลอกผลลัพธ์เรียบร้อย!");
        }
    </script>
    {% endif %}
    </form>
    
    <h2 style="background-color:Gray; color:white;">จัดรูปแบบและเรียงตามเวลา</h2>
    <form action="/rearrange" method="POST">
        <h3>กรอกข้อมูล:</h3>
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

@app.route('/generate', methods=['POST'])
def generate():
    try:
        # รับค่าจากฟอร์ม
        numbers = request.form['numbers']

        # แปลงเลขให้อยู่ในรูปแบบลิสต์
        if ',' in numbers:  # ถ้าผู้ใช้ใส่เครื่องหมายจุลภาค
            number_list = list(map(int, numbers.split(',')))
        else:  # ถ้าผู้ใช้กรอกเลขติดกัน
            number_list = [int(num) for num in numbers]

        # ตรวจสอบว่ามีเลข 7 ตัว
        if len(number_list) < 4:
            return "<h3 style='color:red;'>กรุณากรอกเลข 7 ตัวเท่านั้น</h3><a href='/'>กลับไปหน้าหลัก</a>"

        # สร้างชุดเลข 4 ตัว (รวมทุกแบบที่สลับได้)
        permutations_4 = list(permutations(number_list, 4))

        # กำจัดเลขที่ซ้ำกัน (กรณีมีค่าเท่ากันในตำแหน่งต่าง)
        unique_combinations = sorted(set(permutations_4))
        
        # นับจำนวนชุดเลขทั้งหมด
        total_combinations = len(unique_combinations)
        
        # สร้างผลลัพธ์ในรูปแบบข้อความทั้งหมด
        result_text = ''.join(''.join(map(str, combo))+', ' for combo in unique_combinations)

        return render_template_string(HTML_TEMPLATE, result_text=result_text, total_combinations=total_combinations)

    except ValueError:
        return "<h3 style='color:red;'>กรุณากรอกเลขเป็นตัวเลข</h3><a href='/'>กลับไปหน้าหลัก</a>"

# สร้างชุดเลขและแสดงผล
@app.route('/winthree', methods=['POST'])
def winthree():
    try:
        # รับค่าจากฟอร์ม
        numbers_three = request.form['numbers_three']

        # แปลงเลขให้อยู่ในรูปแบบลิสต์
        if ',' in numbers_three:  # ถ้าผู้ใช้ใส่เครื่องหมายจุลภาค
            number_list3 = list(map(int, numbers_three.split(',')))
        else:  # ถ้าผู้ใช้กรอกเลขติดกัน
            number_list3 = [int(num) for num in numbers_three]

        # ตรวจสอบว่ามีเลข 7 ตัว
        if len(number_list3) < 3:
            return "<h3 style='color:red;'>กรุณากรอกเลข 7 ตัวเท่านั้น</h3><a href='/'>กลับไปหน้าหลัก</a>"

        # สร้างชุดเลข 4 ตัว (รวมทุกแบบที่สลับได้)
        permutations_3 = list(permutations(number_list3, 3))

        # กำจัดเลขที่ซ้ำกัน (กรณีมีค่าเท่ากันในตำแหน่งต่าง)
        unique_combinations_three = sorted(set(permutations_3))
        
        # นับจำนวนชุดเลขทั้งหมด
        total_combinations3 = len(unique_combinations_three)
        
        # สร้างผลลัพธ์ในรูปแบบข้อความทั้งหมด
        result_three_text = ''.join(''.join(map(str, combo))+', ' for combo in unique_combinations_three)

        return render_template_string(HTML_TEMPLATE, result_three_text=result_three_text, total_combinations3=total_combinations3)
        
    except ValueError:
        return "<h3 style='color:red;'>กรุณากรอกเลขเป็นตัวเลข</h3><a href='/'>กลับไปหน้าหลัก</a>"
        
@app.route('/check', methods=['GET', 'POST'])
def check():
    result = None
    if request.method == 'POST':
        input_data = request.form.get('data')
        if input_data:
            rearranged_result = rearrange_data(input_data)
            # แปลงผลลัพธ์เป็นข้อความเพื่อแสดงในหน้าเว็บ
            result = "\n".join(rearranged_result)
    
    return render_template_string('check.html', result=result)
    
@app.route('/calculate', methods=['POST'])
def calculate():
    numbers_str = request.form.get("numbers")
    
    try:
        numbers = [int(num.strip()) for num in numbers_str.split(',')]
    except ValueError:
        return "<h3>ข้อมูลที่ป้อนไม่ถูกต้อง กรุณากรอกตัวเลขที่คั่นด้วยจุลภาค</h3>"

    digit_probabilities = calculate_probabilities(numbers)
    
    # หาตัวเลขที่คาดว่าจะออกน้อยที่สุด 2 ตัว
    least_likely_digits = heapq.nsmallest(2, digit_probabilities, key=digit_probabilities.get)
    least_probabilities = [(digit, digit_probabilities[digit]) for digit in least_likely_digits]

    predictions = generate_predictions(numbers)
    
    # หาตัวเลขที่คาดว่าจะมากที่สุด 2 ตัว
    least_more_digits = heapq.nlargest(2, digit_probabilities, key=digit_probabilities.get)
    least_promore = [(digit, digit_probabilities[digit]) for digit in least_more_digits]


    # แสดงผลลัพธ์ที่คั่นด้วยเครื่องหมายจุลภาค
    result_html = "<h3>ผลลัพธ์:</h3>"
    result_html += "<p><strong>ความน่าจะเป็นของแต่ละตัวเลข:</strong></p><ul>"
    for digit, prob in digit_probabilities.items():
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2%}</li>"
    result_html += "</ul>"
    
    # แสดงตัวเลข 2 ตัวที่มีโอกาสเกิดน้อยที่สุด
    result_html += "<p><strong>สองตัวล่าง คาดว่าจะเกิดน้อยที่สุด:</strong></p><ul>"
    for digit, prob in least_probabilities:
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2%}</li>"
    result_html += "</ul>"
    
    result_html += "<p><strong>สองตัวบน ที่คาดว่าจะเกิดมากที่สุด:</strong></p><ul>"
    for digit, prob in least_promore:
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2%}</li>"
    result_html += "</ul>"
    
    result_html += f"<p><strong>ตัวเลขที่คาดว่าจะเกิด:</strong> {', '.join(map(str, predictions))}</p>"
    
    result_html += '<br><br><a href="/" style="text-decoration: none;"><button>ย้อนกลับไปหน้าแรก</button></a>'
    
    return result_html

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

@app.route('/generate_pairs', methods=['POST'])
def generate_pairs():
    input_numbers = request.form.get("numbers")
    pair_result = None
    if input_numbers and input_numbers.isdigit():
        pairs = ["".join(pair) for pair in combinations(input_numbers, 2)]
        reversed_pairs = [pair[::-1] for pair in pairs]
        all_pairs = pairs + reversed_pairs
        pair_result = f"ตัวเลขที่กลับแล้ว (including reversed): {', '.join(all_pairs)}"
    return render_template_string(HTML_TEMPLATE, pair_result=pair_result)

if __name__ == '__main__':
    #app.run(debug=True)
    app.run(host='0.0.0.0', port=5590, debug=True)
