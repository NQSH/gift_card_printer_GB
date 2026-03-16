import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A5, landscape
from reportlab.lib import colors
import tempfile
import os
import threading
import time


def generate_pdf(voucher_number, voucher_value, expiry_date):

    # create temporary pdf file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    pdf_path = temp_file.name
    temp_file.close()

    width, height = landscape(A5)

    c = canvas.Canvas(pdf_path, pagesize=landscape(A5))

    # ---- text color ----
    main_color = colors.HexColor("#0F2C40")
    voucher_number_color = colors.HexColor("#A67737")

    # voucher number
    c.setFillColor(voucher_number_color)
    c.setFont("Helvetica", 16)
    c.drawCentredString(width/2 - 20, height - 112, voucher_number)

    # description
    c.setFillColor(main_color)
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2 - 115, height - 175, "Pour une invitation bien-être")

    # value
    c.setFillColor(main_color)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width/2 - 115, height - 205, f"d’une valeur de {voucher_value}€")

    # expiry date
    c.setFillColor(main_color)
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2 - 80, height - 255, expiry_date)

    c.save()

    return pdf_path


def delete_temp_file_later(file_path):

    time.sleep(60)

    try:
        os.remove(file_path)
    except:
        pass


def preview_and_print():

    voucher_number = entry_voucher_number.get().upper()
    voucher_value = entry_value.get()
    expiry_date = entry_expiry_date.get()

    if not voucher_number or not voucher_value:
        messagebox.showerror("Error", "Please fill all fields")
        return

    pdf = generate_pdf(voucher_number, voucher_value, expiry_date)

    # open preview with default PDF viewer
    os.startfile(pdf)

    # delete temp file later
    threading.Thread(
        target=delete_temp_file_later,
        args=(pdf,),
        daemon=True
    ).start()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Gift Voucher Printer")
root.geometry("320x220")


tk.Label(root, text="Voucher Number").pack(pady=5)
entry_voucher_number = tk.Entry(root)
entry_voucher_number.pack()


tk.Label(root, text="Value (€)").pack(pady=5)
entry_value = tk.Entry(root)
entry_value.pack()


tk.Label(root, text="Expiry Date").pack(pady=5)
entry_expiry_date = tk.Entry(root)
entry_expiry_date.pack()


# default expiry date (+2 years)
default_expiry = (datetime.today() + timedelta(days=730)).strftime("%d/%m/%Y")
entry_expiry_date.insert(0, default_expiry)


tk.Button(
    root,
    text="Preview / Print",
    command=preview_and_print
).pack(pady=20)


root.mainloop()