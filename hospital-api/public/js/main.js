// State Management
let currentUser = null;
let currentView = 'dashboard';

// DOM Content Loaded Initializer
document.addEventListener('DOMContentLoaded', () => {
  initApp();
});

function initApp() {
  setupEventListeners();
  checkAuth();
}

function showToast(message, type = 'success') {
  const container = document.getElementById('toast-container');
  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.innerHTML = `<span>${message}</span><button onclick="this.parentElement.remove()" style="background:none;border:none;cursor:pointer;font-size:1rem;">✕</button>`;
  container.appendChild(toast);
  setTimeout(() => {
    if (toast.parentElement) toast.remove();
  }, 4000);
}

function checkAuth() {
  const token = API.getToken();
  const savedUser = API.getUser();

  if (token && savedUser) {
    currentUser = savedUser;
    renderUserUI();
    showMainView();
  } else {
    showAuthView();
  }
}

function showAuthView() {
  document.getElementById('auth-view').style.display = 'flex';
  document.getElementById('main-view').style.display = 'none';
}

function showMainView() {
  document.getElementById('auth-view').style.display = 'none';
  document.getElementById('main-view').style.display = 'flex';
  switchView('dashboard');
}

function renderUserUI() {
  if (!currentUser) return;
  document.getElementById('user-display-name').textContent = currentUser.name || 'User';
  document.getElementById('user-display-role').textContent = currentUser.role || 'Staff';
  document.getElementById('user-avatar').textContent = (currentUser.name || 'U').charAt(0).toUpperCase();

  // Show/Hide Admin Nav Item
  const adminElements = document.querySelectorAll('.admin-only');
  adminElements.forEach(el => {
    el.style.display = (currentUser.role === 'admin') ? 'flex' : 'none';
  });
}

function setupEventListeners() {
  // Login form submit
  document.getElementById('login-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    const errorEl = document.getElementById('login-error');

    errorEl.style.display = 'none';

    try {
      const res = await API.login({ email, password });
      API.setToken(res.token);
      API.setUser(res.user);
      currentUser = res.user;
      renderUserUI();
      showMainView();
      showToast('Logged in successfully!');
    } catch (err) {
      errorEl.textContent = err.message || 'Login failed';
      errorEl.style.display = 'block';
    }
  });

  // Logout button
  document.getElementById('logout-btn').addEventListener('click', () => {
    API.logout();
    currentUser = null;
    showAuthView();
    showToast('Logged out successfully.');
  });

  // Navigation Links
  const navItems = document.querySelectorAll('.nav-item');
  navItems.forEach(item => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const target = item.getAttribute('data-target');
      navItems.forEach(n => n.classList.remove('active'));
      item.classList.add('active');
      switchView(target);
    });
  });

  // Form Submissions
  setupFormHandlers();
}

function switchView(viewName) {
  currentView = viewName;
  const views = document.querySelectorAll('.page-view');
  views.forEach(v => v.style.display = 'none');

  const targetView = document.getElementById(`view-${viewName}`);
  if (targetView) {
    targetView.style.display = 'block';
    document.getElementById('current-page-title').textContent = viewName.charAt(0).toUpperCase() + viewName.slice(1);
  }

  // Load Data for View
  if (viewName === 'dashboard') loadDashboardData();
  if (viewName === 'patients') loadPatientsData();
  if (viewName === 'doctors') loadDoctorsData();
  if (viewName === 'appointments') loadAppointmentsData();
  if (viewName === 'billing') loadBillingData();
  if (viewName === 'users') loadUsersData();
}

// Data Fetchers & Renderers
async function loadDashboardData() {
  try {
    const [patientsData, doctorsData, apptsData, billsData] = await Promise.all([
      API.getPatients().catch(() => ({ items: [] })),
      API.getDoctors().catch(() => ({ items: [] })),
      API.getAppointments().catch(() => ({ items: [] })),
      API.getBills().catch(() => ({ bills: [] }))
    ]);

    const patients = patientsData.items || [];
    const doctors = doctorsData.items || [];
    const appts = apptsData.items || [];
    const bills = billsData.bills || [];

    document.getElementById('stat-patients').textContent = patients.length;
    document.getElementById('stat-doctors').textContent = doctors.length;
    document.getElementById('stat-appointments').textContent = appts.length;
    document.getElementById('stat-bills').textContent = bills.length;

    renderRecentPatientsTable(patients.slice(0, 5));
  } catch (err) {
    console.error('Error loading dashboard stats:', err);
  }
}

