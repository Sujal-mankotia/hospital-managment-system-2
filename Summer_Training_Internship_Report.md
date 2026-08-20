<div align="center">

# SUMMER TRAINING/INTERNSHIP REPORT
### (Term Aug-Dec 2026)

<br><br><br><br>

**Submitted by**

<br>

**Sujal Mankotia** &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; **Registration Number : 122XXXXX**

<br><br><br><br><br>

### School of Computer Science and Engineering

</div>

<pagebreak/>

---

<div align="center">

## DECLARATION

</div>

I hereby declare that the summer training/internship report entitled **"HOSPITAL MANAGEMENT SYSTEM WITH PRIORITY-BASED PATIENT QUEUING & ROLE-BASED ACCESS CONTROL"** submitted to the **School of Computer Science and Engineering** is an authentic record of my own work carried out during the period of **August 2026 to December 2026**.

This report has not been submitted to any other University or Institution for the award of any degree or diploma.

<br><br>

**Date:** 20-Aug-2026  
**Place:** Punjab, India  

<div align="right">

____________________________  
**Signature of Student**  
**Sujal Mankotia**  
Registration Number: 122XXXXX  

</div>

---

<pagebreak/>

<div align="center">

## BONAFIDE CERTIFICATE

</div>

This is to certify that the Summer Training / Internship Report entitled **"HOSPITAL MANAGEMENT SYSTEM WITH PRIORITY-BASED PATIENT QUEUING & ROLE-BASED ACCESS CONTROL"** is the bonafide work of **Sujal Mankotia (Registration Number: 122XXXXX)**, who carried out the project work under my supervision and guidance during the academic session **Aug-Dec 2026** in partial fulfillment of the requirements for the award of the degree of **Bachelor of Technology in Computer Science and Engineering**.

<br><br><br>

| ____________________________ | ____________________________ |
| :--- | ---: |
| **Head of Department** | **Project Supervisor / Faculty Mentor** |
| School of Computer Science & Engineering | Department of Computer Science & Engineering |

---

<pagebreak/>

<div align="center">

## ACKNOWLEDGEMENT

</div>

I would like to express my deepest gratitude to all those who provided me the opportunity and support to complete this summer training/internship project. First and foremost, I express my sincere appreciation to the **School of Computer Science and Engineering** for providing an excellent academic framework, state-of-the-art laboratory infrastructure, and modern software engineering resources.

I express my heartfelt thanks to my **Project Mentor and Faculty Guide** for their valuable guidance, continuous encouragement, and insightful suggestions throughout the course of this training project. Their profound expertise helped shape the architectural design, security protocols, and algorithmic implementation of the Hospital Management System.

Finally, I extend my sincere appreciation to my family and peers for their unflagging encouragement, constructive feedback, and support during the development and documentation of this project.

---

<pagebreak/>

<div align="center">

## TABLE OF CONTENTS

</div>

| Chapter / Section Title | Page No. |
| :--- | :---: |
| **Declaration** | i |
| **Certificate** | ii |
| **Acknowledgement** | iii |
| **CHAPTER 1: INTRODUCTION OF ORGANIZATION** | **1** |
| &nbsp;&nbsp;&nbsp;&nbsp;1.1 Organizational Overview | 1 |
| &nbsp;&nbsp;&nbsp;&nbsp;1.2 Core Mission and Technical Domain | 1 |
| &nbsp;&nbsp;&nbsp;&nbsp;1.3 Technical Ecosystem and Infrastructure | 2 |
| **CHAPTER 2: SUMMER TRAINING COURSE / INTERNSHIP CONTENT DETAIL** | **3** |
| &nbsp;&nbsp;&nbsp;&nbsp;2.1 Modular Training Curriculum Breakdown | 3 |
| &nbsp;&nbsp;&nbsp;&nbsp;2.2 Full-Stack Web Architecture (React & Node.js) | 4 |
| &nbsp;&nbsp;&nbsp;&nbsp;2.3 RESTful API & Middleware Engineering | 5 |
| &nbsp;&nbsp;&nbsp;&nbsp;2.4 Database Modeling & Mongo Data Structures | 6 |
| &nbsp;&nbsp;&nbsp;&nbsp;2.5 Security, Authentication & Access Control Protocols | 7 |
| &nbsp;&nbsp;&nbsp;&nbsp;2.6 Data Structures & Algorithms (Priority Queues & Heaps) | 8 |
| **CHAPTER 3: SUMMER TRAINING / INTERNSHIP PROJECT DETAIL** | **9** |
| &nbsp;&nbsp;&nbsp;&nbsp;3.1 Problem Statement | 9 |
| &nbsp;&nbsp;&nbsp;&nbsp;3.2 Project Outcomes | 10 |
| &nbsp;&nbsp;&nbsp;&nbsp;3.3 Technologies Used | 11 |
| **CHAPTER 4: SOURCE CODE AND SYSTEM SNAPSHOTS** | **13** |
| &nbsp;&nbsp;&nbsp;&nbsp;4.1 Core Backend Architecture & Database Models | 13 |
| &nbsp;&nbsp;&nbsp;&nbsp;4.2 Security & Access Control Middleware Implementation | 15 |
| &nbsp;&nbsp;&nbsp;&nbsp;4.3 Emergency Priority Queue Algorithm Implementation | 17 |
| &nbsp;&nbsp;&nbsp;&nbsp;4.4 Frontend React Component & State Management Workflows | 19 |
| &nbsp;&nbsp;&nbsp;&nbsp;4.5 System Snapshots and Operational Workflows | 21 |
| **CHAPTER 12: BIBLIOGRAPHY & REFERENCES** | **23** |

