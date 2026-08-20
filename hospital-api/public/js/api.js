const API_BASE = '/api';

const API = {
  getToken() {
    return localStorage.getItem('hospital_token');
  },

  setToken(token) {
    if (token) {
      localStorage.setItem('hospital_token', token);
    } else {
      localStorage.removeItem('hospital_token');
    }
  },

  getUser() {
    const userStr = localStorage.getItem('hospital_user');
    try {
      return userStr ? JSON.parse(userStr) : null;
    } catch (e) {
      return null;
    }
  },

  setUser(user) {
    if (user) {
      localStorage.setItem('hospital_user', JSON.stringify(user));
    } else {
      localStorage.removeItem('hospital_user');
    }
  },

  logout() {
    this.setToken(null);
    this.setUser(null);
  },

  async request(endpoint, options = {}) {
    const token = this.getToken();
    const headers = {
      'Content-Type': 'application/json',
      ...(token ? { 'Authorization': `Bearer ${token}` } : {}),
      ...options.headers,
    };

    const config = {
      ...options,
      headers,
    };

    if (options.body && typeof options.body === 'object') {
      config.body = JSON.stringify(options.body);
    }

    try {
      const res = await fetch(`${API_BASE}${endpoint}`, config);
      const data = await res.json().catch(() => ({}));

      if (!res.ok) {
        throw new Error(data.message || data.error || 'API Request failed');
      }

      return data;
    } catch (err) {
      console.error(`API Error (${endpoint}):`, err);
      throw err;
    }
  },

  // Auth
  login(credentials) {
    return this.request('/auth/login', { method: 'POST', body: credentials });
  },

  getMe() {
    return this.request('/auth/me');
  },

  // Patients
  getPatients() {
    return this.request('/patients?limit=1000');
  },

  createPatient(data) {
    return this.request('/patients', { method: 'POST', body: data });
  },

  // Doctors
  getDoctors() {
    return this.request('/doctors?limit=1000');
  },

  createDoctor(data) {
    return this.request('/doctors', { method: 'POST', body: data });
  },

  // Appointments
  getAppointments() {
    return this.request('/appointments?limit=1000');
  },

  createAppointment(data) {
    return this.request('/appointments', { method: 'POST', body: data });
  },

  // Billing
  getBills() {
    return this.request('/bills?limit=1000');
  },

  createBill(data) {
    return this.request('/bills', { method: 'POST', body: data });
  },

  // Users (Admin)
  getUsers() {
    return this.request('/users');
  },

  createUser(data) {
    return this.request('/users', { method: 'POST', body: data });
  }
};
