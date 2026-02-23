from flask import Flask, request, render_template, Response
from collections import Counter
import numpy as np
import random
import heapq
import csv
import io

app = Flask(__name__)

def rearrange_data(data):
    # แบ่งข้อมูลเป็นบรรทัด
    lines = data.strip().split("\n")
    
    # จัดเก็บข้อมูลที่จัดเรียงแล้ว
    result = []
    
    # วน loop ทีละบรรทัด
    i = 0
    while i < len(lines):
        # ถูกรางวัล
        name = lines[i].strip()
        i += 1      
        # 100.00
        one_digit_label = lines[i].strip()
        i += 1
        # ถูกรางวัล (ฮานอย(VIP) 27-Nov-2024 เวลา 19:05 น.)
        two_digit_number = lines[i].strip()
        i += 1
        # ยอดคงเหลือ
        three_digit_label = lines[i].strip()
        i += 1
        # 163.85
        four_digit_number = lines[i].strip()
        i += 1
        # 27-Nov-2024 19:35
        five_digit_number = lines[i].strip()
        i += 1
        
        # จัดรูปแบบข้อมูลใหม่
        formatted_data = f"{name}_{one_digit_label}_{two_digit_number}_{three_digit_label}_{four_digit_number}_{five_digit_number}"
        result.append(formatted_data)
    
    return result
    
@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        input_data = request.form.get('data')
        if input_data:
            rearranged_result = rearrange_data(input_data)
            # แปลงผลลัพธ์เป็นข้อความเพื่อแสดงในหน้าเว็บ
            result = "\n".join(rearranged_result)
    
    return render_template('check.html', result=result)

@app.route('/download', methods=['POST'])
def download_csv():
    input_data = request.form.get('data')
    if not input_data:
        return "No data provided", 400

    # จัดเรียงข้อมูล
    rearranged_result = rearrange_data(input_data)
    
    # สร้างไฟล์ CSV ในหน่วยความจำ
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "Name", "One Digit Label", "Two Digit Number", "Three Digit Label",
        "Four Digit Number", "Five Digit Number"
    ])
    writer.writerows(rearranged_result)
    output.seek(0)

    # ส่งไฟล์ CSV ให้ผู้ใช้งาน
    return Response(
        output,
        mimetype='text/csv',
        headers={"Content-Disposition": "attachment;filename=rearranged_data.csv"}
    )
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