---

<pagebreak/>

# CHAPTER 1: INTRODUCTION OF ORGANIZATION

### 1.1 Organizational Overview
The Summer Training / Internship was conducted as an intensive software engineering program focusing on Modern Full-Stack Web Application Engineering, Enterprise System Architecture, and Applied Data Structures & Algorithms. The hosting organization specializes in engineering cloud-native healthtech solutions, scalable enterprise web applications, and automated workflow software for healthcare environments. During this tenure, the engineering team engaged in designing robust client-server architectures, RESTful microservices, and data structure algorithms tailored for clinical workflow optimization.

### 1.2 Core Mission and Technical Domain
The primary mission of the technology team is to digitize healthcare administration workflows, eliminate manual recordkeeping bottlenecks, and ensure zero-latency emergency patient triage. Healthcare organizations handle complex data streams involving emergency room queues, doctor scheduling, electronic health records (EHR), multi-role security boundaries, pharmacy inventory tracking, and billing operations.

The technical domain encompasses JavaScript/TypeScript web engineering, React framework single-page application (SPA) state management, Express.js asynchronous REST APIs, MongoDB Document Database indexing, and algorithmic priority dispatching.

### 1.3 Technical Ecosystem and Infrastructure
The organization maintains a modern DevOps environment equipped with Node.js runtime environments, Git version control, Vite build toolchains, and MongoDB cloud/local database instances. Quality assurance guidelines emphasize strict test-driven development, secure coding practices (OWASP Top 10 compliance for web security), and modular code decoupling.

---

<pagebreak/>

# CHAPTER 2: SUMMER TRAINING COURSE / INTERNSHIP CONTENT DETAIL

### 2.1 Modular Training Curriculum Breakdown
The internship program followed a structured, multi-phase curriculum spanning foundational concepts to advanced full-stack deployment. The primary focus areas were divided into four core engineering modules:

<div align="center">

**Table 1: Summer Training Curriculum & Technical Modules**

| Module / Phase | Key Learning Topics Covered | Practical Deliverables & Evaluation |
| :--- | :--- | :--- |
| **Phase I: Advanced JavaScript & React** | ES6+ Syntax, Async/Await, React Hooks (`useState`, `useEffect`, `useContext`), SPA Routing, Component Architecture | Dynamic Dashboard Interfaces, Responsive Forms |
| **Phase II: Node.js & Express REST APIs** | Event Loop, Express Middleware, REST Architecture, Route Handlers, Error Handling, Controller Patterns | CRUD Microservices for User & Patient Management |
| **Phase III: MongoDB Schema & Security** | NoSQL Modeling, Mongoose Schemas, BCRYPT Password Hashing, JWT Authentication, RBAC Middlewares | Secure User Auth System with 5 Authorization Roles |
| **Phase IV: Data Structures & Algorithms** | Priority Queues, Binary Heaps, Time/Space Complexity ($\mathcal{O}(\log n)$), Emergency Queue Dispatch | Algorithmic Emergency Patient Priority System |

</div>

<br>

### 2.2 Full-Stack Web Architecture (React & Node.js)
During the training, client-side rendering mechanisms were mastered using React 18 and Vite. The architecture separates UI view logic from state management using custom React Contexts (`AuthContext`) and modular API service layers (`authApi.js`). On the server side, Node.js asynchronous non-blocking I/O event loop model was leveraged to construct an Express API server capable of handling concurrent requests efficiently.

