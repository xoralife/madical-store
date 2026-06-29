import { apiJson, authHeaders } from './auth.js';
import { renderMasterLayout } from './shared.js';

function renderMedicinesTable(medicines) {
  document.getElementById('inventoryTableBody').innerHTML = medicines
    .map(
      (m) => `
        <tr>
          <td>${m.id}</td>
          <td>${m.name}</td>
          <td>${m.description ?? ''}</td>
          <td>₹ ${Number(m.price).toFixed(2)}</td>
          <td>${m.quantity}</td>
          <td>${m.expiry_date ?? ''}</td>
          <td>
            <button class="btn btn-sm btn-outline-primary" onclick="window.loadMedicineToForm(${m.id})">Edit</button>
          </td>
        </tr>
      `
    )
    .join('');
}

async function refreshMedicines() {
  const medicines = await apiJson('/medicines', { headers: authHeaders() });
  window.__medicines = medicines;
  renderMedicinesTable(medicines);
}

async function loadMedicineToForm(id) {
  const medicine = window.__medicines?.find((x) => x.id === id);
  if (!medicine) return;

  document.getElementById('updateId').value = medicine.id;
  document.getElementById('u_name').value = medicine.name;
  document.getElementById('u_description').value = medicine.description ?? '';
  document.getElementById('u_price').value = medicine.price;
  document.getElementById('u_quantity').value = medicine.quantity;
  document.getElementById('u_expiry_date').value = medicine.expiry_date ?? '';

  document.getElementById('updateMode').textContent = 'Editing existing medicine';
}

async function addMedicine(e) {
  e.preventDefault();
  const payload = {
    name: document.getElementById('a_name').value,
    description: document.getElementById('a_description').value || null,
    price: Number(document.getElementById('a_price').value),
    quantity: Number(document.getElementById('a_quantity').value || 0),
    expiry_date: document.getElementById('a_expiry_date').value || null,
  };

  await apiJson('/medicines', { method: 'POST', headers: authHeaders(), body: JSON.stringify(payload) });
  e.target.reset();
  document.getElementById('addMsg').innerHTML = `<div class="alert alert-success">Medicine added</div>`;
  await refreshMedicines();
}

async function updateMedicine(e) {
  e.preventDefault();
  const id = Number(document.getElementById('updateId').value);
  if (!id) return;

  const payload = {
    name: document.getElementById('u_name').value,
    description: document.getElementById('u_description').value || null,
    price: Number(document.getElementById('u_price').value),
    quantity: Number(document.getElementById('u_quantity').value),
    expiry_date: document.getElementById('u_expiry_date').value || null,
  };

  await apiJson(`/medicines/${id}`, {
    method: 'PUT',
    headers: authHeaders(),
    body: JSON.stringify(payload),
  });

  document.getElementById('updateMsg').innerHTML = `<div class="alert alert-success">Medicine updated</div>`;
  await refreshMedicines();
}

await renderMasterLayout('inventory');

document.getElementById('appRoot').innerHTML = `
  <div class="row g-3">
    <div class="col-lg-8">
      <div class="card shadow-sm">
        <div class="card-body">
          <div class="d-flex justify-content-between align-items-center mb-2">
            <div>
              <div class="fw-bold">Medicines</div>
              <div class="small text-muted">Click Edit to update</div>
            </div>
            <button class="btn btn-sm btn-outline-secondary" id="refreshBtn">Refresh</button>
          </div>
          <div class="table-responsive">
            <table class="table table-striped align-middle">
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Name</th>
                  <th>Description</th>
                  <th>Price</th>
                  <th>Qty</th>
                  <th>Expiry</th>
                  <th></th>
                </tr>
              </thead>
              <tbody id="inventoryTableBody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </div>

    <div class="col-lg-4">
      <div class="card shadow-sm mb-3">
        <div class="card-body">
          <div class="fw-bold mb-2">Add Medicine</div>
          <form id="addForm">
            <div class="mb-2">
              <label class="form-label">Name</label>
              <input class="form-control" id="a_name" required />
            </div>
            <div class="mb-2">
              <label class="form-label">Description</label>
              <input class="form-control" id="a_description" />
            </div>
            <div class="mb-2">
              <label class="form-label">Price</label>
              <input type="number" step="0.01" class="form-control" id="a_price" required />
            </div>
            <div class="mb-2">
              <label class="form-label">Quantity</label>
              <input type="number" class="form-control" id="a_quantity" value="0" />
            </div>
            <div class="mb-2">
              <label class="form-label">Expiry Date (YYYY-MM-DD)</label>
              <input class="form-control" id="a_expiry_date" />
            </div>
            <button class="btn btn-primary w-100" type="submit">Add</button>
            <div class="mt-2" id="addMsg"></div>
          </form>
        </div>
      </div>

      <div class="card shadow-sm">
        <div class="card-body">
          <div class="fw-bold mb-2">Update Medicine</div>
          <div class="small text-muted mb-2" id="updateMode">Select medicine from table to edit</div>

          <form id="updateForm">
            <input type="hidden" id="updateId" />

            <div class="mb-2">
              <label class="form-label">Name</label>
              <input class="form-control" id="u_name" />
            </div>
            <div class="mb-2">
              <label class="form-label">Description</label>
              <input class="form-control" id="u_description" />
            </div>
            <div class="mb-2">
              <label class="form-label">Price</label>
              <input type="number" step="0.01" class="form-control" id="u_price" />
            </div>
            <div class="mb-2">
              <label class="form-label">Quantity</label>
              <input type="number" class="form-control" id="u_quantity" />
            </div>
            <div class="mb-2">
              <label class="form-label">Expiry Date (YYYY-MM-DD)</label>
              <input class="form-control" id="u_expiry_date" />
            </div>

            <button class="btn btn-outline-primary w-100" type="submit">Update</button>
            <div class="mt-2" id="updateMsg"></div>
          </form>
        </div>
      </div>
    </div>
  </div>
`;

document.getElementById('addForm').addEventListener('submit', addMedicine);
document.getElementById('updateForm').addEventListener('submit', updateMedicine);
document.getElementById('refreshBtn').addEventListener('click', refreshMedicines);

window.loadMedicineToForm = loadMedicineToForm;

refreshMedicines().catch((err) => {
  document.getElementById('appRoot').innerHTML = `<div class="alert alert-danger">${err.message}</div>`;
});

