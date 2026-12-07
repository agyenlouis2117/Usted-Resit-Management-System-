import tkinter as tk
from tkinter import messagebox, ttk
import re

# ---------- ADMIN LOGINS ----------
ADMIN_ACCOUNTS = {
    "9999999999": {"password": "Admin123", "name": "Usted Admin"},
    "8888888888": {"password": "Admin2026", "name": "Academic Admin"},
    "7777777777": {"password": "Resit123", "name": "Resit Admin"},
}

PROGRAMMES = {
    "BSc. Information Technology": [{"code":"ICT393","name":"Software Engineering","failed":True,"grade":"F"},{"code":"ICT372","name":"Computer Networks","failed":True,"grade":"E"},{"code":"ICT381","name":"Database Management Systems","failed":False,"grade":"B"},{"code":"ICT351","name":"Web Development","failed":False,"grade":"A"}],
    "BSc. Computer Science": [{"code":"CSC301","name":"Data Structures & Algorithms","failed":True,"grade":"F"},{"code":"CSC302","name":"Operating Systems","failed":False,"grade":"B"},{"code":"CSC303","name":"Artificial Intelligence","failed":True,"grade":"E"},{"code":"CSC304","name":"Discrete Mathematics","failed":False,"grade":"A"}],
    "BSc. Business Administration": [{"code":"BUS301","name":"Principles of Management","failed":True,"grade":"F"},{"code":"BUS302","name":"Business Law","failed":False,"grade":"C"},{"code":"BUS303","name":"Organizational Behaviour","failed":True,"grade":"E"},{"code":"BUS304","name":"Business Communication","failed":False,"grade":"B"}],
    "BSc. Accounting": [{"code":"ACC301","name":"Financial Accounting","failed":True,"grade":"F"},{"code":"ACC302","name":"Cost Accounting","failed":False,"grade":"B"},{"code":"ACC303","name":"Auditing","failed":True,"grade":"E"},{"code":"ACC304","name":"Taxation","failed":False,"grade":"A"}],
    "BSc. Marketing": [{"code":"MKT301","name":"Consumer Behaviour","failed":True,"grade":"F"},{"code":"MKT302","name":"Digital Marketing","failed":False,"grade":"B"},{"code":"MKT303","name":"Brand Management","failed":False,"grade":"A"},{"code":"MKT304","name":"Marketing Research","failed":True,"grade":"E"}],
    "BSc. Hospitality Management": [{"code":"HOS301","name":"Front Office Operations","failed":True,"grade":"F"},{"code":"HOS302","name":"Food & Beverage Service","failed":False,"grade":"B"},{"code":"HOS303","name":"Housekeeping Management","failed":False,"grade":"A"},{"code":"HOS304","name":"Tourism Management","failed":True,"grade":"E"}],
    "BSc. Nursing": [{"code":"NUR301","name":"Medical Surgical Nursing","failed":True,"grade":"F"},{"code":"NUR302","name":"Pharmacology","failed":False,"grade":"B"},{"code":"NUR303","name":"Anatomy & Physiology","failed":True,"grade":"E"},{"code":"NUR304","name":"Community Health Nursing","failed":False,"grade":"A"}],
    "BSc. Public Health": [{"code":"PUB301","name":"Epidemiology","failed":True,"grade":"F"},{"code":"PUB302","name":"Health Promotion","failed":False,"grade":"B"},{"code":"PUB303","name":"Biostatistics","failed":True,"grade":"E"},{"code":"PUB304","name":"Environmental Health","failed":False,"grade":"A"}],
    "BSc. Agriculture": [{"code":"AGR301","name":"Crop Production","failed":True,"grade":"F"},{"code":"AGR302","name":"Soil Science","failed":False,"grade":"B"},{"code":"AGR303","name":"Animal Husbandry","failed":True,"grade":"E"},{"code":"AGR304","name":"Agricultural Economics","failed":False,"grade":"A"}],
    "BSc. Civil Engineering": [{"code":"CIV301","name":"Structural Analysis","failed":True,"grade":"F"},{"code":"CIV302","name":"Fluid Mechanics","failed":False,"grade":"B"},{"code":"CIV303","name":"Surveying","failed":True,"grade":"E"},{"code":"CIV304","name":"Construction Technology","failed":False,"grade":"A"}],
    "BSc. Electrical Engineering": [{"code":"ELE301","name":"Circuit Theory","failed":True,"grade":"F"},{"code":"ELE302","name":"Power Systems","failed":False,"grade":"B"},{"code":"ELE303","name":"Control Systems","failed":True,"grade":"E"},{"code":"ELE304","name":"Digital Electronics","failed":False,"grade":"A"}],
    "BSc. Entrepreneurship": [{"code":"ENT301","name":"Entrepreneurship Development","failed":True,"grade":"F"},{"code":"ENT302","name":"Small Business Management","failed":False,"grade":"B"},{"code":"ENT303","name":"Innovation & Creativity","failed":True,"grade":"E"},{"code":"ENT304","name":"Business Planning","failed":False,"grade":"A"}],
}

TIMETABLE_ALL = {"ICT393":("15 Dec 2026","9:00 AM - 11:00 AM","Hall A"),"ICT372":("17 Dec 2026","1:00 PM - 3:00 PM","Hall B"),"CSC301":("15 Dec 2026","9:00 AM - 11:00 AM","Hall A"),"BUS301":("15 Dec 2026","1:00 PM - 3:00 PM","Hall B"),"ACC301":("15 Dec 2026","9:00 AM - 11:00 AM","Hall D")}
REGISTRATIONS = [{"name":"Louis Boakye Agyemang","id":"5240101010","programme":"BSc. Information Technology","level":"Level 300","course":"ICT393 Software Engineering","fee":"GHS 150","status":"Paid - Registered","method":"MTN MoMo"}]
PAYMENTS = [{"course":"ICT393 Software Engineering","method":"MTN MoMo","account":"5240101010","amount":"GHS 150","status":"Paid Offline","ref":"SAMPLE"}]
PENDING_COURSE = None

