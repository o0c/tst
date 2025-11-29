#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
مولد فاتورة PDF تفاعلية
Interactive PDF Invoice Generator
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
import os

def create_interactive_invoice(output_filename="invoice.pdf", products=None):
    """
    إنشاء فاتورة PDF تفاعلية
    
    Args:
        output_filename: اسم ملف PDF الناتج
        products: قائمة المنتجات (اختياري)
    """
    if products is None:
        products = [
            {"name": "منتج 1", "unit_price": 100, "quantity": 2},
            {"name": "منتج 2", "unit_price": 50, "quantity": 3},
            {"name": "منتج 3", "unit_price": 75, "quantity": 1},
        ]
    
    # إنشاء ملف PDF
    c = canvas.Canvas(output_filename, pagesize=A4)
    width, height = A4
    
    # العنوان
    c.setFont("Helvetica-Bold", 24)
    c.drawString(50, height - 50, "فاتورة")
    
    # معلومات الفاتورة
    c.setFont("Helvetica", 12)
    y_position = height - 100
    
    # جدول المنتجات
    table_data = []
    
    # رأس الجدول
    header = ["اسم المنتج", "سعر الوحدة", "الكمية", "المجموع"]
    table_data.append(header)
    
    # بيانات المنتجات
    total_sum = 0
    for product in products:
        product_total = product["unit_price"] * product["quantity"]
        total_sum += product_total
        row = [
            product["name"],
            f"{product['unit_price']:.2f}",
            str(product["quantity"]),
            f"{product_total:.2f}"
        ]
        table_data.append(row)
    
    # صف المجموع الكلي
    table_data.append(["", "", "المجموع الكلي:", f"{total_sum:.2f}"])
    
    # إنشاء الجدول
    table = Table(table_data, colWidths=[6*cm, 3*cm, 3*cm, 3*cm])
    
    # تنسيق الجدول
    table.setStyle(TableStyle([
        # رأس الجدول
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 14),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # صف المجموع الكلي
        ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, -1), (-1, -1), 14),
        ('TOPPADDING', (0, -1), (-1, -1), 12),
        
        # باقي الصفوف
        ('BACKGROUND', (0, 1), (-1, -2), colors.beige),
        ('TEXTCOLOR', (0, 1), (-1, -2), colors.black),
        ('FONTNAME', (0, 1), (-1, -2), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -2), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    # رسم الجدول
    table.wrapOn(c, width, height)
    table.drawOn(c, 50, height - 250)
    
    # حفظ الملف
    c.save()
    print(f"تم إنشاء الفاتورة بنجاح: {output_filename}")

