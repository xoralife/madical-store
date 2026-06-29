import { apiJson, authHeaders } from './auth.js';
import { renderMasterLayout } from './shared.js';

function formatMoney(n) {
  return Number(n ?? 0).toFixed(2);
}

async function loadMedicinesForSelect() {
  const medicines = await apiJson('/medicines', { headers: authHeaders() });
  const select = document.getElementById('medicineSelect');
  select.innerHTML = '';

  for (const m of medicines) {
    const opt = document.createElement('option');
    opt.value = m.id;
    opt.textContent = `${m.name} (Qty: ${m.quantity}) - ₹ ${formatMoney(m.price)}`;
    select.appendChild(opt);
  }

  window.__medicines = medicines;
}

async function createSale(e) {
  e.preventDefault();
  const medicine_id = Number(document.getElementById('medicineSelect').value);
  const quantity_sold = Number(document.getElementById('qtySold').value);

  const payload = { medicine_id, quantity_sold };

  await apiJson('/sales', {
    method: 'POST',
    headers: authHeaders(),
    body: JSON.stringify(payload),
  });

  document.getElementById('saleMsg').innerHTML = `<div class="alert alert-success">Sale created</div>`;
  e.target.reset();

  await loadSales();
}

function renderSalesTable(sales) {
  document.getElementById('salesTableBody').innerHTML = sales
    .map(
      (s) => `
        <tr>
          <td>${s.id}</td>
          <td>${s.medicine_id}</td>
          <td>${s.quantity_sold}</td>
          <td>₹ ${formatMoney(s.total_price)}</td>
          <td>${new Date(s.sale_date).toLocaleString()}</td>
        </tr>
      `
    )
    .join('') || '';

  if (sales.length === 0) {
    document.getElementById('salesTableBody').innerHTML = `
      <tr><td colspan="5" class="text-center text-muted">No sales yet</td></tr>
    `;
  }
}

async function loadSales() {
  const sales = await apiJson('/sales/my', { headers: authHeaders() });
  renderSalesTable(sales);
}

await renderMasterLayout('billing');

document.getElementById('appRoot').innerHTML = `
  <div class="row g-3">
    <div class="col-lg-4">
      <div class="card shadow-sm">
        <div class="card-body">
          <div class="fw-bold mb-2">Create Billing</div>
          <form id="saleForm">
            <div class="mb-2">
              <label class="form-label">Medicine</label>
              <select class="form-select" id="medicineSelect" required></select>
            </div>
            <div class="mb-2">
              <label class="form-label">Quantity Sold</label>
              <input type="number" class="form-control" id="qtySold" min="1" required />
            </div>
            <button class="btn btn-primary w-100" type="submit">Save Sale</button>
            <div class="mt-2" id="saleMsg"></div>
          </form>
        </div>
      </div>
    </div>

    <div class="col-lg-8">
      <div class="card shadow-sm">
        <div class="card-body">
          <div class="d-flex justify-content-between align-items-center mb-2">
            <div>
              <div class="fw-bold">My Sales</div>
              <div class="small text-muted">History for current user</div>
            </div>
            <button class="btn btn-sm btn-outline-secondary" id="refreshSales">Refresh</button>
          </div>

          <div class="table-responsive">
            <table class="table table-striped align-middle">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Medicine</th>
                  <th>Qty</th>
                  <th>Total</th>
                  <th>Date</th>
                </tr>
              </thead>
              <tbody id="salesTableBody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </div>
`;

await loadMedicinesForSelect();
await loadSales();

document.getElementById('saleForm').addEventListener('submit', createSale);
document.getElementById('refreshSales').addEventListener('click', loadSales);