NAVY="#0F2A4D"; NAVY2="#1A3A5E"; TEAL="#0EA5A0"; LIGHT_BG="#F3F5F9"; CARD="white"; GREY="#6B7280"; DARK_TEXT="#111827"; BLUE="#2563EB"; GREEN="#16A34A"; RED="#DC2626"; ORANGE="#F59E0B"
CURRENT_STUDENT={"name":"","id":"","programme":"BSc. Information Technology","level":"Level 300"}
MY_RESITS=[]; MY_COURSES=[]
PAYMENT_METHODS = ["GCB Bank Account", "Telecel Account", "MTN MoMo Account"]

root=tk.Tk(); root.title("USTED - Resit Management System"); root.geometry("1080x680"); root.configure(bg=LIGHT_BG)
sidebar=None; content_frame=None; canvas=None; current_page="Dashboard"
canvas_win_id=None

def clear_content():
    global content_frame, canvas_win_id
    try: content_frame.destroy()
    except: pass
    content_frame = tk.Frame(canvas, bg=LIGHT_BG)
    canvas_win_id = canvas.create_window((0, 0), window=content_frame, anchor="nw")
    canvas.itemconfig(canvas_win_id, width=canvas.winfo_width())
    canvas.yview_moveto(0)
    try: canvas.configure(scrollregion=canvas.bbox("all"))
    except: pass

def pill(parent,text,bg,fg="white"):
    tk.Label(parent,text=text,bg=bg,fg=fg,font=("Segoe UI",8,"bold"),padx=10,pady=3).pack(side="left",padx=5)

def modern_card(parent,title,body,accent=TEAL):
    outer=tk.Frame(parent,bg=LIGHT_BG); outer.pack(fill="x",padx=22,pady=8)
    tk.Frame(outer,bg=accent,height=3).pack(fill="x")
    f=tk.Frame(outer,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); f.pack(fill="x")
    tk.Label(f,text=title,font=("Segoe UI",12,"bold"),bg=CARD,fg=DARK_TEXT,anchor="w").pack(fill="x",padx=16,pady=(12,2))
    tk.Label(f,text=body,font=("Segoe UI",10),fg=GREY,bg=CARD,anchor="w",wraplength=680,justify="left").pack(fill="x",padx=16,pady=(0,12))
    return f

def header_block(title,subtitle):
    tk.Label(content_frame,text=title,font=("Segoe UI",22,"bold"),bg=LIGHT_BG,fg=DARK_TEXT,anchor="w").pack(fill="x",padx=22,pady=(18,0))
    tk.Label(content_frame,text=subtitle,font=("Segoe UI",10),fg=GREY,bg=LIGHT_BG,anchor="w").pack(fill="x",padx=22,pady=(2,12))

# ---------- STUDENT ----------
def build_student_sidebar():
    tk.Label(sidebar,text="  USTED",font=("Segoe UI",18,"bold"),bg=NAVY,fg="white",anchor="w").pack(fill="x",padx=10,pady=(18,0))
    tk.Label(sidebar,text="  Student Portal",font=("Segoe UI",10),bg=NAVY,fg="#9FB3C8",anchor="w").pack(fill="x",padx=10,pady=(0,15))
    for label,page in [("  ⌂   Student Portal","Dashboard"),("  ▦   My Resits","My Resits"),("  +   Register Resit","Register"),("  ₵   Payment","Payment"),("  ◷   Timetable","Timetable"),("  ≡   Results","Results"),("  ↗   My Progress","Progress"),("  ○   Profile","Profile")]:
        bg=NAVY2 if current_page==page else NAVY
        tk.Button(sidebar,text=label,bg=bg,fg="white",font=("Segoe UI",11),anchor="w",bd=0,padx=12,pady=11,command=lambda p=page: show_student_page(p)).pack(fill="x",padx=8,pady=1)
    tk.Button(sidebar,text="  ←   Sign out",bg=NAVY,fg="#FCA5A5",font=("Segoe UI",11),anchor="w",bd=0,padx=12,pady=10,command=logout).pack(fill="x",side="bottom",padx=8,pady=10)
    tk.Label(sidebar,text=f"  {CURRENT_STUDENT['name']}",font=("Segoe UI",11,"bold"),bg=NAVY,fg="white",anchor="w").pack(fill="x",side="bottom",padx=10)
    tk.Label(sidebar,text=f"  {CURRENT_STUDENT['id']}  •  Student",font=("Segoe UI",9),bg=NAVY,fg="#9FB3C8",anchor="w").pack(fill="x",side="bottom",padx=10,pady=(0,4))

def show_student_page(page):
    global current_page
    current_page=page
    for w in sidebar.winfo_children(): w.destroy()
    build_student_sidebar()
    clear_content()
    {"Dashboard":student_dashboard,"My Resits":student_my_resits,"Register":student_register,"Payment":student_payment,"Timetable":student_timetable,"Results":student_results,"Progress":student_progress,"Profile":student_profile}[page]()
    canvas.yview_moveto(0)