### 2.3 RESTful API & Middleware Engineering
Students designed RESTful endpoints adhering to HTTP verb standards (`GET`, `POST`, `PUT`, `DELETE`). Middleware chaining was mastered for task isolation: CORS handling, JSON body parsing, request logging, JWT token validation, and multi-tier role authorization.

### 2.4 Database Modeling & Mongo Data Structures
Data persistence training covered MongoDB document database design. Mongoose Object Data Modeling (ODM) was used to enforce strict schemas, field validation rules, index optimizations, and relational references (e.g., linking Patient ObjectId references to Doctor, Appointment, and Billing collections).

### 2.5 Security, Authentication & Access Control Protocols
Cryptographic security techniques were implemented: Salted password hashing via bcrypt (10 rounds), stateless bearer token verification with JSON Web Tokens (JWT), and granular Role-Based Access Control (RBAC). Roles were defined for Admin, Doctor, Receptionist, Pharmacist, and Patient.

### 2.6 Data Structures & Algorithms (Priority Queues & Heaps)
To bridge theoretical Computer Science algorithms with practical software engineering, a specialized Data Structure module focused on Priority Queues and Heap sorting algorithms. In healthcare systems, FIFO (First-In, First-Out) queuing fails during critical emergencies. A priority queue data structure was engineered where patients are sorted dynamically based on triage urgency scores (1 to 5).

---

<pagebreak/>

# CHAPTER 3: SUMMER TRAINING / INTERNSHIP PROJECT DETAIL

### 3.1 Problem Statement
Modern hospital administration faces severe operational inefficiencies due to fragmented legacy tools, paper-based queue management, and uncoordinated departmental communication. Key challenges identified include:
1. **Unprioritized Patient Queues**: Critical emergency cases are often delayed due to rigid FIFO appointment scheduling.
2. **Unauthorized Data Access & Security Vulnerabilities**: Lack of strict role segregation allows unauthorized personnel to access sensitive patient health records.
3. **Manual Billing Errors & Financial Leakage**: Manual invoice compilation leads to discrepancies between pharmacy orders, lab reports, and billing desks.
4. **Fragmented User Workflows**: Lack of an integrated digital platform connecting Doctors, Pharmacists, Receptionists, and Administrators.

### 3.2 Project Outcomes
To solve these challenges, the **Hospital Management System with Priority Queuing & RBAC** was developed. The project successfully delivered the following tangible outcomes:
- **Algorithmic Emergency Dispatch**: Built a custom in-memory Priority Queue module (`PriorityQueue.js`) ensuring emergency patients receive immediate physician allocation.
- **Multi-Role RBAC Security**: Implemented 5 distinct access roles (Admin, Doctor, Receptionist, Pharmacist, Patient) guarded by JWT bearer tokens and Express role middleware.
- **Unified EHR & Patient Tracking**: Centralized patient registration, medical records history, appointment scheduling, and diagnosis logs.
- **Integrated Billing & Pharmacy Module**: Automated calculation of consultation fees, medicine costs, and lab reports with automated receipt generation.

### 3.3 Technologies Used
The system was engineered using a modern JavaScript/MERN stack architecture. Table 2 summarizes the tech stack components, their technical roles, and operational specifications.

<div align="center">

**Table 2: Technology Stack Specifications & Architectural Roles**

| Layer / Domain | Technology / Framework | Implementation Purpose & Functionality |
| :--- | :--- | :--- |
| **Frontend UI Framework** | React 18 + Vite | Single Page Application (SPA) rendering, interactive dashboards, dynamic forms |
| **Backend Runtime** | Node.js (v18+) + Express.js | Asynchronous RESTful API services, HTTP route controllers, middleware pipeline |
| **Database Engine** | MongoDB + Mongoose ODM | Document persistence, schema validation, index-optimized patient/billing queries |
| **Authentication & Security** | JWT + BCRYPT.js | Stateless bearer token validation, password salting & hashing (10 rounds) |
| **Algorithmic Engine** | JavaScript ES6 PriorityQueue | In-memory max-priority queue sort based on patient emergency triage status |

</div>

---

<pagebreak/>

# CHAPTER 4: SOURCE CODE AND SYSTEM SNAPSHOTS

### 4.1 Core Backend Architecture & Database Models
The backend is structured into modular components: Models, Controllers, Routes, Middlewares, and DSA modules. Below is the exact code snippet for `hospital-api/models/User.js` illustrating schema definitions and pre-save password hashing:

