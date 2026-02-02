

// ========================
// Config
// ========================
console.log("app.js loaded");
const apiBase = "http://127.0.0.1:8000/api";

// ========================
// Auth token helpers
// ========================
function getAccessToken() {
  return localStorage.getItem("accessToken");
}

function getRefreshToken() {
  return localStorage.getItem("refreshToken");
}

function setAccessToken(token) {
  localStorage.setItem("accessToken", token);
}

function logout() {
  localStorage.removeItem("accessToken");
  localStorage.removeItem("refreshToken");
  window.location.href = "login.html"; // redirect to login page
}

// ========================
// Refresh access token
// ========================
async function refreshAccessToken() {
  const refreshToken = getRefreshToken();
  if (!refreshToken) return null;

  try {
    const res = await fetch(`${apiBase}/token/refresh/`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ refresh: refreshToken })
    });

    const data = await res.json();
    if (res.ok) {
      setAccessToken(data.access);
      return data.access;
    } else {
      logout();
      return null;
    }
  } catch (err) {
    console.error("Refresh token error:", err);
    logout();
    return null;
  }
}

// ========================
// Fetch wrapper with auto-refresh
// ========================
function getAccessToken() {
  return localStorage.getItem("access_token");
}

async function fetchWithAuth(url, options = {}) {
  let token = getAccessToken();
  options.headers = options.headers || {};
  options.headers["Authorization"] = `Bearer ${token}`;
  let res = await fetch(url, options);

  if (res.status === 401) {
    alert("Session expired. Please login again.");
    window.location.href = "/login-page/";
  }
  return res;
}

// ========================
// Login form
// ========================
const loginForm = document.getElementById("login-form");
if (loginForm) {
  loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    try {
      const res = await fetch(`${apiBase}/token/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password })
      });

      const data = await res.json();

      if (res.ok) {
        localStorage.setItem("accessToken", data.access);
        localStorage.setItem("refreshToken", data.refresh);
        alert("Login successful!");
        window.location.href = "events.html";
      } else {
        document.getElementById("login-message").textContent =
          "Login failed: " + JSON.stringify(data);
      }
    } catch (err) {
      console.error("Login error:", err);
    }
  });
}

// ========================
// Signup (User Registration)
// ========================
const signupForm = document.getElementById("signup-form");

if (signupForm) {
  signupForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const username = document.getElementById("signup-username").value;
    const email = document.getElementById("signup-email").value;
    const password = document.getElementById("signup-password").value;

    try {
      const res = await fetch(`${apiBase}/users/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, email, password })
      });

      const data = await res.json();

      if (res.ok) {
        alert("Account created successfully! Please login.");
        window.location.href = "login.html";
      } else {
        alert("Signup failed: " + JSON.stringify(data));
      }
    } catch (err) {
      console.error("Signup error:", err);
    }
  });
}

// ========================
// Fetch and display events
// ========================
async function fetchEvents() {
  try {
    const res = await fetch(`${apiBase}/events/`);
    const data = await res.json();
    displayEvents(data);
  } catch (err) {
    console.error("Error fetching events:", err);
  }
}

function displayEvents(events) {
  const container = document.getElementById("events-container");
  if (!container) return;
  container.innerHTML = "";

  events.forEach((event) => {
    const div = document.createElement("div");
    div.className = "event-card";
    div.innerHTML = `
        <h3>${event.name}</h3>
        <p>${event.description}</p>
        <p>Date: ${event.date}</p>
        <button onclick="window.location.href='event.html?id=${event.id}'">View Details</button>
    `;
    container.appendChild(div);
  });
}

// ========================
// Register for event
// ========================
async function registerEvent(eventId) {
  const token = localStorage.getItem("access");

  if (!token) {
    alert("Please login first");
    window.location.href = "/login-page/";
    return;
  }

  const res = await fetch("http://127.0.0.1:8000/api/registrations/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + token
    },
    body: JSON.stringify({ event: eventId })
  });

  const data = await res.json();

  if (res.ok) {
    alert("Registered successfully 🎉");
  } else {
    alert(data.detail || data.error || "Registration failed");
  }
}
document.addEventListener("DOMContentLoaded", loadUpcomingEvents);

// ========================
// Load events on page load
// ========================
document.addEventListener("DOMContentLoaded", fetchEvents);

// ========================
// Logout button
// ========================
const logoutBtn = document.getElementById("logout-btn");
if (logoutBtn) logoutBtn.addEventListener("click", logout);

// Fetch current user info (requires access token)
async function fetchUserProfile() {
  const token = getAccessToken();
  if (!token) {
    window.location.href = "login.html";
    return;
  }

  try {
    const res = await fetchWithAuth(`${apiBase}/users/`);
    const users = await res.json();

    // For simplicity, find current user by ID in token payload
    const payload = JSON.parse(atob(token.split('.')[1]));
    const currentUser = users.find(u => u.id === parseInt(payload.user_id));

    if (currentUser) {
      document.getElementById("username-display").textContent = currentUser.username;
      fetchUserRegistrations(currentUser.id);
    }
  } catch (err) {
    console.error("Error fetching profile:", err);
  }
}

// Fetch registrations for the user
async function fetchUserRegistrations(userId) {
  try {
    const res = await fetchWithAuth(`${apiBase}/registrations/`);
    const registrations = await res.json();

    const myEventsContainer = document.getElementById("my-events-container");
    myEventsContainer.innerHTML = "";

    registrations
      .filter(r => r.user_id === userId)
      .forEach(r => {
        const div = document.createElement("div");
        div.className = "event-card";
        div.innerHTML = `
                    <h3>${r.event.name}</h3>
                    <p>${r.event.description}</p>
                    <p>Date: ${r.event.date}</p>
                `;
        myEventsContainer.appendChild(div);
      });
  } catch (err) {
    console.error("Error fetching registrations:", err);
  }
}


// Call fetchUserProfile if on profile page
if (document.getElementById("username-display")) {
  fetchUserProfile();
}