def student_dashboard():
    first=CURRENT_STUDENT['name'].split()[0] if CURRENT_STUDENT['name'] else "Student"
    header_block(f"Welcome, {first}",f"{CURRENT_STUDENT['programme']}  •  {CURRENT_STUDENT['level']}  •  {CURRENT_STUDENT['id']}  •  Offline Payment - No Cash")
    stats=tk.Frame(content_frame,bg=LIGHT_BG); stats.pack(fill="x",padx=22,pady=5)
    failed=len([c for c in MY_COURSES if c['failed']])
    for title,val,col in [("My Resits (Paid)",str(len(MY_RESITS)),TEAL),("Failed Courses",str(failed),RED),("Payments Made",str(len(PAYMENTS)),GREEN)]:
        f=tk.Frame(stats,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); f.pack(side="left",padx=(0,12),fill="x",expand=True)
        tk.Label(f,text=val,font=("Segoe UI",20,"bold"),bg=CARD,fg=col).pack(padx=15,pady=(10,0),anchor="w")
        tk.Label(f,text=title,font=("Segoe UI",10),bg=CARD,fg=GREY).pack(padx=15,pady=(0,10),anchor="w")
    modern_card(content_frame,"Resits now and upcoming","Register for a failed course, then pay offline via GCB / Telecel / MTN MoMo to confirm. No cash payment is accepted.",accent=TEAL)
    tk.Label(content_frame,text=f"My courses  •  {CURRENT_STUDENT['programme']}",font=("Segoe UI",13,"bold"),bg=LIGHT_BG,fg=DARK_TEXT,anchor="w").pack(fill="x",padx=22,pady=(8,0))
    for c in MY_COURSES:
        f=tk.Frame(content_frame,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); f.pack(fill="x",padx=22,pady=6)
        tk.Label(f,text=f"{c['code']}  {c['name']}",font=("Segoe UI",11,"bold"),bg=CARD,anchor="w").pack(fill="x",padx=16,pady=(10,0))
        row=tk.Frame(f,bg=CARD); row.pack(fill="x",padx=16,pady=(2,10))
        tk.Label(row,text=f"Grade: {c['grade']}",font=("Segoe UI",10),fg=GREY,bg=CARD).pack(side="left")
        if c['failed']:
            pill(row,"FAILED",RED); tk.Label(row,text="Fee: GHS 150",font=("Segoe UI",10,"bold"),bg=CARD).pack(side="left",padx=8)
        else: pill(row,"PASSED",GREEN)

def student_my_resits():
    header_block("My Resits","Only PAID registrations appear here")
    if not MY_RESITS:
        modern_card(content_frame,"No paid resits yet","You have not completed payment for any resit. Go to Register Resit → Pay Offline to confirm.",accent=ORANGE); return
    for r in MY_RESITS: modern_card(content_frame,r,"Status: Paid - Registered  •  Fee: GHS 150  •  Payment confirmed offline.",accent=GREEN)

# Added by Frank-Owusu-Student Registration Feature
def student_register():
    header_block("Register for Resit","Step 1: Choose course  •  Step 2: Pay Offline  •  Step 3: Registered")
    for c in MY_COURSES:
        f=tk.Frame(content_frame,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); f.pack(fill="x",padx=22,pady=6)
        tk.Label(f,text=f"{c['code']}  {c['name']}",font=("Segoe UI",11,"bold"),bg=CARD,anchor="w").pack(side="left",padx=16,pady=12)
        if c['failed']:
            tk.Label(f,text="Fee: GHS 150",font=("Segoe UI",10,"bold"),bg=CARD).pack(side="left",padx=8)
            label=f"{c['code']} {c['name']}"
            if label in MY_RESITS: tk.Label(f,text="✓ Paid & Registered",fg=GREEN,bg=CARD,font=("Segoe UI",10,"bold")).pack(side="right",padx=16)
            else: tk.Button(f,text="Register & Pay →",bg=TEAL,fg="white",font=("Segoe UI",10,"bold"),bd=0,padx=14,pady=6,command=lambda cc=c: go_to_payment(cc)).pack(side="right",padx=16,pady=8)
        else: tk.Label(f,text="Passed — No Resit Needed",fg=GREY,bg=CARD).pack(side="right",padx=16)

def go_to_payment(course):
    global PENDING_COURSE; PENDING_COURSE=course; show_student_page("Payment")

