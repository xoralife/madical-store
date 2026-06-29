import { logout, requireAuth } from './auth.js';

function getPageMeta(page) {
  switch (page) {
    case 'dashboard':
      return { title: 'Dashboard', subtitle: 'Summary overview' };
    case 'inventory':
      return { title: 'Inventory', subtitle: 'Medicines management' };
    case 'billing':
      return { title: 'Billing', subtitle: 'Create sales & view history' };
    default:
      return { title: 'Pharmacy', subtitle: '' };
  }
}

export async function renderMasterLayout(activePage) {
  const shouldAuth = activePage !== 'login';
  if (shouldAuth && !requireAuth()) return;

  const res = await fetch('/layouts/master.html');
  const html = await res.text();

  document.body.innerHTML = html;

  const meta = getPageMeta(activePage);
  document.getElementById('pageTitle').textContent = meta.title;
  document.getElementById('pageSubtitle').textContent = meta.subtitle;

  // Highlight active sidebar link
  document.querySelectorAll('[data-page]').forEach((a) => {
    if (a.dataset.page === activePage) {
      a.classList.add('active');
      a.style.backgroundColor = '#0dcaf0';
      a.style.borderColor = '#0dcaf0';
    }
  });

  // Sidebar navigation
  document.querySelectorAll('[data-page]').forEach((a) => {
    a.addEventListener('click', (e) => {
      e.preventDefault();
      const page = a.dataset.page;
      window.location.href = `/pages/${page}.html`;
    });
  });

  // Logout
  document.getElementById('logoutLink')?.addEventListener('click', (e) => {
    e.preventDefault();
    logout();
  });
}