def create_interactive_invoice_html(output_filename="invoice.html"):
    """
    إنشاء فاتورة HTML تفاعلية يمكن تحويلها إلى PDF
    """
    html_content = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>فاتورة تفاعلية</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Arial', sans-serif;
            padding: 20px;
            background-color: #f5f5f5;
        }
        
        .invoice-container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
            font-size: 28px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
        }
        
        th, td {
            padding: 12px;
            text-align: center;
            border: 1px solid #ddd;
        }
        
        th {
            background-color: #4CAF50;
            color: white;
            font-weight: bold;
        }
        
        tr:nth-child(even) {
            background-color: #f9f9f9;
        }
        
        .total-row {
            background-color: #e0e0e0 !important;
            font-weight: bold;
            font-size: 16px;
        }
        
        input {
            width: 100%;
            padding: 8px;
            border: 1px solid #ddd;
            border-radius: 4px;
            text-align: center;
        }
        
        input:focus {
            outline: none;
            border-color: #4CAF50;
        }
        
        .btn {
            background-color: #4CAF50;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 4px;
            cursor: pointer;
            font-size: 16px;
            margin: 5px;
        }
        
        .btn:hover {
            background-color: #45a049;
        }
        
        .btn-add {
            background-color: #2196F3;
        }
        
        .btn-add:hover {
            background-color: #0b7dda;
        }
        
        .btn-remove {
            background-color: #f44336;
        }
        
        .btn-remove:hover {
            background-color: #da190b;
        }
        
        .actions {
            margin-top: 20px;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="invoice-container">
        <h1>فاتورة تفاعلية</h1>
        <table id="invoiceTable">
            <thead>
                <tr>
                    <th>اسم المنتج</th>
                    <th>سعر الوحدة</th>
                    <th>الكمية</th>
                    <th>المجموع</th>
                    <th>إجراءات</th>
                </tr>
            </thead>
            <tbody id="productsBody">
                <tr>
                    <td><input type="text" class="product-name" placeholder="اسم المنتج"></td>
                    <td><input type="number" class="unit-price" placeholder="0.00" step="0.01" min="0"></td>
                    <td><input type="number" class="quantity" placeholder="0" min="0"></td>
                    <td class="total">0.00</td>
                    <td><button class="btn btn-remove" onclick="removeRow(this)">حذف</button></td>
                </tr>
            </tbody>
            <tfoot>
                <tr class="total-row">
                    <td colspan="3" style="text-align: left;">المجموع الكلي:</td>
                    <td id="grandTotal">0.00</td>
                    <td></td>
                </tr>
            </tfoot>
        </table>
        <div class="actions">
            <button class="btn btn-add" onclick="addRow()">إضافة منتج</button>
            <button class="btn" onclick="printPDF()">طباعة PDF</button>
        </div>
    </div>
    
    <script>
        function addRow() {
            const tbody = document.getElementById('productsBody');
            const newRow = tbody.insertRow();
            
            newRow.innerHTML = `
                <td><input type="text" class="product-name" placeholder="اسم المنتج"></td>
                <td><input type="number" class="unit-price" placeholder="0.00" step="0.01" min="0"></td>
                <td><input type="number" class="quantity" placeholder="0" min="0"></td>
                <td class="total">0.00</td>
                <td><button class="btn btn-remove" onclick="removeRow(this)">حذف</button></td>
            `;
            
            attachEventListeners(newRow);
        }
        
        function removeRow(button) {
            const row = button.closest('tr');
            row.remove();
            calculateTotals();
        }
        
        function attachEventListeners(row) {
            const unitPriceInput = row.querySelector('.unit-price');
            const quantityInput = row.querySelector('.quantity');
            
            unitPriceInput.addEventListener('input', calculateRowTotal);
            quantityInput.addEventListener('input', calculateRowTotal);
            
            function calculateRowTotal() {
                const unitPrice = parseFloat(unitPriceInput.value) || 0;
                const quantity = parseFloat(quantityInput.value) || 0;
                const total = unitPrice * quantity;
                row.querySelector('.total').textContent = total.toFixed(2);
                calculateTotals();
            }
        }
        
        function calculateTotals() {
            const rows = document.querySelectorAll('#productsBody tr');
            let grandTotal = 0;
            
            rows.forEach(row => {
                const totalCell = row.querySelector('.total');
                const total = parseFloat(totalCell.textContent) || 0;
                grandTotal += total;
            });
            
            document.getElementById('grandTotal').textContent = grandTotal.toFixed(2);
        }
        
        function printPDF() {
            window.print();
        }
        
        // إرفاق المستمعين للصف الأول
        document.addEventListener('DOMContentLoaded', function() {
            const firstRow = document.querySelector('#productsBody tr');
            attachEventListeners(firstRow);
        });
    </script>
</body>
</html>"""
    
    with open(output_filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"تم إنشاء الفاتورة التفاعلية HTML بنجاح: {output_filename}")
    print("يمكنك فتح الملف في المتصفح وطباعته كـ PDF")

if __name__ == "__main__":
    # إنشاء فاتورة PDF بسيطة
    create_interactive_invoice("invoice.pdf")
    
    # إنشاء فاتورة HTML تفاعلية
    create_interactive_invoice_html("invoice.html")
    
    print("\nتم إنشاء الملفات بنجاح!")
    print("- invoice.pdf: فاتورة PDF بسيطة")
    print("- invoice.html: فاتورة HTML تفاعلية (يمكن طباعتها كـ PDF)")