def student_payment():
    global PENDING_COURSE
    header_block("Payment Profile", "Offline Payment  •  No Cash Required")
    modern_card(content_frame, "Payment Information", f"Student: {CURRENT_STUDENT['name']} ({CURRENT_STUDENT['id']})\nProgramme: {CURRENT_STUDENT['programme']}  •  {CURRENT_STUDENT['level']}\nPayment Mode: OFFLINE - No Internet Needed, No Cash\nHow to Pay Offline:\n1. GCB Bank - Go to any GCB branch / ATM transfer\n2. Telecel - Dial Telecel USSD *505# offline\n3. MTN MoMo - Dial *170# offline\nAccepted Methods ONLY: GCB Bank Account, Telecel Account, MTN MoMo Account", accent=NAVY)
    course_var = tk.StringVar()
    if not PENDING_COURSE:
        modern_card(content_frame, "Select Course To Pay For", "You came directly to Payment. Choose your failed course below, then pay.", accent=ORANGE)
        failed_courses = [f"{c['code']} {c['name']}" for c in MY_COURSES if c['failed']]
        if failed_courses:
            course_var.set(failed_courses[0])
            ttk.Combobox(content_frame, textvariable=course_var, values=failed_courses, font=("Segoe UI", 11), width=40, state="readonly").pack(padx=22, pady=5, anchor="w")
        else:
            modern_card(content_frame, "No Failed Courses", "You have no failed courses to pay for.", accent=GREEN)
    else:
        modern_card(content_frame, f"Pay For: {PENDING_COURSE['code']} {PENDING_COURSE['name']}", "Amount: GHS 150  •  Pay offline first, then enter your Transaction Reference below to confirm.", accent=ORANGE)
    form = tk.Frame(content_frame, bg=CARD, highlightbackground="#E5E7EB", highlightthickness=1); form.pack(fill="x", padx=22, pady=8)
    tk.Label(form, text="CONFIRM OFFLINE PAYMENT", font=("Segoe UI", 11, "bold"), bg=CARD, fg=NAVY, anchor="w").pack(fill="x", padx=16, pady=(12,6))
    tk.Label(form, text="Payment Method (Only 3 Allowed):", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x", padx=16)
    e_method = ttk.Combobox(form, values=PAYMENT_METHODS, font=("Segoe UI", 11), width=35, state="readonly"); e_method.set(PAYMENT_METHODS[2]); e_method.pack(padx=16, pady=5, anchor="w")
    tk.Label(form, text="Account / MoMo Number (Numbers Only, 10 digits):", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x", padx=16)
    e_acc = tk.Entry(form, font=("Segoe UI", 12), width=35, relief="solid", bd=1); e_acc.pack(padx=16, pady=5, anchor="w")
    def on_acc_key(e=None):
        txt = e_acc.get(); cleaned = "".join(ch for ch in txt if ch.isdigit())[:10]
        if txt != cleaned: e_acc.delete(0, tk.END); e_acc.insert(0, cleaned)
    e_acc.bind("<KeyRelease>", on_acc_key)
    tk.Label(form, text="Transaction / Reference ID (From Bank Slip / MoMo SMS):", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x", padx=16)
    e_ref = tk.Entry(form, font=("Segoe UI", 12), width=35, relief="solid", bd=1); e_ref.pack(padx=16, pady=5, anchor="w")
    tk.Label(form, text="Amount: GHS 150 (Fixed)", font=("Segoe UI", 10, "bold"), bg=CARD, anchor="w").pack(fill="x", padx=16, pady=4)
    tk.Label(form, text="No Cash Payment Allowed. Pay offline via Bank / USSD, then confirm here.", font=("Segoe UI", 9), bg=CARD, fg=RED, anchor="w").pack(fill="x", padx=16, pady=(0,6))
    def do_pay():
        global PENDING_COURSE
        method = e_method.get(); acc = e_acc.get().strip(); ref = e_ref.get().strip()
        if method not in PAYMENT_METHODS:
            messagebox.showerror("Blocked", "Use ONLY: GCB Bank, Telecel, or MTN MoMo."); return
        if len(acc) != 10 or not acc.isdigit():
            messagebox.showerror("Error", "Account / MoMo number must be exactly 10 digits"); return
        if not ref:
            messagebox.showerror("Error", "Please enter Transaction / Reference ID"); return
        course_to_pay = PENDING_COURSE
        if course_to_pay is None:
            selected = course_var.get()
            for c in MY_COURSES:
                if f"{c['code']} {c['name']}" == selected: course_to_pay = c; break
        if course_to_pay is None:
            messagebox.showerror("Error", "No course selected. Go to Register Resit first and click Register & Pay."); return
        label = f"{course_to_pay['code']} {course_to_pay['name']}"
        if label in MY_RESITS:
            messagebox.showinfo("Already Paid", f"{label} is already Paid & Registered."); show_student_page("My Resits"); return
        PAYMENTS.append({"course": label, "method": method, "account": acc, "amount": "GHS 150", "status": "Paid Offline", "ref": ref})
        REGISTRATIONS.append({"name": CURRENT_STUDENT['name'], "id": CURRENT_STUDENT['id'], "programme": CURRENT_STUDENT['programme'], "level": CURRENT_STUDENT['level'], "course": label, "fee": "GHS 150", "status": "Paid - Registered", "method": method})
        MY_RESITS.append(label)
        messagebox.showinfo("Payment Confirmed", f"Paid GHS 150 for {label}\nMethod: {method}\nAccount: {acc}\nReference: {ref}\nMode: Offline - No Cash\nYou are now REGISTERED.")
        PENDING_COURSE = None
        show_student_page("My Resits")
    tk.Button(form, text="Confirm Offline Payment →", command=do_pay, bg=GREEN, fg="white", font=("Segoe UI", 12, "bold"), bd=0, padx=20, pady=8).pack(padx=16, pady=(6,14), anchor="w")
    tk.Label(content_frame, text="Payment History", font=("Segoe UI", 13, "bold"), bg=LIGHT_BG, anchor="w").pack(fill="x", padx=22, pady=(10,0))
    if not PAYMENTS: modern_card(content_frame, "No payments yet", "Your offline payments will appear here.", accent=GREY)
    for p in PAYMENTS:
        modern_card(content_frame, p['course'], f"Method: {p['method']}  •  Account: {p['account']}  •  Ref: {p.get('ref','')}  •  Amount: {p['amount']}  •  Status: {p['status']}", accent=GREEN)

def student_timetable():
    header_block("Resit Timetable", "Date, time and venue for your resits")
    failed = [c for c in MY_COURSES if c['failed']]
    if not failed:
        modern_card(content_frame, "No Resits Scheduled", "You have no failed courses, so no resit timetable.", accent=GREEN); return
    dates = [("15 Dec 2026", "9:00 AM - 11:00 AM", "Hall A"),("16 Dec 2026", "9:00 AM - 11:00 AM", "Hall B"),("17 Dec 2026", "1:00 PM - 3:00 PM", "Hall C"),("18 Dec 2026", "9:00 AM - 11:00 AM", "Hall D")]
    for i, c in enumerate(failed):
        if c['code'] in TIMETABLE_ALL: d, t, v = TIMETABLE_ALL[c['code']]
        else: d, t, v = dates[i % len(dates)]
        status = "Paid - Registered" if f"{c['code']} {c['name']}" in MY_RESITS else "Not Yet Paid - Pay to Confirm"
        col = GREEN if f"{c['code']} {c['name']}" in MY_RESITS else ORANGE
        f = tk.Frame(content_frame, bg=CARD, highlightbackground="#E5E7EB", highlightthickness=1); f.pack(fill="x", padx=22, pady=6)
        tk.Frame(f, bg=BLUE, height=3).pack(fill="x")
        tk.Label(f, text=f"{c['code']}  {c['name']}", font=("Segoe UI", 12, "bold"), bg=CARD, fg=DARK_TEXT, anchor="w").pack(fill="x", padx=16, pady=(10, 2))
        tk.Label(f, text=f"Date: {d}  •  Time: {t}  •  Venue: {v}", font=("Segoe UI", 10), bg=CARD, fg=GREY, anchor="w").pack(fill="x", padx=16)
        tk.Label(f, text=status, font=("Segoe UI", 10, "bold"), bg=CARD, fg=col, anchor="w").pack(fill="x", padx=16, pady=(2, 10))
    modern_card(content_frame, "Important Notice", "Arrive 30 minutes before your exam. Bring your Student ID card and Payment Receipt / Reference ID. No ID = No Entry.", accent=NAVY)

def student_results():
    header_block("Results","Results appear after marking")
    if not MY_RESITS: modern_card(content_frame,"No results yet","Pay and register first.",accent=GREY)
    for r in MY_RESITS: modern_card(content_frame,r,"Resit Result: Pending  •  Original Grade: F",accent=ORANGE)

def student_progress():
    header_block("My Progress","Your overall progress")
    passed=len([c for c in MY_COURSES if not c['failed']]); modern_card(content_frame,"Progress Summary",f"Courses: {len(MY_COURSES)}  •  Passed: {passed}  •  To Resit: {len(MY_COURSES)-passed}  •  Paid & Registered: {len(MY_RESITS)}",accent=TEAL)

def student_profile():
    name=CURRENT_STUDENT['name']; initials="".join([w[0] for w in name.split()][:2]).upper() if name else "ST"
    passed=len([c for c in MY_COURSES if not c['failed']]); failed=len([c for c in MY_COURSES if c['failed']])
    header_block("Profile","Official student record  •  USTED Resit Management System")
    outer=tk.Frame(content_frame,bg=LIGHT_BG); outer.pack(fill="x",padx=22,pady=5)
    tk.Frame(outer,bg=NAVY,height=4).pack(fill="x")
    f=tk.Frame(outer,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); f.pack(fill="x")
    left=tk.Frame(f,bg=CARD); left.pack(side="left",padx=22,pady=20)
    tk.Label(left,text=initials,font=("Segoe UI",24,"bold"),bg=NAVY,fg="white",width=4,height=2).pack()
    tk.Label(left,text="VERIFIED STUDENT",font=("Segoe UI",7,"bold"),bg=CARD,fg=GREEN).pack(pady=(8,0))
    right=tk.Frame(f,bg=CARD); right.pack(side="left",padx=10,pady=16,fill="x",expand=True)
    tk.Label(right,text=name,font=("Segoe UI",18,"bold"),bg=CARD,fg=DARK_TEXT,anchor="w").pack(fill="x")
    tk.Label(right,text=CURRENT_STUDENT['programme'],font=("Segoe UI",11),bg=CARD,fg=NAVY,anchor="w").pack(fill="x",pady=(2,0))
    tk.Label(right,text=f"{CURRENT_STUDENT['level']}  •  University of Skills Training and Entrepreneurial Development",font=("Segoe UI",10),bg=CARD,fg=GREY,anchor="w").pack(fill="x")
    cols=tk.Frame(content_frame,bg=LIGHT_BG); cols.pack(fill="x",padx=22,pady=8)
    ac=tk.Frame(cols,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); ac.pack(side="left",fill="both",expand=True,padx=(0,8))
    tk.Label(ac,text="ACADEMIC RECORD",font=("Segoe UI",9,"bold"),bg=CARD,fg=NAVY,anchor="w").pack(fill="x",padx=16,pady=(14,8))
    for lab,val in [("Student ID",CURRENT_STUDENT['id']),("Programme",CURRENT_STUDENT['programme']),("Level",CURRENT_STUDENT['level']),("Total Courses",str(len(MY_COURSES))),("Courses Passed",str(passed)),("Courses for Resit",str(failed)),("Paid & Registered",str(len(MY_RESITS)))]:
        row=tk.Frame(ac,bg=CARD); row.pack(fill="x",padx=16,pady=3); tk.Label(row,text=lab,font=("Segoe UI",10),bg=CARD,fg=GREY,width=18,anchor="w").pack(side="left"); tk.Label(row,text=val,font=("Segoe UI",10,"bold"),bg=CARD,fg=DARK_TEXT,anchor="w").pack(side="left")
    ct=tk.Frame(cols,bg=CARD,highlightbackground="#E5E7EB",highlightthickness=1); ct.pack(side="left",fill="both",expand=True,padx=(8,0))
    tk.Label(ct,text="CONTACT & PAYMENT PROFILE",font=("Segoe UI",9,"bold"),bg=CARD,fg=NAVY,anchor="w").pack(fill="x",padx=16,pady=(14,8))
    for lab,val in [("Full Name",name),("Institutional Email",f"{CURRENT_STUDENT['id']}@usted.edu.gh"),("Payment Mode"," Offline - No Cash"),("Accepted Methods","GCB Bank, Telecel, MTN MoMo"),("Payments Made",str(len(PAYMENTS))),("Account Status","Active")]:
        row=tk.Frame(ct,bg=CARD); row.pack(fill="x",padx=16,pady=3); tk.Label(row,text=lab,font=("Segoe UI",10),bg=CARD,fg=GREY,width=18,anchor="w").pack(side="left"); tk.Label(row,text=val,font=("Segoe UI",10,"bold"),bg=CARD,fg=DARK_TEXT,anchor="w",wraplength=200,justify="left").pack(side="left")
    modern_card(content_frame,"Resit Summary",f"Student {name} ({CURRENT_STUDENT['id']}) is enrolled in {CURRENT_STUDENT['programme']} at {CURRENT_STUDENT['level']}. Out of {len(MY_COURSES)} courses, {passed} passed and {failed} require resit. {len(MY_RESITS)} resit(s) paid and registered.",accent=NAVY)

# ---------- ADMIN ----------
def show_admin_dashboard():
    global content_frame, canvas, canvas_win_id, current_page
    current_page="Admin Overview"
    main = tk.Frame(root, bg=LIGHT_BG); main.pack(fill="both", expand=True)
    side = tk.Frame(main, bg=DARK_TEXT, width=240); side.pack(side="left", fill="y"); side.pack_propagate(False)
    tk.Label(side, text="USTED", font=("Segoe UI", 22, "bold"), bg=DARK_TEXT, fg="white").pack(pady=(24,0))
    tk.Label(side, text="ADMIN CONTROL", font=("Segoe UI", 9), bg=DARK_TEXT, fg="#FBBF24").pack(pady=(0,6))
    tk.Label(side, text=f"{CURRENT_STUDENT['name']}\nID: {CURRENT_STUDENT['id']}", font=("Segoe UI", 10), bg=DARK_TEXT, fg="white").pack(pady=8)
    tk.Frame(side, bg="#374151", height=1).pack(fill="x", padx=16, pady=8)
    for label in ["Admin Overview", "All Registrations", "All Payments", "All Students", "All Resits Report", "Timetable Report"]:
        tk.Button(side, text=label, command=lambda l=label: show_admin_page(l), bg=DARK_TEXT, fg="white", font=("Segoe UI", 11), bd=0, pady=9, anchor="w", activebackground=ORANGE).pack(fill="x", padx=12, pady=2)
    tk.Button(side, text="Logout  →", command=show_login, bg=RED, fg="white", font=("Segoe UI", 11, "bold"), bd=0, pady=9, anchor="w").pack(fill="x", padx=12, pady=6)
    right_area = tk.Frame(main, bg=LIGHT_BG); right_area.pack(side="left", fill="both", expand=True)
    canvas = tk.Canvas(right_area, bg=LIGHT_BG, highlightthickness=0)
    scrollbar = ttk.Scrollbar(right_area, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    canvas.configure(yscrollcommand=scrollbar.set)
    content_frame = tk.Frame(canvas, bg=LIGHT_BG)
    canvas_win_id = canvas.create_window((0, 0), window=content_frame, anchor="nw")
    def on_frame_configure(event): canvas.configure(scrollregion=canvas.bbox("all"))
    content_frame.bind("<Configure>", on_frame_configure)
    def on_canvas_configure(event): canvas.itemconfig(canvas_win_id, width=event.width)
    canvas.bind("<Configure>", on_canvas_configure)
    def _on_mousewheel(event): canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    show_admin_page("Admin Overview")

def show_admin_page(page):
    global current_page; current_page=page
    clear_content()
    total_reg = len(REGISTRATIONS)
    total_pay = len(PAYMENTS) if len(PAYMENTS) >= len(REGISTRATIONS) else len(REGISTRATIONS)
    total_amount = total_pay * 150
    total_students = len(set(r['id'] for r in REGISTRATIONS)) if REGISTRATIONS else 0
    if page == "Admin Overview":
        header_block("Admin Overview", f"Welcome {CURRENT_STUDENT['name']}  •  All Reports - Offline Payment, No Cash")
        stats = tk.Frame(content_frame, bg=LIGHT_BG); stats.pack(fill="x", padx=22, pady=10)
        for title, val, col in [("Total Registrations", str(total_reg), BLUE), ("Total Payments", str(total_pay), GREEN), ("Total Amount Collected", f"GHS {total_amount}", TEAL), ("Unique Students", str(total_students), ORANGE)]:
            f = tk.Frame(stats, bg=CARD, highlightbackground="#E5E7EB", highlightthickness=1); f.pack(side="left", fill="x", expand=True, padx=5)
            tk.Label(f, text=title, font=("Segoe UI", 9), bg=CARD, fg=GREY).pack(pady=(10,0))
            tk.Label(f, text=val, font=("Segoe UI", 20, "bold"), bg=CARD, fg=col).pack(pady=(0,10))
        modern_card(content_frame, "Quick Reports", "Use the left menu to view:\n• All Registrations - who registered for what\n• All Payments - GCB / Telecel / MTN MoMo offline payments + Ref IDs\n• All Students - every student who registered\n• All Resits Report - full list by programme", accent=NAVY)
        if not REGISTRATIONS: modern_card(content_frame, "No Data Yet", "No student has registered yet.", accent=GREY)
        else:
            for r in REGISTRATIONS[-3:]: modern_card(content_frame, f"{r['course']}", f"Student: {r['name']} ({r['id']})  •  {r['programme']} {r['level']}  •  {r['status']}  •  {r['method']}", accent=GREEN)
    elif page == "All Registrations":
        header_block("All Registrations", f"Total: {total_reg} registrations")
        if not REGISTRATIONS: modern_card(content_frame, "No Registrations", "No registrations yet.", accent=GREY)
        for r in REGISTRATIONS: modern_card(content_frame, r['course'], f"Name: {r['name']}  •  ID: {r['id']}\nProgramme: {r['programme']}  •  Level: {r['level']}\nFee: {r['fee']}  •  Status: {r['status']}  •  Method: {r['method']}", accent=BLUE)
    elif page == "All Payments":
        header_block("All Payments - Offline, No Cash", f"Total: {total_pay} payments  •  Total Collected: GHS {total_amount}")
        if not PAYMENTS and not REGISTRATIONS: modern_card(content_frame, "No Payments", "No offline payments yet.", accent=GREY)
        if PAYMENTS:
            for p in PAYMENTS: modern_card(content_frame, p['course'], f"Method: {p['method']}  •  Account: {p['account']}  •  Ref: {p.get('ref','-')}  •  Amount: {p['amount']}  •  Status: {p['status']}", accent=GREEN)
        else:
            for r in REGISTRATIONS: modern_card(content_frame, r['course'], f"Method: {r['method']}  •  Account: {r['id']}  •  Amount: {r['fee']}  •  Status: {r['status']}", accent=GREEN)
    elif page == "All Students":
        header_block("All Students", f"Total Unique Students: {total_students}")
        seen = {}
        for r in REGISTRATIONS: seen[r['id']] = r
        if not seen: modern_card(content_frame, "No Students", "No students registered yet.", accent=GREY)
        for sid, r in seen.items(): modern_card(content_frame, f"{r['name']} ({sid})", f"Programme: {r['programme']}  •  Level: {r['level']}  •  Registrations: {sum(1 for x in REGISTRATIONS if x['id']==sid)}", accent=TEAL)
    elif page == "All Resits Report":
        header_block("All Resits Report", "Every resit registered, grouped by programme")
        if not REGISTRATIONS: modern_card(content_frame, "No Resits", "No resits yet.", accent=GREY)
        from collections import Counter
        counts = Counter(r['programme'] for r in REGISTRATIONS)
        for prog, cnt in counts.items(): modern_card(content_frame, f"{prog} - {cnt} Resits", "\n".join([f"• {r['course']} - {r['name']} ({r['id']})" for r in REGISTRATIONS if r['programme']==prog]), accent=NAVY)
    elif page == "Timetable Report":
        header_block("Timetable Report", "All resit exams - Admin View")
        for code, (d, t, v) in TIMETABLE_ALL.items(): modern_card(content_frame, code, f"Date: {d}  •  Time: {t}  •  Venue: {v}", accent=ORANGE)
        modern_card(content_frame, "Note", "Timetable is auto-generated for programmes not in the list. Students see only their own failed courses.", accent=GREY)

def show_main_app(is_admin=False):
    for w in root.winfo_children(): w.destroy()
    global content_frame, sidebar, canvas, canvas_win_id
    if is_admin: show_admin_dashboard(); return
    main = tk.Frame(root, bg=LIGHT_BG); main.pack(fill="both", expand=True)
    sidebar = tk.Frame(main, bg=NAVY, width=230); sidebar.pack(side="left", fill="y"); sidebar.pack_propagate(False)
    right_area = tk.Frame(main, bg=LIGHT_BG); right_area.pack(side="left", fill="both", expand=True)
    canvas = tk.Canvas(right_area, bg=LIGHT_BG, highlightthickness=0)
    scrollbar = ttk.Scrollbar(right_area, orient="vertical", command=canvas.yview)
    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)
    canvas.configure(yscrollcommand=scrollbar.set)
    content_frame = tk.Frame(canvas, bg=LIGHT_BG)
    canvas_win_id = canvas.create_window((0, 0), window=content_frame, anchor="nw")
    def on_frame_configure(event): canvas.configure(scrollregion=canvas.bbox("all"))
    content_frame.bind("<Configure>", on_frame_configure)
    def on_canvas_configure(event): canvas.itemconfig(canvas_win_id, width=event.width)
    canvas.bind("<Configure>", on_canvas_configure)
    def _on_mousewheel(event): canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    canvas.bind_all("<MouseWheel>", _on_mousewheel)
    show_student_page("Dashboard")

def logout():
    global MY_RESITS, PENDING_COURSE
    MY_RESITS=[]; PENDING_COURSE=None; show_login()

# ---------- LOGIN ----------
# Created by: Chicago-cmd-Login Feature
def show_login():
    for w in root.winfo_children(): w.destroy()
    outer = tk.Frame(root, bg=NAVY); outer.pack(fill="both", expand=True)
    card_f = tk.Frame(outer, bg=CARD, padx=30, pady=28); card_f.place(relx=0.5, rely=0.5, anchor="center")
    tk.Label(card_f, text="USTED", font=("Segoe UI", 26, "bold"), fg=NAVY, bg=CARD).pack()
    tk.Label(card_f, text="RESIT MANAGEMENT SYSTEM", font=("Segoe UI", 12, "bold"), bg=CARD).pack()
    tk.Label(card_f, text="Student / Admin Portal  •  Offline - No Cash", font=("Segoe UI", 10), bg=CARD, fg=GREY).pack(pady=(2,12))
    tk.Label(card_f, text="Full Name (Letters only, Max 4 names)", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x")
    e_name = tk.Entry(card_f, font=("Segoe UI", 12), width=34, relief="solid", bd=1); e_name.pack(pady=4)
    lbl_name = tk.Label(card_f, text="0/4 names", font=("Segoe UI", 8), fg=GREY, bg=CARD); lbl_name.pack(anchor="w")
    def on_name_key(event=None):
        txt = e_name.get()
        cleaned = "".join(ch for ch in txt if ch.isalpha() or ch.isspace())
        words = cleaned.split()
        if len(words) > 4: words = words[:4]; cleaned = " ".join(words)
        titled = " ".join(w[:1].upper() + w[1:].lower() for w in words)
        if txt.endswith(" ") and len(words) < 4: titled += " "
        if titled != txt: e_name.delete(0, tk.END); e_name.insert(0, titled)
        count = len([w for w in titled.split() if w])
        lbl_name.config(text=f"{count}/4 names", fg=GREEN if count <= 4 else RED)
    e_name.bind("<KeyRelease>", on_name_key)
    tk.Label(card_f, text="Student ID (Exactly 10 digits) / Admin ID", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x")
    e_id = tk.Entry(card_f, font=("Segoe UI", 12), width=34, relief="solid", bd=1); e_id.pack(pady=4)
    lbl_id = tk.Label(card_f, text="Example: 5240101010 (10 digits)", font=("Segoe UI", 8), fg=GREY, bg=CARD); lbl_id.pack(anchor="w")
    def on_id_key(event=None):
        txt = e_id.get()
        if txt.lower().startswith("admin"): return
        cleaned = "".join(ch for ch in txt if ch.isdigit())[:10]
        if txt != cleaned: e_id.delete(0, tk.END); e_id.insert(0, cleaned)
        lbl_id.config(text=f"{len(cleaned)}/10 digits", fg=GREEN if len(cleaned)==10 else RED)
    e_id.bind("<KeyRelease>", on_id_key)
    tk.Label(card_f, text="Programme (12+ programmes)", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x")
    e_prog = ttk.Combobox(card_f, values=list(PROGRAMMES.keys()), font=("Segoe UI", 11), width=32, state="readonly"); e_prog.set("BSc. Information Technology"); e_prog.pack(pady=4)
    tk.Label(card_f, text="Level", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x")
    e_level = ttk.Combobox(card_f, values=["Level 100","Level 200","Level 300","Level 400"], font=("Segoe UI", 11), width=32, state="readonly"); e_level.set("Level 300"); e_level.pack(pady=4)
    # --- PASSWORD WITH VIEW EYE ---
    tk.Label(card_f, text="Password (Maximum 10 characters)", font=("Segoe UI", 10), bg=CARD, anchor="w").pack(fill="x")
    pw_frame = tk.Frame(card_f, bg=CARD); pw_frame.pack(pady=4, fill="x")
    e_pw = tk.Entry(pw_frame, show="*", font=("Segoe UI", 12), width=30, relief="solid", bd=1); e_pw.pack(side="left")
    def toggle_pw():
        if e_pw.cget("show") == "*":
            e_pw.config(show="")
            eye_btn.config(text="🙈")
        else:
            e_pw.config(show="*")
            eye_btn.config(text="👁")
    eye_btn = tk.Button(pw_frame, text="👁", command=toggle_pw, font=("Segoe UI", 12), bg=CARD, bd=0, cursor="hand2", width=3)
    eye_btn.pack(side="left", padx=(4,0))
    lbl_pw = tk.Label(card_f, text="0/10 characters", font=("Segoe UI", 8), fg=GREY, bg=CARD); lbl_pw.pack(anchor="w")
    def on_pw_key(event=None):
        txt = e_pw.get()
        if len(txt) > 10: e_pw.delete(10, tk.END)
        lbl_pw.config(text=f"{len(e_pw.get())}/10 characters", fg=RED if len(e_pw.get())==10 else GREY)
    e_pw.bind("<KeyRelease>", on_pw_key)
    def do_login():
        global MY_COURSES
        sid = e_id.get().strip(); pw = e_pw.get().strip(); raw_name = e_name.get().strip()
        name = " ".join(w[:1].upper() + w[1:].lower() for w in raw_name.split())
        if sid in ADMIN_ACCOUNTS:
            expected = ADMIN_ACCOUNTS[sid]
            if pw == expected["password"]:
                if not name: name = expected["name"]
                if not re.fullmatch(r"[A-Za-z ]+", name) or len(name.split()) > 4:
                    messagebox.showerror("Error", "Admin name must be letters only, max 4 names"); return
                CURRENT_STUDENT.update({"name": expected["name"], "id": sid, "programme": "Administration", "level": "Admin"})
                show_main_app(is_admin=True); return
            else:
                messagebox.showerror("Error", "Wrong Admin Password for this Admin ID"); return
        if not sid or not pw: messagebox.showerror("Error", "Please enter Student ID and Password"); return
        if not sid.isdigit() or len(sid) != 10: messagebox.showerror("Error", "Student ID must be EXACTLY 10 digits. Example: 5240101010"); return
        if len(pw) > 10: messagebox.showerror("Error", "Password must be maximum 10 characters"); return
        if not name or not re.fullmatch(r"[A-Za-z ]+", name): messagebox.showerror("Error", "Name must contain letters only"); return
        if len(name.split()) > 4: messagebox.showerror("Error", "Name cannot be more than 4 names."); return
        if len(name.split()) < 2: messagebox.showerror("Error", "Please enter at least First Name and Surname."); return
        CURRENT_STUDENT.update({"name": name, "id": sid, "programme": e_prog.get(), "level": e_level.get()}); MY_COURSES = PROGRAMMES[e_prog.get()]; show_main_app(is_admin=False)
    tk.Button(card_f, text="Login  →", command=do_login, bg=TEAL, fg="white", font=("Segoe UI", 12, "bold"), width=28, bd=0, pady=8).pack(pady=12)

show_login()
root.mainloop()
