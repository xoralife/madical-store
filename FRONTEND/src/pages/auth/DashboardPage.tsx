import { useEffect, useState } from 'react';
import { apiClient } from '@/api/client';
import { MedicineResponse, SaleResponse } from '@/types';
import { SkeletonCard } from '@/components/common/Skeleton';

export function DashboardPage() {
  const [medicines, setMedicines] = useState<MedicineResponse[]>([]);
  const [sales, setSales] = useState<SaleResponse[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [medicinesRes, salesRes] = await Promise.all([
          apiClient.getMedicines(),
          apiClient.getSales(),
        ]);
        setMedicines(medicinesRes.data);
        setSales(salesRes.data);
      } catch (error) {
        console.error('Failed to fetch dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  const lowStockMedicines = medicines.filter((m) => m.quantity < 10);
  const totalRevenue = sales.reduce((sum, sale) => sum + sale.total_price, 0);
  const totalSales = sales.length;

  if (loading) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {Array.from({ length: 4 }).map((_, i) => (
          <SkeletonCard key={i} />
        ))}
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-500 mt-2">Welcome to Pharmacy Management System</p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="bg-gradient-to-br from-emerald-50 to-emerald-100 rounded-lg p-6 border border-emerald-200">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-emerald-600 text-sm font-medium">Total Medicines</p>
              <p className="text-3xl font-bold text-emerald-900 mt-2">
                {medicines.length}
              </p>
            </div>
            <span className="text-4xl">💊</span>
          </div>
        </div>

        <div className="bg-gradient-to-br from-teal-50 to-teal-100 rounded-lg p-6 border border-teal-200">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-teal-600 text-sm font-medium">Total Sales</p>
              <p className="text-3xl font-bold text-teal-900 mt-2">{totalSales}</p>
            </div>
            <span className="text-4xl">🛒</span>
          </div>
        </div>

        <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-6 border border-blue-200">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-blue-600 text-sm font-medium">Revenue</p>
              <p className="text-3xl font-bold text-blue-900 mt-2">
                ₦{totalRevenue.toLocaleString()}
              </p>
            </div>
            <span className="text-4xl">💰</span>
          </div>
        </div>

        <div className="bg-gradient-to-br from-orange-50 to-orange-100 rounded-lg p-6 border border-orange-200">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-orange-600 text-sm font-medium">Low Stock</p>
              <p className="text-3xl font-bold text-orange-900 mt-2">
                {lowStockMedicines.length}
              </p>
            </div>
            <span className="text-4xl">⚠️</span>
          </div>
        </div>
      </div>

      {/* Low Stock Alert */}
      {lowStockMedicines.length > 0 && (
        <div className="bg-orange-50 border-l-4 border-orange-400 p-4 rounded">
          <h3 className="font-semibold text-orange-800 mb-2">⚠️ Low Stock Alert</h3>
          <ul className="space-y-1">
            {lowStockMedicines.slice(0, 5).map((med) => (
              <li key={med.id} className="text-orange-700 text-sm">
                {med.name} - {med.quantity} units remaining
              </li>
            ))}
          </ul>
          {lowStockMedicines.length > 5 && (
            <p className="text-orange-600 text-sm mt-2">
              +{lowStockMedicines.length - 5} more items low on stock
            </p>
          )}
        </div>
      )}

      {/* Recent Sales */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <div className="p-6 border-b">
          <h2 className="text-xl font-semibold text-gray-900">Recent Sales</h2>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left font-medium text-gray-700">ID</th>
                <th className="px-6 py-3 text-left font-medium text-gray-700">
                  Quantity
                </th>
                <th className="px-6 py-3 text-left font-medium text-gray-700">
                  Total Price
                </th>
                <th className="px-6 py-3 text-left font-medium text-gray-700">
                  Date
                </th>
              </tr>
            </thead>
            <tbody>
              {sales.slice(0, 10).map((sale) => (
                <tr key={sale.id} className="border-b hover:bg-gray-50">
                  <td className="px-6 py-3 font-medium">#{sale.id}</td>
                  <td className="px-6 py-3">{sale.quantity_sold}</td>
                  <td className="px-6 py-3 font-semibold text-emerald-600">
                    ₦{sale.total_price.toLocaleString()}
                  </td>
                  <td className="px-6 py-3">
                    {new Date(sale.sale_date).toLocaleDateString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
