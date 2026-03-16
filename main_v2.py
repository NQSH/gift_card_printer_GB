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
import subprocess

try:
    import win32print
    import win32api
    WIN32_AVAILABLE = True
except ImportError:
    WIN32_AVAILABLE = False


def generate_pdf(voucher_number, voucher_value, expiry_date):

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf")
    pdf_path = temp_file.name
    temp_file.close()

    width, height = landscape(A5)
    c = canvas.Canvas(pdf_path, pagesize=landscape(A5))

    main_color = colors.HexColor("#0F2C40")
    voucher_number_color = colors.HexColor("#A67737")

    c.setFillColor(voucher_number_color)
    c.setFont("Helvetica", 16)
    c.drawCentredString(width/2 - 20, height - 112, voucher_number)

    c.setFillColor(main_color)
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2 - 115, height - 175, "Pour une invitation bien-être")

    c.setFillColor(main_color)
    c.setFont("Helvetica-Bold", 18)
    c.drawCentredString(width/2 - 115, height - 205, f"d'une valeur de {voucher_value}€")

    c.setFillColor(main_color)
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2 - 80, height - 255, expiry_date)

    c.save()
    return pdf_path


def delete_temp_file_later(file_path):
    time.sleep(120)
    try:
        os.remove(file_path)
    except:
        pass


def print_pdf_direct(pdf_path):

    # Chemins possibles pour Adobe Acrobat / Reader
    acrobat_paths = [
        r"C:\Program Files\Adobe\Acrobat DC\Acrobat\Acrobat.exe",
        r"C:\Program Files (x86)\Adobe\Acrobat Reader DC\Reader\AcroRd32.exe",
        r"C:\Program Files\Adobe\Acrobat Reader DC\Reader\AcroRd32.exe",
    ]

    # Chemins possibles pour Microsoft Edge
    edge_paths = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]

    exe = next((p for p in acrobat_paths + edge_paths if os.path.exists(p)), None)

    if exe is None:
        messagebox.showerror("Erreur", "Aucun viewer PDF compatible trouvé (Edge, Acrobat).")
        os.startfile(pdf_path)
        return

    if "msedge" in exe:
        # Edge : ouvre le PDF, impression manuelle via Ctrl+P
        subprocess.Popen([exe, "--profile-directory=Default", f"--app=file:///{pdf_path}"])
    else:
        # Adobe : /p ouvre directement la boîte d'impression
        subprocess.Popen([exe, "/p", pdf_path])


def build_pdf():
    voucher_number = entry_voucher_number.get().upper()
    voucher_value = entry_value.get()
    expiry_date = entry_expiry_date.get()

    if not voucher_number or not voucher_value:
        messagebox.showerror("Erreur", "Veuillez remplir tous les champs obligatoires.")
        return None

    return generate_pdf(voucher_number, voucher_value, expiry_date)


def preview_only():
    pdf = build_pdf()
    if pdf:
        os.startfile(pdf)
        threading.Thread(target=delete_temp_file_later, args=(pdf,), daemon=True).start()


def print_now():
    pdf = build_pdf()
    if pdf:
        print_pdf_direct(pdf)
        threading.Thread(target=delete_temp_file_later, args=(pdf,), daemon=True).start()


# ---------------- GUI ----------------

root = tk.Tk()
root.title("Impression BC")

tk.Label(root, text="Numéro du bon cadeau").pack(pady=5)
entry_voucher_number = tk.Entry(root)
entry_voucher_number.pack()

tk.Label(root, text="Montant (€)").pack(pady=5)
entry_value = tk.Entry(root)
entry_value.pack()

tk.Label(root, text="Date d'expiration").pack(pady=5)
entry_expiry_date = tk.Entry(root)
entry_expiry_date.pack()

default_expiry = (datetime.today() + timedelta(days=730)).strftime("%d/%m/%Y")
entry_expiry_date.insert(0, default_expiry)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=15)

tk.Button(frame_buttons, text="👁 Prévisualiser", command=preview_only, width=15).grid(row=0, column=0, padx=5)
tk.Button(frame_buttons, text="🖨 Imprimer", command=print_now, width=15).grid(row=0, column=1, padx=5)

root.update_idletasks()
root.minsize(300, root.winfo_reqheight())
root.maxsize(300, root.winfo_reqheight())

x = (root.winfo_screenwidth() // 2) - (300 // 2)
y = (root.winfo_screenheight() // 2) - (root.winfo_reqheight() // 2)
root.geometry(f"+{x}+{y}")

root.mainloop()