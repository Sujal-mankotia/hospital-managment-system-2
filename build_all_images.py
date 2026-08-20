import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs('pdf_images', exist_ok=True)

def get_font(size, bold=False):
    try:
        font_name = 'arialbd.ttf' if bold else 'arial.ttf'
        return ImageFont.truetype(font_name, size)
    except:
        return ImageFont.load_default()

FONT_TITLE = get_font(18, bold=True)
FONT_SUBTITLE = get_font(13)
FONT_HEADER = get_font(14, bold=True)
FONT_BODY = get_font(12)
FONT_SMALL = get_font(11)
FONT_TINY = get_font(10)
FONT_BADGE = get_font(11, bold=True)

def draw_sidebar(draw, active_index=0):
    # Sidebar width 210, height 560
    draw.rectangle([0, 0, 210, 560], fill='#0F172A')
    
    # Brand
    draw.ellipse([18, 18, 42, 42], fill='#0F6FDE')
    draw.text((50, 20), 'Meridian Health', fill='white', font=get_font(15, bold=True))
    
    # Nav items
    nav_items = [
        ('📊  Dashboard', 'dashboard'),
        ('👥  Patients', 'patients'),
        ('👨‍⚕️  Doctors', 'doctors'),
        ('📅  Appointments', 'appointments'),
        ('💳  Billing', 'billing'),
        ('🔑  User Admin', 'users'),
        ('⚙️  Settings', 'settings')
    ]
    
    y = 75
    for idx, (label, target) in enumerate(nav_items):
        is_active = (idx == active_index)
        if is_active:
            draw.rectangle([10, y, 200, y+36], fill='#0F6FDE')
            draw.text((24, y+8), label, fill='white', font=get_font(12, bold=True))
        else:
            draw.text((24, y+8), label, fill='#94A3B8', font=get_font(12))
        y += 44

    # Footer user profile
    draw.rectangle([10, 495, 200, 545], fill='#1E293B')
    draw.ellipse([18, 505, 48, 535], fill='#3B82F6')
    draw.text((28, 510), 'S', fill='white', font=get_font(14, bold=True))
    draw.text((56, 506), 'Sujal Mankotia', fill='white', font=get_font(11, bold=True))
    draw.text((56, 524), 'System Admin', fill='#94A3B8', font=get_font(10))

def create_base_canvas(active_index, page_title, page_subtitle, button_text=None):
    w, h = 1000, 560
    img = Image.new('RGB', (w, h), '#F8FAFC')
    draw = ImageDraw.Draw(img)
    
    # Sidebar
    draw_sidebar(draw, active_index)
    
    # Top Bar / Page Header
    draw.rectangle([210, 0, 1000, 65], fill='white', outline='#E2E8F0', width=1)
    draw.text((235, 12), page_title, fill='#0F172A', font=FONT_TITLE)
    draw.text((235, 38), page_subtitle, fill='#64748B', font=FONT_SUBTITLE)
    
    if button_text:
        draw.rectangle([840, 15, 980, 48], fill='#0F6FDE')
        draw.text((855, 24), button_text, fill='white', font=get_font(12, bold=True))
        
    return img, draw

# 1. Login Screen
def make_login():
    w, h = 1000, 560
    img = Image.new('RGB', (w, h), '#F8FAFC')
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, 500, h], fill='#0F6FDE')
    draw.text((40, 200), 'Meridian Health System', fill='white', font=get_font(26, bold=True))
    draw.text((40, 245), 'A unified hospital management platform for patients,', fill='#E0F2FE', font=get_font(14))
    draw.text((40, 270), 'doctors, appointments, and billing coordination.', fill='#E0F2FE', font=get_font(14))

    card_x1, card_y1, card_x2, card_y2 = 560, 65, 940, 495
    draw.rectangle([card_x1, card_y1, card_x2, card_y2], fill='white', outline='#E2E8F0', width=1)
    draw.ellipse([590, 95, 622, 127], fill='#0F6FDE')
    draw.text((632, 98), 'Meridian Health', fill='#1E293B', font=get_font(18, bold=True))
    draw.text((590, 150), 'Welcome back', fill='#0F172A', font=get_font(22, bold=True))
    draw.text((590, 182), 'Sign in to access your hospital portal', fill='#64748B', font=get_font(13))

    draw.text((590, 230), 'Email Address', fill='#334155', font=get_font(12, bold=True))
    draw.rectangle([590, 255, 910, 295], fill='white', outline='#CBD5E1', width=1)
    draw.text((602, 267), 'sujalmankotia15@gmail.com', fill='#1E293B', font=get_font(13))

    draw.text((590, 310), 'Password', fill='#334155', font=get_font(12, bold=True))
    draw.rectangle([590, 335, 910, 375], fill='white', outline='#0F6FDE', width=2)
    draw.text((602, 347), '••••••••', fill='#1E293B', font=get_font(13))

    draw.rectangle([590, 410, 910, 452], fill='#0F6FDE')
    draw.text((710, 423), 'Sign In', fill='white', font=get_font(14, bold=True))

    img.save('pdf_images/fig1_login.png')