function renderRecentPatientsTable(patients) {
  const tbody = document.getElementById('dashboard-patients-list');
  if (patients.length === 0) {
    tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; color: var(--text-muted);">No patients recorded yet.</td></tr>';
    return;
  }

  tbody.innerHTML = patients.map(p => `
    <tr>
      <td><strong>${p.id || p._id || 'PAT-1'}</strong></td>
      <td>${p.name}</td>
      <td>${p.age || '-'}</td>
      <td>${p.disease || p.condition || 'General'}</td>
      <td><span class="badge badge-${getBadgeTone(p.status)}">${p.status || 'Admitted'}</span></td>
    </tr>
  `).join('');
}

async function loadPatientsData() {
  const tbody = document.getElementById('patients-table-body');
  try {
    const res = await API.getPatients();
    const patients = res.items || [];

    if (patients.length === 0) {
      tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color: var(--text-muted);">No patients found.</td></tr>';
      return;
    }

    tbody.innerHTML = patients.map(p => `
      <tr>
        <td><strong>${p.id || 'P-' + p._id.slice(-4)}</strong></td>
        <td>${p.name}</td>
        <td>${p.age || '-'}</td>
        <td>${p.gender || 'Other'}</td>
        <td>${p.phone || '-'}</td>
        <td>${p.disease || p.condition || 'Checkup'}</td>
        <td><span class="badge badge-${getBadgeTone(p.status)}">${p.status || 'Admitted'}</span></td>
      </tr>
    `).join('');
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="7" style="text-align:center; color: var(--danger);">Failed to load patients.</td></tr>`;
  }
}

async function loadDoctorsData() {
  const container = document.getElementById('doctors-grid-container');
  try {
    const res = await API.getDoctors();
    const doctors = res.items || [];

    if (doctors.length === 0) {
      container.innerHTML = '<p style="grid-column: 1/-1; text-align: center; color: var(--text-muted); padding: 2rem;">No doctors registered yet.</p>';
      return;
    }

    container.innerHTML = doctors.map(d => `
      <div class="doctor-card">
        <div class="doctor-avatar">${(d.name || 'D').charAt(0)}</div>
        <div class="doctor-name">${d.name}</div>
        <div class="doctor-dept">${d.department || 'General Medicine'}</div>
        <div style="margin-bottom: 0.5rem;"><span class="badge badge-success">${d.availability || 'Available'}</span></div>
        <div style="font-size: 0.8rem; color: var(--text-muted);">${d.qualification || 'Medical Specialist'}</div>
      </div>
    `).join('');
  } catch (err) {
    container.innerHTML = `<p style="grid-column: 1/-1; text-align: center; color: var(--danger);">Failed to load doctors list.</p>`;
  }
}

async function loadAppointmentsData() {
  const tbody = document.getElementById('appointments-table-body');
  try {
    const res = await API.getAppointments();
    const appointments = res.items || [];

    if (appointments.length === 0) {
      tbody.innerHTML = '<tr><td colspan="7" style="text-align:center; color: var(--text-muted);">No appointments booked yet.</td></tr>';
      return;
    }

    tbody.innerHTML = appointments.map(a => `
      <tr>
        <td><strong>${a.id || 'APT-' + (a._id ? a._id.slice(-4) : '1')}</strong></td>
        <td>${a.patient || a.patientName || 'Patient'}</td>
        <td>${a.doctor || 'Doctor'}</td>
        <td>${a.department || 'General'}</td>
        <td>${a.date || 'Today'}</td>
        <td>${a.time || '10:00 AM'}</td>
        <td><span class="badge badge-info">${a.status || 'Confirmed'}</span></td>
      </tr>
    `).join('');
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="7" style="text-align:center; color: var(--danger);">Failed to load appointments.</td></tr>`;
  }
}

