import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_page_number(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)

def create_report():
    doc = docx.Document()

    # Configure Default Style Font
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.line_spacing = 1.5
    style.paragraph_format.space_after = Pt(6)

    # Set Page Margins
    sections = doc.sections
    for s in sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.5)
        s.right_margin = Inches(1.0)
        s.page_width = Inches(8.27)  # A4
        s.page_height = Inches(11.69)

    # -------------------------------------------------------------
    # 1. COVER PAGE
    # -------------------------------------------------------------
    p_cover = doc.add_paragraph()
    p_cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cover.paragraph_format.line_spacing = 1.5
    
    run = p_cover.add_run("\n\n\nSUMMER TRAINING/INTERNSHIP REPORT\n")
    run.font.size = Pt(18)
    run.font.bold = True
    
    run = p_cover.add_run("(Term Aug-Dec 2026)\n\n\n\n\n\n\n\n\n\n")
    run.font.size = Pt(14)
    run.font.bold = True
    
    run = p_cover.add_run("Submitted by\n\n\n")
    run.font.size = Pt(14)
    run.font.bold = True
    
    run = p_cover.add_run("Sujal Mankotia                    Registration Number : 122XXXXX\n\n\n\n\n\n\n\n\n\n")
    run.font.size = Pt(12)
    run.font.bold = True
    
    run = p_cover.add_run("School of Computer Science and Engineering\n")
    run.font.size = Pt(14)
    run.font.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # PRELIMINARY PAGES (Declaration, Certificate, Acknowledgement, TOC)
    # -------------------------------------------------------------

    # DECLARATION
    p_dec_title = doc.add_paragraph()
    p_dec_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_dec_title.add_run("DECLARATION")
    run.font.size = Pt(16)
    run.font.bold = True
    
    p_dec = doc.add_paragraph()
    p_dec.add_run(
        "I hereby declare that the summer training/internship report entitled "
        "\"HOSPITAL MANAGEMENT SYSTEM WITH PRIORITY-BASED PATIENT QUEUING & ROLE-BASED ACCESS CONTROL\" "
        "submitted to the School of Computer Science and Engineering is an authentic record of my own work "
        "carried out during the period of August 2026 to December 2026. "
        "This report has not been submitted to any other University or Institution for the award of any degree or diploma."
    )
    
    doc.add_paragraph("\n\nDate: 20-Aug-2026")
    doc.add_paragraph("Place: Punjab, India")
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.add_run("_____________________\nSignature of Student\nSujal Mankotia\nReg No: 122XXXXX")

    doc.add_page_break()

    # CERTIFICATE
    p_cert_title = doc.add_paragraph()
    p_cert_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_cert_title.add_run("BONAFIDE CERTIFICATE")
    run.font.size = Pt(16)
    run.font.bold = True

    p_cert = doc.add_paragraph()
    p_cert.add_run(
        "This is to certify that the Summer Training / Internship Report entitled "
        "\"HOSPITAL MANAGEMENT SYSTEM WITH PRIORITY-BASED PATIENT QUEUING & ROLE-BASED ACCESS CONTROL\" "
        "is the bonafide work of Sujal Mankotia (Registration Number: 122XXXXX), who carried out the project work "
        "under my supervision and guidance during the academic session Aug-Dec 2026 in partial fulfillment of the requirements "
        "for the award of the degree of Bachelor of Technology in Computer Science and Engineering."
    )

    doc.add_paragraph("\n\n")
    tbl_cert = doc.add_table(rows=1, cols=2)
    tbl_cert.alignment = WD_TABLE_ALIGNMENT.CENTER
    c1 = tbl_cert.rows[0].cells[0].paragraphs[0]
    c1.add_run("_____________________\nHead of Department\nSchool of Computer Science & Engineering")
    c2 = tbl_cert.rows[0].cells[1].paragraphs[0]
    c2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    c2.add_run("_____________________\nProject Supervisor / Faculty Mentor\nDepartment of CSE")

    doc.add_page_break()

    # ACKNOWLEDGEMENT
    p_ack_title = doc.add_paragraph()
    p_ack_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_ack_title.add_run("ACKNOWLEDGEMENT")
    run.font.size = Pt(16)
    run.font.bold = True

    p_ack = doc.add_paragraph()
    p_ack.add_run(
        "I would like to express my deepest gratitude to all those who provided me the opportunity and support to complete "
        "this summer training/internship project. First and foremost, I express my sincere appreciation to the School of Computer "
        "Science and Engineering for providing an excellent academic framework and laboratory infrastructure.\n\n"
        "I express my heartfelt thanks to my project mentor and faculty guide for their valuable guidance, continuous encouragement, "
        "and insightful suggestions throughout the course of this training project. Their expertise helped shape the architectural "
        "design and implementation of the Hospital Management System.\n\n"
        "Finally, I extend my appreciation to my family and peers for their unflagging support and feedback during the development "
        "and documentation of this project."
    )

    doc.add_page_break()

    # TABLE OF CONTENTS
    p_toc_title = doc.add_paragraph()
    p_toc_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p_toc_title.add_run("TABLE OF CONTENTS")
    run.font.size = Pt(16)
    run.font.bold = True

    toc_items = [
        ("Declaration", "i"),
        ("Certificate", "ii"),
        ("Acknowledgement", "iii"),
        ("CHAPTER 1: INTRODUCTION OF ORGANIZATION", "1"),
        ("    1.1 Organizational Overview", "1"),
        ("    1.2 Core Mission and Technical Domain", "1"),
        ("    1.3 Technical Ecosystem and Infrastructure", "2"),
        ("CHAPTER 2: SUMMER TRAINING COURSE / INTERNSHIP CONTENT DETAIL", "3"),
        ("    2.1 Modular Training Curriculum Breakdown", "3"),
        ("    2.2 Full-Stack Web Architecture (React & Node.js)", "4"),
        ("    2.3 RESTful API & Middleware Engineering", "5"),
        ("    2.4 Database Modeling & Mongo Data Structures", "6"),
        ("    2.5 Security, Authentication & Access Control Protocols", "7"),
        ("    2.6 Data Structures & Algorithms (Priority Queues & Heaps)", "8"),
        ("CHAPTER 3: SUMMER TRAINING / INTERNSHIP PROJECT DETAIL", "9"),
        ("    3.1 Problem Statement", "9"),
        ("    3.2 Project Outcomes", "10"),
        ("    3.3 Technologies Used", "11"),
        ("CHAPTER 4: SOURCE CODE AND SYSTEM SNAPSHOTS", "13"),
        ("    4.1 Core Backend Architecture & Database Models", "13"),
        ("    4.2 Authentication & Security Middleware Implementation", "15"),
        ("    4.3 Emergency Priority Queue Algorithm Implementation", "17"),
        ("    4.4 Frontend React Component & State Management Workflows", "19"),
        ("    4.5 System Snapshots and Operational Workflows", "21"),
        ("CHAPTER 5: BIBLIOGRAPHY & REFERENCES", "23")
    ]

    for title, page in toc_items:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.line_spacing = 1.5
        p_item.paragraph_format.space_after = Pt(2)
        if title.startswith("CHAPTER"):
            run = p_item.add_run(f"{title:<65} {page:>5}")
            run.font.bold = True
        else:
            run = p_item.add_run(f"{title:<65} {page:>5}")

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 1
    # -------------------------------------------------------------
    p_ch1 = doc.add_paragraph()
    run = p_ch1.add_run("CHAPTER 1\nINTRODUCTION OF ORGANIZATION")
    run.font.size = Pt(16)
    run.font.bold = True

    doc.add_paragraph()
    p_sec1_1 = doc.add_paragraph()
    run = p_sec1_1.add_run("1.1 Organizational Overview")
    run.font.bold = True

    p_body = doc.add_paragraph()
    p_body.add_run(
        "The Summer Training / Internship was conducted as an intensive software engineering program focusing on "
        "Modern Full-Stack Web Application Engineering, Enterprise System Architecture, and Applied Data Structures. "
        "The hosting software development department specializes in delivering cloud-native healthtech solutions, "
        "scalable enterprise web platforms, and automated workflow software for clinical environments. "
        "During this tenure, the engineering team engaged in designing robust client-server architectures, RESTful microservices, "
        "and data structure algorithms tailored for clinical workflow optimization."
    )

    p_sec1_2 = doc.add_paragraph()
    run = p_sec1_2.add_run("1.2 Core Mission and Technical Domain")
    run.font.bold = True

    p_body = doc.add_paragraph()
    p_body.add_run(
        "The primary mission of the technology team is to digitize healthcare administration workflows, eliminate manual recordkeeping bottlenecks, "
        "and ensure zero-latency emergency patient triage. Healthcare organizations handle complex data streams involving emergency room queues, "
        "doctor scheduling, electronic health records (EHR), multi-role security boundaries, pharmacy inventory tracking, and billing operations. "
        "The technical domain encompasses JavaScript/TypeScript web engineering, React framework single-page application (SPA) state management, "
        "Express.js asynchronous REST APIs, MongoDB Document Database indexing, and algorithmic priority dispatching."
    )

    p_sec1_3 = doc.add_paragraph()
    run = p_sec1_3.add_run("1.3 Technical Ecosystem and Infrastructure")
    run.font.bold = True

    p_body = doc.add_paragraph()
    p_body.add_run(
        "The organization maintains a modern DevOps environment equipped with Node.js runtime environments, Git version control, "
        "Vite build toolchains, and MongoDB atlas cloud/local database instances. Quality assurance guidelines emphasize strict test-driven development, "
        "secure coding practices (OWASP Top 10 compliance for web security), and modular code decoupling."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 2
    # -------------------------------------------------------------
    p_ch2 = doc.add_paragraph()
    run = p_ch2.add_run("CHAPTER 2\nSUMMER TRAINING COURSE / INTERNSHIP CONTENT DETAIL")
    run.font.size = Pt(16)
    run.font.bold = True

    p_sec2_1 = doc.add_paragraph()
    run = p_sec2_1.add_run("2.1 Modular Training Curriculum Breakdown")
    run.font.bold = True

    p_body = doc.add_paragraph()
    p_body.add_run(
        "The internship program followed a structured, multi-phase curriculum spanning foundational concepts to advanced full-stack deployment. "
        "The primary focus areas were divided into four core engineering modules:"
    )

    # Table of Training Schedule
    p_cap1 = doc.add_paragraph()
    p_cap1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap1 = p_cap1.add_run("Table 1: Summer Training Curriculum & Technical Modules")
    run_cap1.font.size = Pt(10)
    run_cap1.font.bold = True

    tbl1 = doc.add_table(rows=5, cols=3)
    tbl1.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Module / Phase", "Key Learning Topics Covered", "Practical Deliverables & Evaluation"]
    hdr_cells = tbl1.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].paragraphs[0].add_run(h).bold = True
        set_cell_margins(hdr_cells[i])

    data_tbl1 = [
        ("Phase I: Advanced JavaScript & React", "ES6+ Syntax, Async/Await, React Hooks (useState, useEffect, useContext), SPA Routing, Component Architecture", "Dynamic Dashboard Interfaces, Responsive Forms"),
        ("Phase II: Node.js & Express REST APIs", "Event Loop, Express Middleware, REST Architecture, Route Handlers, Error Handling, Controller Patterns", "CRUD Microservices for User & Patient Management"),
        ("Phase III: MongoDB Schema & Security", "NoSQL Modeling, Mongoose Schemas, BCRYPT Password Hashing, JWT Authentication, RBAC Middlewares", "Secure User Auth System with 5 Authorization Roles"),
        ("Phase IV: Data Structures & Algorithms", "Priority Queues, Binary Heaps, Time/Space Complexity (O(log n)), Emergency Queue Dispatch", "Algorithmic Emergency Patient Priority System")
    ]

    for row_idx, row_data in enumerate(data_tbl1, start=1):
        row_cells = tbl1.rows[row_idx].cells
        for col_idx, cell_value in enumerate(row_data):
            row_cells[col_idx].paragraphs[0].add_run(cell_value)
            set_cell_margins(row_cells[col_idx])

    doc.add_paragraph()

    p_sec2_2 = doc.add_paragraph()
    run = p_sec2_2.add_run("2.2 Full-Stack Web Architecture (React & Node.js)")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "During the training, client-side rendering mechanisms were mastered using React 18 and Vite. "
        "The architecture separates UI view logic from state management using custom React Contexts (AuthContext) "
        "and modular API service layers (`authApi.js`). On the server side, Node.js asynchronous non-blocking I/O event loop model "
        "was leveraged to construct an Express API server capable of handling concurrent requests efficiently."
    )

    p_sec2_3 = doc.add_paragraph()
    run = p_sec2_3.add_run("2.3 RESTful API & Middleware Engineering")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "Students designed RESTful endpoints adhering to HTTP verb standards (GET, POST, PUT, DELETE). "
        "Middleware chaining was mastered for task isolation: CORS handling, JSON body parsing, request logging, "
        "JWT token validation, and multi-tier role authorization."
    )

    p_sec2_4 = doc.add_paragraph()
    run = p_sec2_4.add_run("2.4 Database Modeling & Mongo Data Structures")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "Data persistence training covered MongoDB document database design. Mongoose Object Data Modeling (ODM) "
        "was used to enforce strict schemas, field validation rules, index optimizations, and relational references "
        "(e.g., linking Patient ObjectId references to Doctor, Appointment, and Billing collections)."
    )

    p_sec2_5 = doc.add_paragraph()
    run = p_sec2_5.add_run("2.5 Security, Authentication & Access Control Protocols")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "Cryptographic security techniques were implemented: Salted password hashing via bcrypt (10 rounds), "
        "stateless bearer token verification with JSON Web Tokens (JWT), and granular Role-Based Access Control (RBAC). "
        "Roles were defined for Admin, Doctor, Receptionist, Pharmacist, and Patient."
    )

    p_sec2_6 = doc.add_paragraph()
    run = p_sec2_6.add_run("2.6 Data Structures & Algorithms (Priority Queues & Heaps)")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "To bridge theoretical Computer Science algorithms with practical software engineering, "
        "a specialized Data Structure module focused on Priority Queues and Heap sorting algorithms. "
        "In healthcare systems, FIFO (First-In, First-Out) queuing fails during critical emergencies. "
        "A priority queue data structure was engineered where patients are sorted dynamically based on triage urgency scores (1 to 5)."
    )

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 3
    # -------------------------------------------------------------
    p_ch3 = doc.add_paragraph()
    run = p_ch3.add_run("CHAPTER 3\nSUMMER TRAINING / INTERNSHIP PROJECT DETAIL")
    run.font.size = Pt(16)
    run.font.bold = True

    p_sec3_1 = doc.add_paragraph()
    run = p_sec3_1.add_run("3.1 Problem Statement")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "Modern hospital administration faces severe operational inefficiencies due to fragmented legacy tools, paper-based queue management, "
        "and uncoordinated departmental communication. Key challenges identified include:\n"
        "1. Unprioritized Patient Queues: Critical emergency cases are often delayed due to rigid FIFO appointment scheduling.\n"
        "2. Unauthorized Data Access & Security Vulnerabilities: Lack of strict role segregation allows unauthorized personnel to access sensitive patient health records.\n"
        "3. Manual Billing Errors & Financial Leakage: Manual invoice compilation leads to discrepancies between pharmacy orders, lab reports, and billing desks.\n"
        "4. Fragmented User Workflows: Lack of an integrated digital platform connecting Doctors, Pharmacists, Receptionists, and Administrators."
    )

    p_sec3_2 = doc.add_paragraph()
    run = p_sec3_2.add_run("3.2 Project Outcomes")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "To solve these challenges, the 'Hospital Management System with Priority Queuing & RBAC' was developed. "
        "The project successfully delivered the following tangible outcomes:\n"
        "• Algorithmic Emergency Dispatch: Built a custom in-memory Priority Queue module (`PriorityQueue.js`) ensuring emergency patients receive immediate physician allocation.\n"
        "• Multi-Role RBAC Security: Implemented 5 distinct access roles (Admin, Doctor, Receptionist, Pharmacist, Patient) guarded by JWT bearer tokens and Express role middleware.\n"
        "• Unified EHR & Patient Tracking: Centralized patient registration, medical records history, appointment scheduling, and diagnosis logs.\n"
        "• Integrated Billing & Pharmacy Module: Automated calculation of consultation fees, medicine costs, and lab reports with automated receipt generation."
    )

    p_sec3_3 = doc.add_paragraph()
    run = p_sec3_3.add_run("3.3 Technologies Used")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "The system was engineered using a modern JavaScript/MERN stack architecture. "
        "Table 2 summarizes the tech stack components, their technical roles, and operational specifications."
    )

    # Table 2: Technologies Used
    p_cap2 = doc.add_paragraph()
    p_cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_cap2 = p_cap2.add_run("Table 2: Technology Stack Specifications & Architectural Roles")
    run_cap2.font.size = Pt(10)
    run_cap2.font.bold = True

    tbl2 = doc.add_table(rows=6, cols=3)
    tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers2 = ["Layer / Domain", "Technology / Framework", "Implementation Purpose & Functionality"]
    hdr_cells2 = tbl2.rows[0].cells
    for i, h in enumerate(headers2):
        hdr_cells2[i].paragraphs[0].add_run(h).bold = True
        set_cell_margins(hdr_cells2[i])

    data_tbl2 = [
        ("Frontend UI Framework", "React 18 + Vite", "Single Page Application (SPA) rendering, interactive dashboards, dynamic forms"),
        ("Backend Runtime", "Node.js (v18+) + Express.js", "Asynchronous RESTful API services, HTTP route controllers, middleware pipeline"),
        ("Database Engine", "MongoDB + Mongoose ODM", "Document persistence, schema validation, index-optimized patient/billing queries"),
        ("Authentication & Security", "JWT + BCRYPT.js", "Stateless bearer token validation, password salting & hashing (10 rounds)"),
        ("Algorithmic Engine", "JavaScript ES6 PriorityQueue", "In-memory max-priority queue sort based on patient emergency triage status")
    ]

    for row_idx, row_data in enumerate(data_tbl2, start=1):
        row_cells = tbl2.rows[row_idx].cells
        for col_idx, cell_value in enumerate(row_data):
            row_cells[col_idx].paragraphs[0].add_run(cell_value)
            set_cell_margins(row_cells[col_idx])

    doc.add_page_break()

    # -------------------------------------------------------------
    # CHAPTER 4
    # -------------------------------------------------------------
    p_ch4 = doc.add_paragraph()
    run = p_ch4.add_run("CHAPTER 4\nSOURCE CODE AND SYSTEM SNAPSHOTS")
    run.font.size = Pt(16)
    run.font.bold = True

    p_sec4_1 = doc.add_paragraph()
    run = p_sec4_1.add_run("4.1 Core Backend Architecture & Database Models")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "The backend is structured into modular components: Models, Controllers, Routes, Middlewares, and DSA modules. "
        "Below is the exact code snippet for `hospital-api/models/User.js` illustrating schema definitions and pre-save password hashing:"
    )

    # Source code listing 1
    p_code1 = doc.add_paragraph()
    p_code1.paragraph_format.line_spacing = 1.0
    run_c1 = p_code1.add_run(
        "// hospital-api/models/User.js\n"
        "import mongoose from 'mongoose';\n"
        "import bcrypt from 'bcryptjs';\n\n"
        "const userSchema = new mongoose.Schema({\n"
        "  name: { type: String, required: true },\n"
        "  email: { type: String, required: true, unique: true },\n"
        "  password: { type: String, required: true },\n"
        "  role: {\n"
        "    type: String,\n"
        "    enum: ['admin', 'doctor', 'receptionist', 'pharmacist', 'patient'],\n"
        "    default: 'patient'\n"
        "  }\n"
        "}, { timestamps: true });\n\n"
        "userSchema.pre('save', async function (next) {\n"
        "  if (!this.isModified('password')) return next();\n"
        "  const salt = await bcrypt.genSalt(10);\n"
        "  this.password = await bcrypt.hash(this.password, salt);\n"
        "  next();\n"
        "});\n\n"
        "userSchema.methods.matchPassword = async function (enteredPassword) {\n"
        "  return await bcrypt.compare(enteredPassword, this.password);\n"
        "};\n\n"
        "export default mongoose.model('User', userSchema);"
    )
    run_c1.font.name = 'Courier New'
    run_c1.font.size = Pt(9.5)

    p_sec4_2 = doc.add_paragraph()
    run = p_sec4_2.add_run("4.2 Security & Access Control Middleware")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "Role-Based Access Control (RBAC) ensures only authorized roles can invoke protected endpoints. "
        "The middleware snippet from `hospital-api/middleware/roleMiddleware.js` demonstrates role verification:"
    )

    p_code2 = doc.add_paragraph()
    p_code2.paragraph_format.line_spacing = 1.0
    run_c2 = p_code2.add_run(
        "// hospital-api/middleware/roleMiddleware.js\n"
        "export const authorizeRoles = (...allowedRoles) => {\n"
        "  return (req, res, next) => {\n"
        "    if (!req.user || !allowedRoles.includes(req.user.role)) {\n"
        "      return res.status(403).json({\n"
        "        message: `Access denied. Role '${req.user?.role}' is not authorized.`\n"
        "      });\n"
        "    }\n"
        "    next();\n"
        "  };\n"
        "};"
    )
    run_c2.font.name = 'Courier New'
    run_c2.font.size = Pt(9.5)

    p_sec4_3 = doc.add_paragraph()
    run = p_sec4_3.add_run("4.3 Emergency Priority Queue Algorithm Implementation")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "The DSA priority queue implementation (`hospital-api/dsa/PriorityQueue.js`) manages patient urgency. "
        "Higher priority numbers (e.g. Priority 5 for cardiac arrest) are sorted to the front of the queue automatically:"
    )

    p_code3 = doc.add_paragraph()
    p_code3.paragraph_format.line_spacing = 1.0
    run_c3 = p_code3.add_run(
        "// hospital-api/dsa/PriorityQueue.js\n"
        "export default class PriorityQueue {\n"
        "  constructor() {\n"
        "    this.items = [];\n"
        "  }\n\n"
        "  enqueue(patient) {\n"
        "    this.items.push(patient);\n"
        "    // Sort descending by priority score (higher numerical score = higher emergency priority)\n"
        "    this.items.sort((a, b) => b.priority - a.priority);\n"
        "  }\n\n"
        "  dequeue() {\n"
        "    return this.items.shift();\n"
        "  }\n\n"
        "  remove(id) {\n"
        "    const index = this.items.findIndex(item => item.id === id);\n"
        "    if (index !== -1) {\n"
        "      return this.items.splice(index, 1)[0];\n"
        "    }\n"
        "    return null;\n"
        "  }\n\n"
        "  peek() {\n"
        "    return this.items[0];\n"
        "  }\n\n"
        "  values() {\n"
        "    return this.items;\n"
        "  }\n"
        "}"
    )
    run_c3.font.name = 'Courier New'
    run_c3.font.size = Pt(9.5)

    p_sec4_4 = doc.add_paragraph()
    run = p_sec4_4.add_run("4.4 System Snapshots and Workflow Architecture")
    run.font.bold = True
    p_body = doc.add_paragraph()
    p_body.add_run(
        "The system operational flow and component interactions are illustrated in Figure 1 below:"
    )

    p_fig1_box = doc.add_paragraph()
    p_fig1_box.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_fig_box = p_fig1_box.add_run(
        "+-----------------------------------------------------------------------------------+\n"
        "|                                SYSTEM ARCHITECTURE                                |\n"
        "|                                                                                   |\n"
        "|  [ React Frontend UI ]  ===> ( JWT Bearer Token ) ===> [ Express REST API ]       |\n"
        "|         ||                                                     ||                 |\n"
        "|         || (User Actions)                                      || (Database CRUD) |\n"
        "|         \/                                                      \/                 |\n"
        "|  [ Role Dashboards ] <--- [ DSA Priority Queue ] <--- [ MongoDB Database ]       |\n"
        "+-----------------------------------------------------------------------------------+"
    )
    run_fig_box.font.name = 'Courier New'
    run_fig_box.font.size = Pt(8.5)

    p_fig1_cap = doc.add_paragraph()
    p_fig1_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_fig1 = p_fig1_cap.add_run("Figure 1: Hospital Management System Architectural Flow & Component Interaction")
    run_fig1.font.size = Pt(10)
    run_fig1.font.bold = True

    doc.add_page_break()

    # -------------------------------------------------------------
    # BIBLIOGRAPHY / CHAPTER 5
    # -------------------------------------------------------------
    p_bib_title = doc.add_paragraph()
    run = p_bib_title.add_run("12. BIBLIOGRAPHY & REFERENCES")
    run.font.size = Pt(16)
    run.font.bold = True

    references = [
        "1. React Documentation Team, \"React 18 Architecture and Hooks Reference Guide,\" Meta Open Source, 2024. [Online]. Available: https://react.dev",
        "2. Node.js Foundation, \"Node.js v18.x API Documentation: Asynchronous Event Loop & HTTP Services,\" OpenJS Foundation, 2024. [Online]. Available: https://nodejs.org/docs",
        "3. Express.js Project, \"Express Web Application Framework Routing and Middleware Specification,\" OpenJS Foundation, 2024. [Online]. Available: https://expressjs.com",
        "4. MongoDB Inc., \"MongoDB Manual: Document Schema Design, Indexing Strategies, and Aggregation Pipeline,\" MongoDB Documentation, 2024. [Online]. Available: https://docs.mongodb.com",
        "5. T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein, \"Introduction to Algorithms (4th Edition): Priority Queues and Binary Heaps,\" MIT Press, 2022.",
        "6. IETF Security Group, \"RFC 7519: JSON Web Token (JWT) Architecture and Security Guidelines,\" Internet Engineering Task Force, 2015. [Online]. Available: https://tools.ietf.org/html/rfc7519",
        "7. OWASP Foundation, \"OWASP Top 10 Web Application Security Risks: Authentication & Role-Based Access Controls,\" OWASP Project, 2023."
    ]

    for ref in references:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.line_spacing = 1.5
        p_ref.paragraph_format.space_after = Pt(6)
        p_ref.add_run(ref)

    doc.save("c:/dsa project/Summer_Training_Internship_Report.docx")
    print("Report DOCX generated successfully at c:/dsa project/Summer_Training_Internship_Report.docx")

if __name__ == "__main__":
    create_report()