# 2. Dashboard Screen
def make_dashboard():
    img, draw = create_base_canvas(0, 'Dashboard Overview', 'Real-time hospital statistics & activity monitoring', '+ Add Patient')
    
    # 4 Stat Cards
    stats = [
        ('Total Patients', '128', '+12% this month', '#EFF6FF', '#1D4ED8'),
        ('Active Doctors', '24', 'Across 8 departments', '#F0FDF4', '#15803D'),
        ('Appointments', '42', '12 Scheduled today', '#FEF3C7', '#B45309'),
        ('Total Bills', '₹1,84,500', '₹42,000 pending', '#F3E8FF', '#6B21A8')
    ]
    
    x = 235
    for title, val, sub, bg, color in stats:
        draw.rectangle([x, 80, x+175, 160], fill='white', outline='#E2E8F0', width=1)
        draw.rectangle([x+10, 90, x+40, 120], fill=bg)
        draw.text((x+12, 125), title, fill='#64748B', font=get_font(10, bold=True))
        draw.text((x+12, 100), val, fill='#0F172A', font=get_font(16, bold=True))
        draw.text((x+12, 142), sub, fill=color, font=get_font(9))
        x += 188

    # Recent Patients Table Card
    draw.rectangle([235, 180, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.text((255, 195), 'Recent Patient Admissions & Triage Status', fill='#0F172A', font=FONT_HEADER)
    
    # Table Header
    draw.rectangle([255, 230, 960, 260], fill='#F1F5F9')
    headers = [('PATIENT ID', 270), ('PATIENT NAME', 370), ('AGE', 520), ('GENDER', 570), ('DISEASE / CONDITION', 660), ('STATUS', 860)]
    for h_text, h_x in headers:
        draw.text((h_x, 240), h_text, fill='#475569', font=get_font(10, bold=True))
        
    rows = [
        ('PT-20481', 'Aarav Sharma', '45', 'Male', 'Hypertension', 'Admitted', '#DBEAFE', '#1E40AF'),
        ('PT-20482', 'Diya Patel', '32', 'Female', 'Type 2 Diabetes', 'Stable', '#DCFCE7', '#166534'),
        ('PT-20483', 'Arjun Iyer', '58', 'Male', 'Acute Gastritis', 'Critical', '#FEE2E2', '#991B1B'),
        ('PT-20484', 'Ananya Nair', '29', 'Female', 'Migraine & Fever', 'Discharged', '#F3E8FF', '#6B21A8'),
        ('PT-20485', 'Kunal Mehta', '51', 'Male', 'Thyroid Disorder', 'Stable', '#DCFCE7', '#166534'),
        ('PT-20486', 'Pooja Reddy', '38', 'Female', 'Asthma Follow-up', 'Admitted', '#DBEAFE', '#1E40AF'),
    ]
    
    y = 270
    for pid, name, age, gen, dis, st, bg_c, txt_c in rows:
        draw.text((270, y+8), pid, fill='#0F6FDE', font=get_font(11, bold=True))
        draw.text((370, y+8), name, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((520, y+8), age, fill='#334155', font=FONT_SMALL)
        draw.text((570, y+8), gen, fill='#334155', font=FONT_SMALL)
        draw.text((660, y+8), dis, fill='#334155', font=FONT_SMALL)
        
        # Status Pill
        draw.rectangle([855, y+4, 935, y+24], fill=bg_c)
        draw.text((865, y+7), st, fill=txt_c, font=FONT_BADGE)
        
        y += 40
        draw.line([255, y, 960, y], fill='#F1F5F9', width=1)

    img.save('pdf_images/fig2_dashboard.png')

# 3. Patients Screen
def make_patients():
    img, draw = create_base_canvas(1, 'Patients Management', 'Register, track, and search hospital patient records', '+ Add Patient')
    
    # Filter Bar Card
    draw.rectangle([235, 78, 980, 125], fill='white', outline='#E2E8F0', width=1)
    draw.rectangle([250, 88, 550, 115], fill='#F8FAFC', outline='#CBD5E1', width=1)
    draw.text((260, 94), '🔍 Search by name, ID, or disease...', fill='#94A3B8', font=FONT_SMALL)
    
    # Patients Table
    draw.rectangle([235, 140, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.rectangle([255, 155, 960, 185], fill='#F1F5F9')
    
    headers = [('ID', 270), ('NAME', 360), ('AGE/GEN', 490), ('BLOOD', 570), ('DISEASE', 650), ('DOCTOR', 770), ('STATUS', 880)]
    for h_text, h_x in headers:
        draw.text((h_x, 163), h_text, fill='#475569', font=get_font(10, bold=True))

    rows = [
        ('PT-20481', 'Aarav Sharma', '45 / M', 'O+', 'Hypertension', 'Dr. Rohan Mehta', 'Admitted', '#DBEAFE', '#1E40AF'),
        ('PT-20482', 'Diya Patel', '32 / F', 'A+', 'Diabetes', 'Dr. Kavita Rao', 'Stable', '#DCFCE7', '#166534'),
        ('PT-20483', 'Arjun Iyer', '58 / M', 'B+', 'Acute Gastritis', 'Dr. Arjun Verma', 'Critical', '#FEE2E2', '#991B1B'),
        ('PT-20484', 'Ananya Nair', '29 / F', 'AB+', 'Migraine', 'Dr. Neha Kapoor', 'Discharged', '#F3E8FF', '#6B21A8'),
        ('PT-20485', 'Kunal Mehta', '51 / M', 'O-', 'Thyroid Disorder', 'Dr. Priya Sen', 'Stable', '#DCFCE7', '#166534'),
        ('PT-20486', 'Pooja Reddy', '38 / F', 'B-', 'Asthma', 'Dr. Imran Qureshi', 'Admitted', '#DBEAFE', '#1E40AF'),
        ('PT-20487', 'Sahil Singh', '64 / M', 'A-', 'Cardiac Checkup', 'Dr. Rohan Mehta', 'Stable', '#DCFCE7', '#166534'),
    ]

    y = 195
    for pid, name, ag, bld, dis, doc, st, bg_c, txt_c in rows:
        draw.text((270, y+8), pid, fill='#0F6FDE', font=get_font(11, bold=True))
        draw.text((360, y+8), name, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((490, y+8), ag, fill='#334155', font=FONT_SMALL)
        draw.text((570, y+8), bld, fill='#DC2626', font=get_font(11, bold=True))
        draw.text((650, y+8), dis, fill='#334155', font=FONT_SMALL)
        draw.text((770, y+8), doc, fill='#334155', font=FONT_SMALL)

        draw.rectangle([875, y+4, 950, y+24], fill=bg_c)
        draw.text((883, y+7), st, fill=txt_c, font=FONT_BADGE)

        y += 44
        draw.line([255, y, 960, y], fill='#F1F5F9', width=1)

    img.save('pdf_images/fig3_patients.png')

# 4. Doctors Screen
def make_doctors():
    img, draw = create_base_canvas(2, 'Doctors Directory', 'Manage medical staff, specializations, & OPD availability', '+ Add Doctor')

    # Grid of Doctor Cards
    doctors = [
        ('Dr. Rohan Mehta', 'Cardiology', 'MD, DM Cardiology • 14 yrs exp', 'Available', '#DCFCE7', '#166534', '42 Patients'),
        ('Dr. Kavita Rao', 'Neurology', 'MD, DM Neurology • 18 yrs exp', 'In Surgery', '#FEF3C7', '#92400E', '37 Patients'),
        ('Dr. Arjun Verma', 'Orthopedics', 'MS Orthopedics • 10 yrs exp', 'Available', '#DCFCE7', '#166534', '51 Patients'),
        ('Dr. Neha Kapoor', 'Gynecology', 'MD Obstetrics & Gynae • 12 yrs', 'On Leave', '#FEE2E2', '#991B1B', '29 Patients'),
        ('Dr. Priya Sen', 'Pediatrics', 'MD Pediatrics • 9 yrs exp', 'Available', '#DCFCE7', '#166534', '63 Patients'),
        ('Dr. Imran Qureshi', 'Pulmonology', 'MD Pulmonology • 15 yrs exp', 'Available', '#DCFCE7', '#166534', '33 Patients'),
    ]

    positions = [
        (235, 85), (610, 85),
        (235, 230), (610, 230),
        (235, 375), (610, 375)
    ]

    for (name, dept, qual, st, bg_c, txt_c, pts), (x, y) in zip(doctors, positions):
        draw.rectangle([x, y, x+355, y+130], fill='white', outline='#E2E8F0', width=1)
        draw.ellipse([x+15, y+15, x+65, y+65], fill='#DBEAFE')
        draw.text((x+32, y+27), name[4], fill='#1E40AF', font=get_font(18, bold=True))

        draw.text((x+80, y+15), name, fill='#0F172A', font=FONT_HEADER)
        draw.text((x+80, y+37), dept, fill='#0F6FDE', font=get_font(12, bold=True))
        draw.text((x+80, y+55), qual, fill='#64748B', font=FONT_TINY)

        draw.rectangle([x+15, y+85, x+110, y+110], fill=bg_c)
        draw.text((x+25, y+91), st, fill=txt_c, font=FONT_BADGE)

        draw.text((x+240, y+91), pts, fill='#475569', font=get_font(11, bold=True))

    img.save('pdf_images/fig4_doctors.png')

# 5. Appointments Screen
def make_appointments():
    img, draw = create_base_canvas(3, 'Appointments & Patient Queue', 'Schedule consultation tokens & manage FIFO triage queue', '+ Book Appointment')

    # Queue Alert Box
    draw.rectangle([235, 78, 980, 125], fill='#EFF6FF', outline='#BFDBFE', width=1)
    draw.text((255, 90), '⚡ Priority Queue Active: 3 Emergency cases in queue. Next patient called automatically by FIFO priority.', fill='#1E40AF', font=get_font(11, bold=True))

    # Appointments Table
    draw.rectangle([235, 140, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.rectangle([255, 155, 960, 185], fill='#F1F5F9')

    headers = [('APP ID', 270), ('PATIENT', 360), ('ASSIGNED DOCTOR', 510), ('DATE & TIME', 670), ('PRIORITY', 800), ('STATUS', 890)]
    for h_text, h_x in headers:
        draw.text((h_x, 163), h_text, fill='#475569', font=get_font(10, bold=True))

    rows = [
        ('AP-88001', 'Aarav Sharma', 'Dr. Rohan Mehta', 'Today 09:30 AM', 'Emergency', '#FEE2E2', '#991B1B', 'In Progress', '#DBEAFE', '#1E40AF'),
        ('AP-88002', 'Diya Patel', 'Dr. Kavita Rao', 'Today 10:00 AM', 'Follow-up', '#FEF3C7', '#92400E', 'Waiting', '#F3E8FF', '#6B21A8'),
        ('AP-88003', 'Arjun Iyer', 'Dr. Arjun Verma', 'Today 10:30 AM', 'Emergency', '#FEE2E2', '#991B1B', 'Waiting', '#F3E8FF', '#6B21A8'),
        ('AP-88004', 'Ananya Nair', 'Dr. Neha Kapoor', 'Today 11:15 AM', 'Routine', '#E0F2FE', '#0369A1', 'Confirmed', '#DCFCE7', '#166534'),
        ('AP-88005', 'Kunal Mehta', 'Dr. Priya Sen', 'Today 11:45 AM', 'Routine', '#E0F2FE', '#0369A1', 'Confirmed', '#DCFCE7', '#166534'),
        ('AP-88006', 'Pooja Reddy', 'Dr. Imran Qureshi', 'Tomorrow 09:00 AM', 'Follow-up', '#FEF3C7', '#92400E', 'Scheduled', '#F1F5F9', '#334155'),
    ]

    y = 195
    for app_id, pat, doc, dt, pri, p_bg, p_txt, st, s_bg, s_txt in rows:
        draw.text((270, y+8), app_id, fill='#0F6FDE', font=get_font(11, bold=True))
        draw.text((360, y+8), pat, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((510, y+8), doc, fill='#334155', font=FONT_SMALL)
        draw.text((670, y+8), dt, fill='#334155', font=FONT_SMALL)

        # Priority Tag
        draw.rectangle([795, y+4, 870, y+24], fill=p_bg)
        draw.text((802, y+7), pri, fill=p_txt, font=FONT_BADGE)

        # Status Tag
        draw.rectangle([885, y+4, 955, y+24], fill=s_bg)
        draw.text((892, y+7), st, fill=s_txt, font=FONT_BADGE)

        y += 48
        draw.line([255, y, 960, y], fill='#F1F5F9', width=1)

    img.save('pdf_images/fig5_appointments.png')

# 6. Billing Screen
def make_billing():
    img, draw = create_base_canvas(4, 'Financial & Billing Records', 'Manage patient invoices, payment status, & service charges', '+ Create Bill')

    # Summary strip
    draw.rectangle([235, 78, 980, 125], fill='white', outline='#E2E8F0', width=1)
    draw.text((255, 93), 'Total Revenue: ₹1,84,500', fill='#0F172A', font=get_font(14, bold=True))
    draw.text((490, 93), 'Collected: ₹1,42,500', fill='#166534', font=get_font(14, bold=True))
    draw.text((710, 93), 'Pending: ₹42,000', fill='#DC2626', font=get_font(14, bold=True))

    # Billing Table
    draw.rectangle([235, 140, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.rectangle([255, 155, 960, 185], fill='#F1F5F9')

    headers = [('BILL NO', 270), ('PATIENT ID & NAME', 370), ('TOTAL AMOUNT', 570), ('PAID', 680), ('METHOD', 770), ('STATUS', 880)]
    for h_text, h_x in headers:
        draw.text((h_x, 163), h_text, fill='#475569', font=get_font(10, bold=True))

    rows = [
        ('INV-2026-001', 'PT-20481 Aarav Sharma', '₹14,500', '₹14,500', 'UPI', 'Paid', '#DCFCE7', '#166534'),
        ('INV-2026-002', 'PT-20482 Diya Patel', '₹8,200', '₹8,200', 'Card', 'Paid', '#DCFCE7', '#166534'),
        ('INV-2026-003', 'PT-20483 Arjun Iyer', '₹35,000', '₹0', 'Pending', 'Pending', '#FEE2E2', '#991B1B'),
        ('INV-2026-004', 'PT-20484 Ananya Nair', '₹4,800', '₹4,800', 'Cash', 'Paid', '#DCFCE7', '#166534'),
        ('INV-2026-005', 'PT-20485 Kunal Mehta', '₹12,000', '₹12,000', 'Insurance', 'Paid', '#DCFCE7', '#166534'),
        ('INV-2026-006', 'PT-20486 Pooja Reddy', '₹7,000', '₹0', 'Pending', 'Pending', '#FEE2E2', '#991B1B'),
    ]

    y = 195
    for inv, pat, amt, pd, mth, st, bg_c, txt_c in rows:
        draw.text((270, y+8), inv, fill='#0F6FDE', font=get_font(11, bold=True))
        draw.text((370, y+8), pat, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((570, y+8), amt, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((680, y+8), pd, fill='#334155', font=FONT_SMALL)
        draw.text((770, y+8), mth, fill='#334155', font=FONT_SMALL)

        draw.rectangle([875, y+4, 945, y+24], fill=bg_c)
        draw.text((887, y+7), st, fill=txt_c, font=FONT_BADGE)

        y += 48
        draw.line([255, y, 960, y], fill='#F1F5F9', width=1)

    img.save('pdf_images/fig6_billing.png')

# 7. User Admin Screen
def make_user_admin():
    img, draw = create_base_canvas(5, 'User Accounts Administration', 'Manage application users, credentials, & system authorization roles', '+ Create User')

    draw.rectangle([235, 80, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.rectangle([255, 95, 960, 125], fill='#F1F5F9')

    headers = [('USER ID', 270), ('NAME', 370), ('EMAIL ADDRESS', 540), ('ROLE', 800), ('STATUS', 890)]
    for h_text, h_x in headers:
        draw.text((h_x, 103), h_text, fill='#475569', font=get_font(10, bold=True))

    rows = [
        ('USR-1', 'Sujal Mankotia', 'sujalmankotia15@gmail.com', 'Admin', '#DBEAFE', '#1E40AF'),
        ('USR-2', 'Dr. Rohan Mehta', 'doctor1@meridianhealth.test', 'Doctor', '#F3E8FF', '#6B21A8'),
        ('USR-3', 'Dr. Kavita Rao', 'doctor2@meridianhealth.test', 'Doctor', '#F3E8FF', '#6B21A8'),
        ('USR-4', 'Riya Malhotra', 'reception1@meridianhealth.test', 'Receptionist', '#E0F2FE', '#0369A1'),
        ('USR-5', 'Manish Saini', 'reception2@meridianhealth.test', 'Receptionist', '#E0F2FE', '#0369A1'),
        ('USR-6', 'Farah Khan', 'pharmacist1@meridianhealth.test', 'Pharmacist', '#FEF3C7', '#92400E'),
        ('USR-7', 'Anjali Menon', 'labtech1@meridianhealth.test', 'Lab Tech', '#DCFCE7', '#166534'),
    ]

    y = 135
    for uid, name, email, role, bg_c, txt_c in rows:
        draw.text((270, y+8), uid, fill='#0F6FDE', font=get_font(11, bold=True))
        draw.text((370, y+8), name, fill='#0F172A', font=get_font(11, bold=True))
        draw.text((540, y+8), email, fill='#475569', font=FONT_SMALL)

        draw.rectangle([790, y+4, 865, y+24], fill=bg_c)
        draw.text((798, y+7), role, fill=txt_c, font=FONT_BADGE)

        draw.rectangle([885, y+4, 945, y+24], fill='#DCFCE7')
        draw.text((895, y+7), 'Active', fill='#166534', font=FONT_BADGE)

        y += 48
        draw.line([255, y, 960, y], fill='#F1F5F9', width=1)

    img.save('pdf_images/fig7_user_admin.png')

# 8. Settings Screen
def make_settings():
    img, draw = create_base_canvas(6, 'System Settings & Architecture', 'Configure system endpoints, runtime parameters, & environment stack', None)

    draw.rectangle([235, 80, 980, 530], fill='white', outline='#E2E8F0', width=1)
    draw.text((260, 105), 'System Settings & Infrastructure Configuration', fill='#0F172A', font=FONT_HEADER)
    draw.text((260, 130), 'Hospital Management System configured with Express & MongoDB backend services.', fill='#64748B', font=FONT_SUBTITLE)

    configs = [
        ('Backend API Base URL', 'http://localhost:5000/api', 'RESTful Endpoints for Patients, Doctors, Appointments, and Bills'),
        ('Backend Runtime & Architecture', 'Node.js Express REST API + MongoDB Mongoose', 'Asynchronous non-blocking event loop runtime with NoSQL document storage'),
        ('Frontend Framework & UI Components', 'Vanilla HTML5, CSS3 & JavaScript (ES6+)', 'Single Page Application (SPA) layout with dark sidebar and modular cards'),
        ('Data Structure Engine', 'In-Memory Priority Queue & Linked List', 'FIFO queue for consultation tokens & Priority Queue for emergency triage'),
    ]

    y = 170
    for label, val, desc in configs:
        draw.text((260, y), label, fill='#334155', font=get_font(12, bold=True))
        draw.rectangle([260, y+24, 950, y+60], fill='#F8FAFC', outline='#CBD5E1', width=1)
        draw.text((275, y+34), val, fill='#0F6FDE', font=get_font(13, bold=True))
        draw.text((260, y+68), desc, fill='#64748B', font=FONT_TINY)
        y += 85

    img.save('pdf_images/fig8_settings.png')

if __name__ == '__main__':
    make_login()
    make_dashboard()
    make_patients()
    make_doctors()
    make_appointments()
    make_billing()
    make_user_admin()
    make_settings()
    print('All 8 module screenshots successfully generated in pdf_images/')
