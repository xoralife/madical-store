import { useState, useEffect } from 'react';
import { apiClient } from '@/api/client';
import { MedicineResponse } from '@/types';
import { toast } from 'react-toastify';
import { SkeletonTable } from '@/components/common/Skeleton';

interface CartItem {
  medicine_id: number;
  name: string;
  price: number;
  quantity_sold: number;
  total_price: number;
}

export function SalesPage() {
  const [medicines, setMedicines] = useState<MedicineResponse[]>([]);
  const [cart, setCart] = useState<CartItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [processing, setProcessing] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');

  useEffect(() => {
    fetchMedicines();
  }, []);

  const fetchMedicines = async () => {
    setLoading(true);
    try {
      const response = await apiClient.getMedicines();
      setMedicines(response.data.filter((m) => m.quantity > 0));
    } catch (error) {
      console.error('Failed to fetch medicines:', error);
      toast.error('Failed to load medicines');
    } finally {
      setLoading(false);
    }
  };

  const addToCart = (medicine: MedicineResponse) => {
    const existingItem = cart.find((item) => item.medicine_id === medicine.id);

    if (existingItem) {
      if (existingItem.quantity_sold < medicine.quantity) {
        setCart((prev) =>
          prev.map((item) =>
            item.medicine_id === medicine.id
              ? {
                  ...item,
                  quantity_sold: item.quantity_sold + 1,
                  total_price: (item.quantity_sold + 1) * item.price,
                }
              : item
          )
        );
      } else {
        toast.warning('Not enough stock for this item');
      }
    } else {
      setCart((prev) => [
        ...prev,
        {
          medicine_id: medicine.id,
          name: medicine.name,
          price: medicine.price,
          quantity_sold: 1,
          total_price: medicine.price,
        },
      ]);
    }
  };

  const removeFromCart = (medicineId: number) => {
    setCart((prev) => prev.filter((item) => item.medicine_id !== medicineId));
  };

  const updateQuantity = (medicineId: number, newQuantity: number) => {
    if (newQuantity <= 0) {
      removeFromCart(medicineId);
      return;
    }

    const medicine = medicines.find((m) => m.id === medicineId);
    if (medicine && newQuantity > medicine.quantity) {
      toast.warning('Not enough stock');
      return;
    }

    setCart((prev) =>
      prev.map((item) =>
        item.medicine_id === medicineId
          ? {
              ...item,
              quantity_sold: newQuantity,
              total_price: newQuantity * item.price,
            }
          : item
      )
    );
  };

  const cartTotal = cart.reduce((sum, item) => sum + item.total_price, 0);

  const handleCheckout = async () => {
    if (cart.length === 0) {
      toast.warning('Cart is empty');
      return;
    }

    setProcessing(true);

    try {
      // Process each cart item as a separate sale
      await Promise.all(
        cart.map((item) =>
          apiClient.makeSale({
            medicine_id: item.medicine_id,
            quantity_sold: item.quantity_sold,
          })
        )
      );

      toast.success(`Sale completed! Total: ₦${cartTotal.toLocaleString()}`);
      setCart([]);
      fetchMedicines();
    } catch (error) {
      const parsedErrors = apiClient.parseValidationErrors(error);
      toast.error(parsedErrors.general || 'Checkout failed');
    } finally {
      setProcessing(false);
    }
  };

  const filteredMedicines = medicines.filter((m) =>
    m.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  if (loading) {
    return <SkeletonTable />;
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Point of Sale</h1>
        <p className="text-gray-500 mt-1">Process customer sales</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Available Medicines */}
        <div className="lg:col-span-2 space-y-4">
          <div className="bg-white rounded-lg shadow p-4">
            <h2 className="text-lg font-semibold mb-4">Available Medicines</h2>

            {/* Search */}
            <div className="relative mb-4">
              <input
                type="text"
                placeholder="Search medicines..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-emerald-500 focus:border-transparent"
              />
            </div>

            {/* Medicines List */}
            <div className="space-y-2 max-h-[500px] overflow-y-auto">
              {filteredMedicines.length > 0 ? (
                filteredMedicines.map((medicine) => (
                  <div
                    key={medicine.id}
                    className="flex items-center justify-between p-3 border border-gray-200 rounded-lg hover:bg-gray-50"
                  >
                    <div className="flex-1">
                      <p className="font-medium text-gray-900">{medicine.name}</p>
                      <p className="text-sm text-gray-500">
                        Stock: {medicine.quantity} | Price: ₦
                        {medicine.price.toLocaleString()}
                      </p>
                    </div>
                    <button
                      onClick={() => addToCart(medicine)}
                      className="px-3 py-1 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 text-sm font-medium"
                      disabled={medicine.quantity === 0}
                    >
                      Add
                    </button>
                  </div>
                ))
              ) : (
                <p className="text-center text-gray-500 py-8">
                  No medicines available
                </p>
              )}
            </div>
          </div>
        </div>

        {/* Shopping Cart */}
        <div className="lg:col-span-1">
          <div className="bg-gradient-to-br from-emerald-50 to-teal-50 rounded-lg shadow-lg p-4 sticky top-4 border border-emerald-200">
            <h2 className="text-lg font-semibold mb-4 text-gray-900">Shopping Cart</h2>

            {/* Cart Items */}
            <div className="space-y-3 mb-4 max-h-[350px] overflow-y-auto">
              {cart.length > 0 ? (
                cart.map((item) => (
                  <div
                    key={item.medicine_id}
                    className="bg-white p-3 rounded-lg border border-emerald-200"
                  >
                    <div className="flex justify-between items-start mb-2">
                      <p className="font-medium text-gray-900">{item.name}</p>
                      <button
                        onClick={() => removeFromCart(item.medicine_id)}
                        className="text-red-500 hover:text-red-700 text-sm"
                      >
                        ✕
                      </button>
                    </div>

                    <div className="flex items-center gap-2 mb-2">
                      <button
                        onClick={() =>
                          updateQuantity(
                            item.medicine_id,
                            item.quantity_sold - 1
                          )
                        }
                        className="px-2 py-1 border border-gray-300 rounded hover:bg-gray-100"
                      >
                        −
                      </button>
                      <input
                        type="number"
                        value={item.quantity_sold}
                        onChange={(e) =>
                          updateQuantity(
                            item.medicine_id,
                            parseInt(e.target.value) || 0
                          )
                        }
                        className="w-12 text-center border border-gray-300 rounded px-1 py-1"
                        min="1"
                      />
                      <button
                        onClick={() =>
                          updateQuantity(
                            item.medicine_id,
                            item.quantity_sold + 1
                          )
                        }
                        className="px-2 py-1 border border-gray-300 rounded hover:bg-gray-100"
                      >
                        +
                      </button>
                    </div>

                    <div className="flex justify-between text-sm">
                      <span className="text-gray-600">₦{item.price}</span>
                      <span className="font-semibold text-emerald-600">
                        ₦{item.total_price.toLocaleString()}
                      </span>
                    </div>
                  </div>
                ))
              ) : (
                <p className="text-center text-gray-500 py-8">Cart is empty</p>
              )}
            </div>

            {/* Cart Summary */}
            <div className="border-t-2 border-emerald-200 pt-3 space-y-2">
              <div className="flex justify-between text-sm">
                <span>Items:</span>
                <span className="font-medium">{cart.length}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span>Quantity:</span>
                <span className="font-medium">
                  {cart.reduce((sum, item) => sum + item.quantity_sold, 0)}
                </span>
              </div>
              <div className="flex justify-between text-lg font-bold pt-2 border-t">
                <span>Total:</span>
                <span className="text-emerald-600">
                  ₦{cartTotal.toLocaleString()}
                </span>
              </div>
            </div>

            {/* Checkout Button */}
            <button
              onClick={handleCheckout}
              disabled={cart.length === 0 || processing}
              className="w-full mt-4 py-2 bg-emerald-600 text-white rounded-lg hover:bg-emerald-700 font-semibold transition disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {processing ? 'Processing...' : 'Checkout'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
