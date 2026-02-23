from flask import Flask, request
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

def generate_predictions(numbers, count=15):
    mean_value = np.mean(numbers)
    std_dev = np.std(numbers)
    predictions = [int(random.normalvariate(mean_value, std_dev)) for _ in range(count)]
    return predictions

@app.route('/')
def index():
    return '''
        <h1>คำนวณความน่าจะเป็นและทำนายตัวเลข</h1>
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
    '''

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

    # แสดงผลลัพธ์ที่คั่นด้วยเครื่องหมายจุลภาค
    result_html = "<h3>ผลลัพธ์:</h3>"
    result_html += "<p><strong>ความน่าจะเป็นของแต่ละตัวเลข:</strong></p><ul>"
    for digit, prob in digit_probabilities.items():
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2%}</li>"
    result_html += "</ul>"
    
    # แสดงตัวเลข 2 ตัวที่มีโอกาสเกิดน้อยที่สุด
    result_html += "<p><strong>ตัวเลขที่คาดว่าจะเกิดน้อยที่สุด:</strong></p><ul>"
    for digit, prob in least_probabilities:
        result_html += f"<li>เลข {digit}: ความน่าจะเป็น {prob:.2%}</li>"
    result_html += "</ul>"
    
    result_html += f"<p><strong>ตัวเลขที่คาดว่าจะเกิด:</strong> {', '.join(map(str, predictions))}</p>"
    
    result_html += '<br><br><a href="/" style="text-decoration: none;"><button>ย้อนกลับไปหน้าแรก</button></a>'
    
    return result_html

if __name__ == '__main__':
    app.run(debug=True)
