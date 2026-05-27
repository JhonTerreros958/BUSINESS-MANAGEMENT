/* =========================================
   URL DEL BACKEND
========================================= */
const API = "http://localhost:8000";


/* =========================================
   REGISTRO Y LOGIN
========================================= */
document.addEventListener("DOMContentLoaded", () => {

  /* ========= REGISTRO ========= */
  const registerForm = document.getElementById("registerForm");

  if (registerForm) {

    registerForm.addEventListener("submit", async (e) => {
      e.preventDefault();

      const body = {
        nombre: document.getElementById("r-name").value,
        correo: document.getElementById("r-email").value,
        contrasena: document.getElementById("r-pass").value,
        rol: document.getElementById("r-role").value
      };

      const res = await fetch(`${API}/register`, {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(body)
      });

      const data = await res.json();

      if (data.status === "ok") {
        alert("Usuario registrado");
        window.location.href = "login.html";
      }
    });
  }

  /* ========= LOGIN ========= */
  const loginForm = document.getElementById("loginForm");

  if (loginForm) {

    loginForm.addEventListener("submit", async (e) => {
      e.preventDefault();

      const body = {
        correo: document.getElementById("l-email").value,
        contrasena: document.getElementById("l-pass").value,
        rol: document.getElementById("l-role").value
      };

      const res = await fetch(`${API}/login`, {
        method: "POST",
        headers: {"Content-Type":"application/json"},
        body: JSON.stringify(body)
      });

      const data = await res.json();

      if (data.status === "ok") {

        // guardar sesión
        localStorage.setItem("usuario", JSON.stringify(data.usuario));

        window.location.href = "home.html";
      } else {
        alert("Credenciales incorrectas");
      }
    });
  }

});


/* =========================================
   CARGAR DASHBOARD
========================================= */
function cargarHome() {

  const usuario = JSON.parse(localStorage.getItem("usuario"));

   if (!usuario) {
    window.location.href = "login.html";
    return;
  }

  document.getElementById("mensajeRol").textContent =
    `Bienvenido ${usuario.nombre} - Rol: ${usuario.rol}`;
}


/* =========================================
   CERRAR SESIÓN
========================================= */
function cerrarSesion() {
  localStorage.removeItem("usuario");
  window.location.href = "login.html";
}