import { useState, useEffect } from 'react';
import { apiClient } from '@/api/client';
import { MedicineResponse } from '@/types';
import { toast } from 'react-toastify';
import { SkeletonTable } from '@/components/common/Skeleton';
import { AddMedicineModal } from './AddMedicineModal';
import { EditMedicineModal } from './EditMedicineModal';

export function MedicinesPage() {
  const [medicines, setMedicines] = useState<MedicineResponse[]>([]);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [editingMedicine, setEditingMedicine] = useState<MedicineResponse | null>(
    null
  );
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchMedicines();
  }, []);

  const fetchMedicines = async () => {
    setLoading(true);
    try {
      const response = await apiClient.getMedicines();
      setMedicines(response.data);
    } catch (error) {
      console.error('Failed to fetch medicines:', error);
      toast.error('Failed to load medicines');
    } finally {
      setLoading(false);
    }
  };

  const handleAddSuccess = (newMedicine: MedicineResponse) => {
    setMedicines((prev) => [...prev, newMedicine]);
    setShowAddModal(false);
    toast.success('Medicine added successfully');
  };

  const handleEditSuccess = (updatedMedicine: MedicineResponse) => {
    setMedicines((prev) =>
      prev.map((m) => (m.id === updatedMedicine.id ? updatedMedicine : m))
    );
    setEditingMedicine(null);
    toast.success('Medicine updated successfully');
  };

  const filteredMedicines = medicines.filter(
    (m) =>
      m.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      m.description?.toLowerCase().includes(searchTerm.toLowerCase())
  );

  if (loading) {
    return <SkeletonTable />;
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Medicines</h1>
          <p className="text-gray-500 mt-1">Manage your medicine inventory</p>
        </div>
        <button
          onClick={() => setShowAddModal(true)}
          className="px-4 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 transition font-medium"
        >
          + Add Medicine
        </button>
      </div>

      {/* Search */}
      <div className="relative">
        <input
          type="text"
          placeholder="Search by name or description..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-transparent"
        />
        <svg
          className="absolute right-3 top-3.5 w-5 h-5 text-gray-400"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"
          />
        </svg>
      </div>

      {/* Medicines Grid (Responsive) */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {filteredMedicines.length > 0 ? (
          filteredMedicines.map((medicine) => (
            <div
              key={medicine.id}
              className="bg-white rounded-lg shadow hover:shadow-md transition p-4 border border-gray-200"
            >
              <div className="flex justify-between items-start mb-3">
                <h3 className="font-semibold text-gray-900 flex-1">{medicine.name}</h3>
                <button
                  onClick={() => setEditingMedicine(medicine)}
                  className="text-emerald-600 hover:text-emerald-700 p-1"
                  title="Edit"
                >
                  ✏️
                </button>
              </div>

              {medicine.description && (
                <p className="text-sm text-gray-600 mb-3 line-clamp-2">
                  {medicine.description}
                </p>
              )}

              <div className="space-y-2 text-sm">
                <div className="flex justify-between">
                  <span className="text-gray-600">Price:</span>
                  <span className="font-semibold text-emerald-600">
                    ₦{medicine.price.toLocaleString()}
                  </span>
                </div>

                <div className="flex justify-between">
                  <span className="text-gray-600">Stock:</span>
                  <span
                    className={`font-semibold ${
                      medicine.quantity < 10
                        ? 'text-red-600'
                        : 'text-green-600'
                    }`}
                  >
                    {medicine.quantity} units
                  </span>
                </div>

                {medicine.expiry_date && (
                  <div className="flex justify-between">
                    <span className="text-gray-600">Expiry:</span>
                    <span className="text-gray-900">
                      {new Date(medicine.expiry_date).toLocaleDateString()}
                    </span>
                  </div>
                )}
              </div>
            </div>
          ))
        ) : (
          <div className="col-span-full text-center py-8">
            <p className="text-gray-500">
              {searchTerm ? 'No medicines found' : 'No medicines yet. Add your first one!'}
            </p>
          </div>
        )}
      </div>

      {/* Modals */}
      {showAddModal && (
        <AddMedicineModal
          onClose={() => setShowAddModal(false)}
          onSuccess={handleAddSuccess}
        />
      )}
      {editingMedicine && (
        <EditMedicineModal
          medicine={editingMedicine}
          onClose={() => setEditingMedicine(null)}
          onSuccess={handleEditSuccess}
        />
      )}
    </div>
  );
}