```javascript
// hospital-api/models/User.js
import mongoose from 'mongoose';
import bcrypt from 'bcryptjs';

const userSchema = new mongoose.Schema({
  name: { type: String, required: true },
  email: { type: String, required: true, unique: true },
  password: { type: String, required: true },
  role: {
    type: String,
    enum: ['admin', 'doctor', 'receptionist', 'pharmacist', 'patient'],
    default: 'patient'
  }
}, { timestamps: true });

userSchema.pre('save', async function (next) {
  if (!this.isModified('password')) return next();
  const salt = await bcrypt.genSalt(10);
  this.password = await bcrypt.hash(this.password, salt);
  next();
});

userSchema.methods.matchPassword = async function (enteredPassword) {
  return await bcrypt.compare(enteredPassword, this.password);
};

export default mongoose.model('User', userSchema);
```

### 4.2 Security & Access Control Middleware Implementation
Role-Based Access Control (RBAC) ensures only authorized roles can invoke protected endpoints. The middleware snippet from `hospital-api/middleware/roleMiddleware.js` demonstrates role verification:

```javascript
// hospital-api/middleware/roleMiddleware.js
export const authorizeRoles = (...allowedRoles) => {
  return (req, res, next) => {
    if (!req.user || !allowedRoles.includes(req.user.role)) {
      return res.status(403).json({
        message: `Access denied. Role '${req.user?.role}' is not authorized.`
      });
    }
    next();
  };
};
```

### 4.3 Emergency Priority Queue Algorithm Implementation
The DSA priority queue implementation (`hospital-api/dsa/PriorityQueue.js`) manages patient urgency. Higher priority numbers (e.g. Priority 5 for cardiac arrest) are sorted to the front of the queue automatically:

```javascript
// hospital-api/dsa/PriorityQueue.js
export default class PriorityQueue {
  constructor() {
    this.items = [];
  }

  enqueue(patient) {
    this.items.push(patient);
    // Sort descending by priority score (higher numerical score = higher emergency priority)
    this.items.sort((a, b) => b.priority - a.priority);
  }

  dequeue() {
    return this.items.shift();
  }

  remove(id) {
    const index = this.items.findIndex(item => item.id === id);
    if (index !== -1) {
      return this.items.splice(index, 1)[0];
    }
    return null;
  }

  peek() {
    return this.items[0];
  }

  values() {
    return this.items;
  }
}
```

### 4.4 System Snapshots and Operational Workflows
The system architecture and operational data flow are illustrated below:

```mermaid
graph TD
    A[React Client Application] -->|HTTP Request + JWT Token| B[Express API Router]
    B --> C{Auth & RBAC Middleware}
    C -->|Unauthorized| D[401/403 Error Response]
    C -->|Authorized| E[Route Controller]
    E --> F[Mongoose Schema Models]
    F --> G[(MongoDB Document DB)]
    E --> H[Priority Queue DSA Engine]
    H -->|Emergency Sort| I[Prioritized Doctor Dispatch Queue]
```

<div align="center">

**Figure 1: Hospital Management System Architectural Flow & Component Interaction**

</div>

---

<pagebreak/>

# CHAPTER 12: BIBLIOGRAPHY & REFERENCES

1. React Documentation Team, "React 18 Architecture and Hooks Reference Guide," Meta Open Source, 2024. [Online]. Available: https://react.dev
2. Node.js Foundation, "Node.js v18.x API Documentation: Asynchronous Event Loop & HTTP Services," OpenJS Foundation, 2024. [Online]. Available: https://nodejs.org/docs
3. Express.js Project, "Express Web Application Framework Routing and Middleware Specification," OpenJS Foundation, 2024. [Online]. Available: https://expressjs.com
4. MongoDB Inc., "MongoDB Manual: Document Schema Design, Indexing Strategies, and Aggregation Pipeline," MongoDB Documentation, 2024. [Online]. Available: https://docs.mongodb.com
5. T. H. Cormen, C. E. Leiserson, R. L. Rivest, and C. Stein, "Introduction to Algorithms (4th Edition): Priority Queues and Binary Heaps," MIT Press, 2022.
6. IETF Security Group, "RFC 7519: JSON Web Token (JWT) Architecture and Security Guidelines," Internet Engineering Task Force, 2015. [Online]. Available: https://tools.ietf.org/html/rfc7519
7. OWASP Foundation, "OWASP Top 10 Web Application Security Risks: Authentication & Role-Based Access Controls," OWASP Project, 2023.

