import { apiJson, setToken } from './auth.js';

document.getElementById('loginForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const email = document.getElementById('email').value;
  const password = document.getElementById('password').value;

  try {
    const data = await apiJson('/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    });

    setToken(data.access_token);
    window.location.href = '/pages/dashboard.html';
  } catch (err) {
    document.getElementById('msg').innerHTML = `
      <div class="alert alert-danger">${err.message}</div>
    `;
  }
});

