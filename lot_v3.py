from flask import Flask, request
from collections import Counter

app = Flask(__name__)

def calculate_probabilities(numbers):
    # แยกตัวเลขแต่ละหลัก
    all_digits = [int(digit) for number in numbers for digit in str(number)]
    digit_counts = Counter(all_digits)
    total_digits = sum(digit_counts.values())
    # คำนวณความน่าจะเป็น
    digit_probabilities = {digit: (count / total_digits) * 100 for digit, count in digit_counts.items()}
    # เติม 0% ให้ตัวเลขที่ไม่มีในข้อมูล
    for digit in range(10):
        if digit not in digit_probabilities:
            digit_probabilities[digit] = 0.0
    # เรียงลำดับจากน้อยไปมาก
    sorted_probabilities = sorted(digit_probabilities.items(), key=lambda x: x[1])
    return sorted_probabilities

@app.route('/')
def index():
    return '''
        <h1>คำนวณความน่าจะเป็นของตัวเลข</h1>
        <form method="post" action="/calculate">
            <label for="numbers">กรุณาป้อนชุดตัวเลข (คั่นด้วยเครื่องหมายจุลภาค):</label>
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
    '''

@app.route('/calculate', methods=['POST'])
def calculate():
    numbers_str = request.form.get("numbers")
    
    try:
        numbers = [int(num.strip()) for num in numbers_str.split(',')]
    except ValueError:
        return "<h3>ข้อมูลที่ป้อนไม่ถูกต้อง กรุณากรอกตัวเลขที่คั่นด้วยจุลภาค</h3>"

    # คำนวณความน่าจะเป็นของแต่ละหลัก
    sorted_probabilities = calculate_probabilities(numbers)
    
    # แสดงผลลัพธ์ใน HTML
    result_html = "<h3>ผลลัพธ์:</h3>"
    result_html += "<p><strong>ความน่าจะเป็นของตัวเลข 0-9:</strong></p><ul>"
    for digit, prob in sorted_probabilities:
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2f}%</li>"
    result_html += "</ul>"
    result_html += '<br><br><a href="/" style="text-decoration: none;"><button>ย้อนกลับไปหน้าแรก</button></a>'
    
    return result_html

if __name__ == '__main__':
    app.run(port=7000,debug=True)
