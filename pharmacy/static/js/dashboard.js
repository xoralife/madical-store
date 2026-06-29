import { apiJson, authHeaders } from './auth.js';
import { renderMasterLayout } from './shared.js';

function money(n) {
  if (n === null || n === undefined) return '0.00';
  return Number(n).toFixed(2);
}

function renderDashboard({ medicines, sales }) {
  const lowStockThreshold = 5;
  const totalMedicines = medicines.length;
  const lowStock = medicines.filter((m) => (m.quantity ?? 0) <= lowStockThreshold).length;

  const totalSales = sales.length;
  const revenue = sales.reduce((sum, s) => sum + Number(s.total_price || 0), 0);

  const lastSales = sales
    .slice()
    .sort((a, b) => new Date(b.sale_date) - new Date(a.sale_date))
    .slice(0, 5);

  document.getElementById('appRoot').innerHTML = `
    <div class="row g-3">
      <div class="col-md-4">
        <div class="card shadow-sm">
          <div class="card-body">
            <div class="text-muted">Medicines</div>
            <div class="fs-4 fw-bold">${totalMedicines}</div>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card shadow-sm">
          <div class="card-body">
            <div class="text-muted">Low stock (≤ ${lowStockThreshold})</div>
            <div class="fs-4 fw-bold">${lowStock}</div>
          </div>
        </div>
      </div>
      <div class="col-md-4">
        <div class="card shadow-sm">
          <div class="card-body">
            <div class="text-muted">Revenue</div>
            <div class="fs-4 fw-bold">₹ ${money(revenue)}</div>
          </div>
        </div>
      </div>
    </div>

    <div class="card shadow-sm mt-3">
      <div class="card-body">
        <div class="d-flex justify-content-between align-items-center mb-2">
          <div>
            <div class="fw-bold">Recent Sales</div>
            <div class="small text-muted">Last ${Math.min(5, lastSales.length)} entries</div>
          </div>
          <div class="text-muted">Total sales: ${totalSales}</div>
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
            <tbody>
              ${lastSales.map((s) => `
                <tr>
                  <td>${s.id}</td>
                  <td>${s.medicine_id}</td>
                  <td>${s.quantity_sold}</td>
                  <td>₹ ${money(s.total_price)}</td>
                  <td>${new Date(s.sale_date).toLocaleString()}</td>
                </tr>
              `).join('')}
              ${lastSales.length === 0 ? `<tr><td colspan="5" class="text-center text-muted">No sales yet</td></tr>` : ''}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  `;
}

async function load() {
  const [medicines, sales] = await Promise.all([
    apiJson('/medicines', { headers: authHeaders() }),
    apiJson('/sales/my', { headers: authHeaders() })
  ]);

  renderDashboard({ medicines, sales });
}

await renderMasterLayout('dashboard');

load().catch((err) => {
  document.getElementById('appRoot').innerHTML = `
    <div class="alert alert-danger">${err.message}</div>
  `;
});

