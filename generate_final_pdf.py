import os
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            return  # Cover page
        
        self.saveState()
        self.setFont("Helvetica", 8.5)
        self.setFillColor(colors.HexColor("#64748B"))
        
        # Header
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(40, 842 - 30, 595 - 40, 842 - 30)
        self.drawString(40, 842 - 25, "MERIDIAN HEALTH — HOSPITAL MANAGEMENT SYSTEM")
        
        # Footer
        self.line(40, 36, 595 - 40, 36)
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(595 - 40, 24, page_text)
        self.drawString(40, 24, "Project Report | Fundamentals of Data Structures")
        self.restoreState()

def build_pdf(filename="Meridian_Health_Hospital_Management_System_Project_Report.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=36,
        bottomMargin=42
    )

    styles = getSampleStyleSheet()

    PRIMARY_BLUE = colors.HexColor("#0F6FDE")
    DARK_TEXT = colors.HexColor("#0F172A")
    MUTED_TEXT = colors.HexColor("#475569")
    CODE_BG = colors.HexColor("#F8FAFC")
    CODE_BORDER = colors.HexColor("#E2E8F0")

    style_cover_title = ParagraphStyle('CoverTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=24, leading=28, alignment=1, textColor=DARK_TEXT, spaceAfter=12)
    style_cover_sub = ParagraphStyle('CoverSub', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=18, leading=22, alignment=1, textColor=DARK_TEXT, spaceAfter=20)
    style_cover_report = ParagraphStyle('CoverReport', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=16, leading=20, alignment=1, textColor=DARK_TEXT, spaceAfter=30)

    style_h1 = ParagraphStyle('SectionH1', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=15, leading=18, textColor=PRIMARY_BLUE, spaceBefore=6, spaceAfter=3)
    style_h2 = ParagraphStyle('SectionH2', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=14, textColor=PRIMARY_BLUE, spaceBefore=5, spaceAfter=2)

    style_body = ParagraphStyle('BodyTextCustom', parent=styles['Normal'], fontName='Helvetica', fontSize=9.2, leading=13, textColor=DARK_TEXT, spaceAfter=4)
    style_bullet = ParagraphStyle('BulletCustom', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=12.5, textColor=DARK_TEXT, leftIndent=12, firstLineIndent=-8, spaceAfter=2)

    style_code = ParagraphStyle('CodeCustom', parent=styles['Normal'], fontName='Courier', fontSize=7.8, leading=10, textColor=colors.HexColor("#1E293B"))
    style_caption = ParagraphStyle('CaptionCustom', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8, leading=10, textColor=MUTED_TEXT, spaceBefore=1, spaceAfter=3)

    story = []

    # =========================================================================
    # PAGE 1: COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 45))
    story.append(Paragraph("MERIDIAN HEALTH", style_cover_title))
    story.append(Paragraph("HOSPITAL MANAGEMENT SYSTEM", style_cover_sub))
    story.append(Spacer(1, 10))
    story.append(Paragraph("PROJECT REPORT", style_cover_report))
    story.append(Spacer(1, 35))

    info_data = [
        [Paragraph("<b>Submitted By</b>", style_body), Paragraph("Sujal mankotia - 12402520", style_body)],
        [Paragraph("<b>Course / Program</b>", style_body), Paragraph("Fundamentals of Data Structures", style_body)],
        [Paragraph("<b>Department</b>", style_body), Paragraph("B.Tech CSE", style_body)],
        [Paragraph("<b>Institution Name</b>", style_body), Paragraph("Lovely Professional University", style_body)],
        [Paragraph("<b>Academic Session</b>", style_body), Paragraph("2024–28", style_body)],
        [Paragraph("<b>Under the Guidance of</b>", style_body), Paragraph("Proff .Ravi kant sahu, Assistant Professor,<br/>Department of Computer Science and Engineering", style_body)],
    ]

    t_info = Table(info_data, colWidths=[175, 335])
    t_info.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor("#D9EBF8")),
        ('BACKGROUND', (1, 0), (1, -1), colors.white),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('PADDING', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#BFDBFE")),
    ]))

    story.append(t_info)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 2: CERTIFICATE & ACKNOWLEDGEMENT
    # =========================================================================
    story.append(Paragraph("CERTIFICATE", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=8))
    
    cert_text = (
        "This is to certify that <b>Sujal mankotia</b> has successfully completed the project titled "
        "“Meridian Health – Hospital Management System” as part of the course “Fundamentals of Data Structures”. "
        "The project demonstrates the application of Data Structures and Algorithms in a web-based healthcare "
        "management environment using HTML, CSS, JavaScript, and Node.js."
    )
    story.append(Paragraph(cert_text, style_body))
    story.append(Spacer(1, 35))

    story.append(Paragraph("ACKNOWLEDGEMENT", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=8))
    
    ack_text = (
        "I would like to express my sincere gratitude to my faculty mentor and the Department of Computer Science and "
        "Engineering for providing guidance and support throughout the development of the Meridian Health Hospital Management System. "
        "I am also thankful to Lovely Professional University for providing the academic environment and resources required to complete this project. "
        "The project helped me understand how Data Structures and Algorithms can be applied to a practical healthcare workflow while "
        "strengthening my skills in web development, JavaScript programming, backend development with Node.js, and software design."
    )
    story.append(Paragraph(ack_text, style_body))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 3: TABLE OF CONTENTS
    # =========================================================================
    story.append(Paragraph("TABLE OF CONTENTS", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=8))

    toc_items = [
        "1. Introduction",
        "1.1 Problem Statement",
        "1.2 Objectives of the Project",
        "1.3 Project Modules",
        "2. Technologies Used",
        "2.1 HTML",
        "2.2 CSS",
        "2.3 JavaScript",
        "2.4 Node.js",
        "2.5 Data Structures & Algorithms",
        "3. Module Description",
        "3.1 Dashboard Module",
        "3.2 Patients Module",
        "3.3 Doctors Module",
        "3.4 Appointments Module",
        "3.5 Billing Module",
        "3.6 User Admin Module",
        "3.7 Settings Module",
        "4. Implementation",
        "4.1 System Workflow",
        "4.2 Data Structures / Algorithms Used",
        "4.3 Queue Implementation",
        "4.4 Searching",
        "4.5 Sorting",
        "5. Screenshots / Output",
        "6. Future Scope",
        "7. Conclusion",
        "8. Learning Outcomes"
    ]

    for item in toc_items:
        story.append(Paragraph(f"• &nbsp; {item}", style_bullet))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 4: 1. INTRODUCTION
    # =========================================================================
    story.append(Paragraph("1. Introduction", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    story.append(Paragraph("1.1 Problem Statement", style_h2))
    p1 = (
        "Healthcare facilities need an organized system to manage patients, doctors, appointments, billing information, "
        "and administrative activities. Manual record keeping can result in duplicate entries, difficulty in locating patient "
        "information, appointment conflicts, delayed billing, and increased workload for hospital staff. The Meridian Health "
        "Hospital Management System is designed as a web-based solution that centralizes these activities through a clear "
        "dashboard and separate functional modules."
    )
    p2 = (
        "The system provides a dashboard for quick monitoring of hospital activity and dedicated modules for patients, doctors, "
        "appointments, billing, user administration, and settings. The web interface is developed using HTML, CSS, and JavaScript, "
        "while Node.js is used for server-side processing and application logic. Data Structures and Algorithms are incorporated into "
        "operational tasks such as appointment queue management, searching records, and sorting displayed information."
    )
    story.append(Paragraph(p1, style_body))
    story.append(Paragraph(p2, style_body))

    story.append(Paragraph("1.2 Objectives of the Project", style_h2))
    objectives = [
        "1. To develop a user-friendly web-based hospital management system.",
        "2. To provide a centralized dashboard for monitoring major hospital activities.",
        "3. To manage patient information efficiently through a dedicated Patients module.",
        "4. To maintain doctor details and availability through the Doctors module.",
        "5. To organize appointment booking and patient scheduling.",
        "6. To manage billing records and provide a clear view of hospital charges.",
        "7. To provide administrative user management and controlled access to system functions.",
        "8. To provide application settings for configuration and system preferences.",
        "9. To apply DSA concepts such as Queue, Linked List, Searching, and Sorting in practical workflows.",
        "10. To use HTML, CSS, JavaScript, and Node.js for the implementation of the web application."
    ]
    for obj in objectives:
        story.append(Paragraph(obj, style_bullet))

    story.append(Spacer(1, 3))
    story.append(Paragraph("1.3 Project Modules", style_h2))
    p_mod = (
        "The supplied Meridian Health dashboard contains seven major functional areas: Dashboard, Patients, Doctors, "
        "Appointments, Billing, User Admin, and Settings. These modules work together to provide a structured hospital management workflow."
    )
    story.append(Paragraph(p_mod, style_body))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 5: MODULE SUMMARY TABLE
    # =========================================================================
    table_data = [
        [Paragraph("<b>Module</b>", style_body), Paragraph("<b>Primary Purpose</b>", style_body), Paragraph("<b>Key Functions</b>", style_body)],
        [Paragraph("Dashboard", style_body), Paragraph("Central overview of hospital activity", style_body), Paragraph("Patient count, doctor count, appointments, bills, recent patients", style_body)],
        [Paragraph("Patients", style_body), Paragraph("Patient record management", style_body), Paragraph("Add, view, search and manage patient information", style_body)],
        [Paragraph("Doctors", style_body), Paragraph("Doctor management", style_body), Paragraph("Doctor details, specialization and availability", style_body)],
        [Paragraph("Appointments", style_body), Paragraph("Appointment scheduling", style_body), Paragraph("Book appointments, assign doctors, manage tokens/status", style_body)],
        [Paragraph("Billing", style_body), Paragraph("Financial record management", style_body), Paragraph("Create and view bills, charges and payment status", style_body)],
        [Paragraph("User Admin", style_body), Paragraph("Administrative access management", style_body), Paragraph("Manage system users, roles and permissions", style_body)],
        [Paragraph("Settings", style_body), Paragraph("System configuration", style_body), Paragraph("Manage application preferences and configuration", style_body)],
    ]

    t_modules = Table(table_data, colWidths=[110, 170, 230])
    t_modules.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#D9EBF8")),
        ('TEXTCOLOR', (0, 0), (-1, 0), DARK_TEXT),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('PADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(t_modules)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 6: 2. TECHNOLOGIES USED
    # =========================================================================
    story.append(Paragraph("2. Technologies Used", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    tech_overview = [
        "<b>HTML</b> – Used to structure the web pages, forms, navigation elements, tables, dashboard cards, and module interfaces.",
        "<b>CSS</b> – Used to create the visual design, responsive layouts, sidebar navigation, cards, buttons, spacing, typography, and overall hospital dashboard appearance.",
        "<b>JavaScript</b> – Used for client-side interaction, form handling, validation, dynamic UI updates, searching, sorting, appointment operations, and integration with backed APIs.",
        "<b>Node.js</b> – Used as the server-side runtime for handling requests, application logic, API endpoints, and communication between the frontend and the system's data layer.",
        "<b>Data Structures & Algorithms</b> – Queue/FIFO supports appointment handling; LinkedList can represent queue nodes; searching supports quick record retrieval; sorting organizes records for display.",
        "<b>Git & GitHub</b> – Can be used for version control, source-code backup, collaboration, and project tracking."
    ]
    for t_item in tech_overview:
        story.append(Paragraph(f"• &nbsp; {t_item}", style_bullet))

    story.append(Spacer(1, 3))
    story.append(Paragraph("2.1 HTML", style_h2))
    story.append(Paragraph("HTML provides the structural foundation of the system. The dashboard, sidebar navigation, patient forms, doctor forms, appointment tables, billing sections, user administration pages, and settings pages are represented through semantic HTML elements.", style_body))

    story.append(Paragraph("2.2 CSS", style_h2))
    story.append(Paragraph("CSS is responsible for the visual presentation of the application. The supplied Meridian Health dashboard demonstrates a dark sidebar, highlighted navigation item, white content cards, rounded corners, spacing, typography, and responsive layout principles.", style_body))

    story.append(Paragraph("2.3 JavaScript", style_h2))
    story.append(Paragraph("JavaScript provides dynamic behavior such as opening modules, validating form data, updating dashboard counts, filtering records, sorting tables, generating appointment tokens, and communicating with the Node.js backend.", style_body))

    story.append(Paragraph("2.4 Node.js", style_h2))
    story.append(Paragraph("Node.js provides the backend environment for processing HTTP requests, implementing application logic, handling data operations, and exposing services required by the frontend.", style_body))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 7: 2.5 DSA & 3. MODULE DESCRIPTION (3.1 & 3.2)
    # =========================================================================
    story.append(Paragraph("2.5 Data Structures & Algorithms", style_h2))
    story.append(Paragraph("The project demonstrates DSA concepts in a real-world context. Appointment tokens can be handled using a Queue following FIFO order. Searching can be used to locate patients or doctors, while sorting can organize records such as appointments, bills, or patient lists.", style_body))
    story.append(Spacer(1, 3))

    story.append(Paragraph("3. Module Description", ParagraphStyle('Sub3Title', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12.5, leading=15, textColor=DARK_TEXT, spaceAfter=3)))

    story.append(Paragraph("3.1 Dashboard Module", style_h2))
    story.append(Paragraph("The Dashboard is the central overview of the Meridian Health system. The supplied screenshot shows summary cards for Total Patients, Active Doctors, Appointments, and Total Bills. It also contains a Recent Patients section with fields such as Patient ID, Name, Age, Condition/Disease, and Status. A prominent Add Patient button allows quick registration.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["View total patient count", "View active doctor count", "View appointment count", "View total bill count", "Display recent patient records", "Quick access to add a patient"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 2 in Section 5]</i>", style_caption))

    story.append(Spacer(1, 4))
    story.append(Paragraph("3.2 Patients Module", style_h2))
    story.append(Paragraph("The Patients module is responsible for maintaining patient information. It provides a structured place to register and manage patient records so that hospital staff can retrieve information without relying on paper-based files.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Add new patients", "View patient records", "Search patient information", "Update patient details", "Maintain patient status and condition information"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 3 in Section 5]</i>", style_caption))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 8: 3.3 DOCTORS, 3.4 APPOINTMENTS, 3.5 BILLING
    # =========================================================================
    story.append(Paragraph("3.3 Doctors Module", style_h2))
    story.append(Paragraph("The Doctors module manages the doctors working in the hospital. Doctor records can include name, specialization, availability, and other relevant professional information. This information is used when assigning doctors to appointments.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Add doctor records", "View doctor information", "Manage specialization", "Maintain availability/status", "Use doctor records during appointment booking"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 4 in Section 5]</i>", style_caption))

    story.append(Spacer(1, 6))
    story.append(Paragraph("3.4 Appointments Module", style_h2))
    story.append(Paragraph("The Appointments module manages the scheduling workflow between patients and doctors. Appointment information can be recorded with patient details, assigned doctor, date/time, and appointment status. A queue-based approach can be used to manage consultation tokens in FIFO order.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Book appointments", "Assign doctors", "Generate/manage appointment tokens", "View appointment status", "Search and organize appointments"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 5 in Section 5]</i>", style_caption))

    story.append(Spacer(1, 6))
    story.append(Paragraph("3.5 Billing Module", style_h2))
    story.append(Paragraph("The Billing module is responsible for maintaining financial information associated with hospital services. It provides a structured view of bills and helps staff manage charges and payment-related records.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Create bills", "View billing records", "Maintain bill amount", "Track payment status", "Associate bills with patient records"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 6 in Section 5]</i>", style_caption))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 9: 3.6 USER ADMIN & 3.7 SETTINGS
    # =========================================================================
    story.append(Paragraph("3.6 User Admin Module", style_h2))
    story.append(Paragraph("The User Admin module provides administrative control over users who can access the hospital management system. It can be used to create, update, or deactivate accounts and to assign appropriate roles.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Manage application users", "Maintain user accounts", "Assign roles", "Control access to administrative functions", "Deactivate or update users"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 7 in Section 5]</i>", style_caption))

    story.append(Spacer(1, 10))
    story.append(Paragraph("3.7 Settings Module", style_h2))
    story.append(Paragraph("The Settings module provides configuration options for the application. It can be used to maintain system preferences and other configurable values required for smooth operation.", style_body))
    story.append(Paragraph("Functions:", style_body))
    for f in ["Manage application preferences", "Configure system options", "Maintain interface settings", "Manage configurable values"]:
        story.append(Paragraph(f"• &nbsp; {f}", style_bullet))

    story.append(Paragraph("<i>Screenshot Placeholder: [See Figure 8 in Section 5]</i>", style_caption))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 10: 4. IMPLEMENTATION
    # =========================================================================
    story.append(Paragraph("4. Implementation", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    story.append(Paragraph("4.1 System Workflow", style_h2))
    workflow_steps = [
        "1. User opens the Meridian Health web application.",
        "2. User authenticates through the available login/access mechanism.",
        "3. After authentication, the Dashboard provides a summary of current hospital activity.",
        "4. Users select Patients, Doctors, Appointments, Billing, User Admin, or Settings from the sidebar.",
        "5. Patient and doctor information is entered and retrieved through the relevant module.",
        "6. Appointments are created by associating patients with doctors and scheduling details.",
        "7. Appointment tokens can be managed through a FIFO Queue.",
        "8. Searching is used to locate required records.",
        "9. Sorting is used to organize records for clearer display.",
        "10. Node.js processes backend requests and application logic while HTML, CSS, and JavaScript provide the user interface."
    ]
    for step in workflow_steps:
        story.append(Paragraph(step, style_bullet))

    story.append(Spacer(1, 5))
    story.append(Paragraph("4.2 Data Structures / Algorithms Used", style_h2))
    dsa_items = [
        "<b>Queue (FIFO)</b> – Appointments can be maintained in First-In-First-Out order so that patients are handled according to their queue position.",
        "<b>LinkedList</b> – A linked-list representation can be used as a queue implementation where each node stores a token or appointment reference and a link to the next node.",
        "<b>Searching</b> – Searching techniques help locate patients, doctors, appointments, or bills using identifiers and other fields.",
        "<b>Sorting</b> – Sorting organizes records by date, token number, name, amount, or status, depending on the module.",
        "<b>Traversal</b> – Traversal is used to iterate through collections of records and display them in tables or dashboard components."
    ]
    for item in dsa_items:
        story.append(Paragraph(f"• &nbsp; {item}", style_bullet))

    story.append(Spacer(1, 5))
    story.append(Paragraph("4.3 Queue Implementation (JavaScript)", style_h2))

    code_snippet1 = (
        "class PatientQueue {<br/>"
        "&nbsp;&nbsp;constructor() {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;this.queue = [];<br/>"
        "&nbsp;&nbsp;}<br/>"
        "&nbsp;&nbsp;addPatient(appointment) {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;this.queue.push(appointment);<br/>"
        "&nbsp;&nbsp;}<br/>"
        "&nbsp;&nbsp;callNextPatient() {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;if (this.queue.length === 0) return null;<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return this.queue.shift();<br/>"
        "&nbsp;&nbsp;}"
    )
    t_code1 = Table([[Paragraph(code_snippet1, style_code)]], colWidths=[510])
    t_code1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODE_BG),
        ('BOX', (0, 0), (-1, -1), 0.5, CODE_BORDER),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_code1)
    story.append(PageBreak())

    # =========================================================================
    # PAGE 11: 4.3 QUEUE (cont.), 4.4 SEARCHING, 4.5 SORTING
    # =========================================================================
    code_snippet1_cont = (
        "&nbsp;&nbsp;peekNextPatient() {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;if (this.queue.length === 0) return null;<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return this.queue[0];<br/>"
        "&nbsp;&nbsp;}<br/>"
        "&nbsp;&nbsp;getQueueSize() {<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;return this.queue.length;<br/>"
        "&nbsp;&nbsp;}<br/>"
        "}"
    )
    t_code1_cont = Table([[Paragraph(code_snippet1_cont, style_code)]], colWidths=[510])
    t_code1_cont.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODE_BG),
        ('BOX', (0, 0), (-1, -1), 0.5, CODE_BORDER),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_code1_cont)
    story.append(Spacer(1, 3))
    story.append(Paragraph("The queue follows FIFO behavior: the first appointment added is the first appointment removed when the doctor calls the next patient.", style_body))

    story.append(Spacer(1, 8))
    story.append(Paragraph("4.4 Searching", style_h2))
    code_snippet2 = (
        "function searchPatient(patients, keyword) {<br/>"
        "&nbsp;&nbsp;return patients.filter(patient =><br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;patient.name.toLowerCase().includes(keyword.toLowerCase()) ||<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;patient.patientId.toLowerCase() === keyword.toLowerCase()<br/>"
        "&nbsp;&nbsp;);<br/>"
        "}"
    )
    t_code2 = Table([[Paragraph(code_snippet2, style_code)]], colWidths=[510])
    t_code2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODE_BG),
        ('BOX', (0, 0), (-1, -1), 0.5, CODE_BORDER),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_code2)
    story.append(Spacer(1, 3))
    story.append(Paragraph("Searching reduces the effort required to locate a specific patient record from the available collection.", style_body))

    story.append(Spacer(1, 8))
    story.append(Paragraph("4.5 Sorting", style_h2))
    code_snippet3 = (
        "appointments.sort((a, b) =><br/>"
        "&nbsp;&nbsp;new Date(a.date) - new Date(b.date)<br/>"
        ");"
    )
    t_code3 = Table([[Paragraph(code_snippet3, style_code)]], colWidths=[510])
    t_code3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), CODE_BG),
        ('BOX', (0, 0), (-1, -1), 0.5, CODE_BORDER),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_code3)
    story.append(Spacer(1, 3))
    story.append(Paragraph("Sorting can arrange appointments chronologically so that upcoming or recent records are easier to identify.", style_body))
    story.append(PageBreak())

    # =========================================================================
    # PAGE 12: 5. SCREENSHOTS / OUTPUT (Figures 1, 7)
    # =========================================================================
    story.append(Paragraph("5. Screenshots / Output", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))
    story.append(Paragraph("The following spaces are reserved for project screenshots. Replace each placeholder with the corresponding screenshot from the implemented system.", style_body))
    story.append(Spacer(1, 4))

    fig_page12 = [
        ("Figure 1: Login / Authentication Screen", "pdf_images/fig1_login.png"),
        ("Figure 7: User Admin Module", "pdf_images/fig7_user_admin.png"),
    ]

    for title, img_path in fig_page12:
        if os.path.exists(img_path):
            story.append(Paragraph(f"<b>{title}</b>", style_h2))
            story.append(Image(img_path, width=460, height=210))
            story.append(Paragraph(f"Caption: {title}.", style_caption))
            story.append(Spacer(1, 6))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 13: 5. SCREENSHOTS (Figure 8) & 6. FUTURE SCOPE
    # =========================================================================
    if os.path.exists("pdf_images/fig8_settings.png"):
        story.append(Paragraph("<b>Figure 8: Settings Module</b>", style_h2))
        story.append(Image("pdf_images/fig8_settings.png", width=460, height=210))
        story.append(Paragraph("Caption: Figure 8: Settings Module.", style_caption))
        story.append(Spacer(1, 10))

    story.append(Paragraph("6. Future Scope", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    future_scope = [
        "1. Online patient portal for remote appointment booking and appointment status tracking.",
        "2. Priority Queue for emergency patients so critical cases can be handled before routine appointments.",
        "3. Automated appointment reminders through email or SMS integrations.",
        "4. Advanced search and filtering across patients, doctors, appointments, and billing records.",
        "5. Role-based access control with stronger authentication and audit logs.",
        "6. Analytics dashboards for patient trends, doctor workload, appointment volume, and billing summaries.",
        "7. Cloud deployment so authorized hospital staff can access the system from different locations.",
        "8. Mobile-friendly or dedicated mobile interfaces for patients and hospital staff."
    ]
    for item in future_scope:
        story.append(Paragraph(item, style_bullet))

    story.append(PageBreak())

    # =========================================================================
    # PAGE 14: 7. CONCLUSION, 8. LEARNING OUTCOMES, REFERENCES
    # =========================================================================
    story.append(Paragraph("7. Conclusion", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    conclusion_p1 = (
        "The Meridian Health Hospital Management System provides a structured web-based solution for organizing important hospital operations. "
        "The project is divided into Dashboard, Patients, Doctors, Appointments, Billing, User Admin, and Settings modules, allowing hospital activities "
        "to be handled through a centralized interface."
    )
    conclusion_p2 = (
        "HTML and CSS provide the structure and visual design of the application, JavaScript manages interactive client-side behavior and DSA-based operations, "
        "and Node.js provides the backend runtime and application logic. The project also demonstrates the practical use of Queue, LinkedList, Searching, Sorting, "
        "and Traversal concepts in a healthcare workflow."
    )
    story.append(Paragraph(conclusion_p1, style_body))
    story.append(Paragraph(conclusion_p2, style_body))

    story.append(Spacer(1, 8))
    story.append(Paragraph("8. Learning Outcomes", style_h1))
    story.append(HRFlowable(width="100%", thickness=1.5, color=PRIMARY_BLUE, spaceBefore=2, spaceAfter=6))

    outcomes = [
        "Learned how to design a complete web-based management application.",
        "Improved understanding of HTML page structure and form design.",
        "Learned to create responsive and user-friendly interfaces using CSS.",
        "Strengthened JavaScript programming and DOM/event-handling concepts.",
        "Learned the role of Node.js in backend application development.",
        "Understood how Queue and FIFO principles can model appointment handling.",
        "Practiced searching and sorting techniques on real-world records.",
        "Improved understanding of CRUD-style application workflows.",
        "Developed skills in modular software design, debugging, and problem solving.",
        "Understood how DSA concepts can be applied to practical healthcare management."
    ]
    for outcome in outcomes:
        story.append(Paragraph(f"• &nbsp; {outcome}", style_bullet))

    story.append(Spacer(1, 10))
    story.append(Paragraph("References / Project Resources", style_h2))
    ref_link = "• &nbsp; Project source code and screenshots: <u><font color='#0F6FDE'>https://github.com/Sujal-mankotia/hospital-managment-system</font></u>"
    ref_doc = "• &nbsp; HTML, CSS, JavaScript and Node.js documentation used during development."
    story.append(Paragraph(ref_link, style_body))
    story.append(Paragraph(ref_doc, style_body))

    # Build document
    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF successfully generated: {filename}")

if __name__ == '__main__':
    build_pdf()