async function loadBillingData() {
  const tbody = document.getElementById('billing-table-body');
  try {
    const res = await API.getBills();
    const bills = res.bills || [];

    if (bills.length === 0) {
      tbody.innerHTML = '<tr><td colspan="5" style="text-align:center; color: var(--text-muted);">No bills found.</td></tr>';
      return;
    }

    tbody.innerHTML = bills.map(b => `
      <tr>
        <td><strong>${b.billNumber || b._id || 'BILL-1'}</strong></td>
        <td>${b.patientName || (b.patientId ? b.patientId.name : 'Patient')}</td>
        <td>₹${b.totalAmount || b.amount || 0}</td>
        <td>${b.paymentMethod || 'Cash / Card'}</td>
        <td><span class="badge badge-${b.status === 'Paid' ? 'success' : 'warning'}">${b.status || 'Pending'}</span></td>
      </tr>
    `).join('');
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="5" style="text-align:center; color: var(--danger);">Failed to load billing data.</td></tr>`;
  }
}

async function loadUsersData() {
  const tbody = document.getElementById('users-table-body');
  try {
    const res = await API.getUsers();
    const users = res.users || res || [];

    if (users.length === 0) {
      tbody.innerHTML = '<tr><td colspan="4" style="text-align:center; color: var(--text-muted);">No users found.</td></tr>';
      return;
    }

    tbody.innerHTML = users.map(u => `
      <tr>
        <td><strong>USR-${u._id ? u._id.slice(-4) : '1'}</strong></td>
        <td>${u.name}</td>
        <td>${u.email}</td>
        <td><span class="badge badge-info">${u.role}</span></td>
      </tr>
    `).join('');
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="4" style="text-align:center; color: var(--danger);">Failed to load users.</td></tr>`;
  }
}

function getBadgeTone(status = '') {
  const s = status.toLowerCase();
  if (s === 'admitted' || s === 'critical') return 'danger';
  if (s === 'outpatient') return 'info';
  if (s === 'discharged' || s === 'active') return 'success';
  return 'warning';
}

// Modal Helpers
function openModal(id) {
  const modal = document.getElementById(id);
  if (modal) modal.classList.add('active');
}

function closeModal(id) {
  const modal = document.getElementById(id);
  if (modal) modal.classList.remove('active');
}

function setupFormHandlers() {
  // Patient Form
  document.getElementById('patient-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
      name: document.getElementById('patient-name').value,
      age: document.getElementById('patient-age').value,
      gender: document.getElementById('patient-gender').value,
      disease: document.getElementById('patient-disease').value,
      status: document.getElementById('patient-status').value,
    };
    try {
      await API.createPatient(data);
      closeModal('patient-modal');
      showToast('Patient record created successfully!');
      if (currentView === 'patients') loadPatientsData();
      if (currentView === 'dashboard') loadDashboardData();
    } catch (err) {
      showToast(err.message || 'Failed to create patient', 'error');
    }
  });

  // Doctor Form
  document.getElementById('doctor-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
      name: document.getElementById('doctor-name').value,
      department: document.getElementById('doctor-dept').value,
      qualification: document.getElementById('doctor-qual').value,
    };
    try {
      await API.createDoctor(data);
      closeModal('doctor-modal');
      showToast('Doctor record added!');
      if (currentView === 'doctors') loadDoctorsData();
    } catch (err) {
      showToast(err.message || 'Failed to add doctor', 'error');
    }
  });

  // Appointment Form
  document.getElementById('appointment-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
      patient: document.getElementById('appt-patient').value,
      patientName: document.getElementById('appt-patient').value,
      doctor: document.getElementById('appt-doctor').value,
      date: document.getElementById('appt-date').value,
      time: document.getElementById('appt-time').value,
    };
    try {
      await API.createAppointment(data);
      closeModal('appointment-modal');
      showToast('Appointment booked successfully!');
      if (currentView === 'appointments') loadAppointmentsData();
    } catch (err) {
      showToast(err.message || 'Failed to book appointment', 'error');
    }
  });

  // Bill Form
  document.getElementById('bill-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
      patientName: document.getElementById('bill-patient').value,
      totalAmount: Number(document.getElementById('bill-amount').value),
      status: document.getElementById('bill-status').value,
    };
    try {
      await API.createBill(data);
      closeModal('bill-modal');
      showToast('Bill generated!');
      if (currentView === 'billing') loadBillingData();
    } catch (err) {
      showToast(err.message || 'Failed to generate bill', 'error');
    }
  });

  // User Admin Form
  document.getElementById('user-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
      name: document.getElementById('user-name-input').value,
      email: document.getElementById('user-email-input').value,
      password: document.getElementById('user-password-input').value,
      role: document.getElementById('user-role-input').value,
    };
    try {
      await API.createUser(data);
      closeModal('user-modal');
      showToast('User account created!');
      if (currentView === 'users') loadUsersData();
    } catch (err) {
      showToast(err.message || 'Failed to create user', 'error');
    }
  });
}
