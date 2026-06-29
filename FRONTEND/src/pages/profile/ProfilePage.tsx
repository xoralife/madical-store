import { useAuthStore } from '@/store/authStore';

export function ProfilePage() {
  const { user } = useAuthStore();

  return (
    <div className="space-y-6 max-w-2xl">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Profile</h1>
        <p className="text-gray-500 mt-1">Manage your account information</p>
      </div>

      {/* Profile Card */}
      <div className="bg-white rounded-lg shadow-lg p-8">
        <div className="flex items-start gap-6 mb-6">
          <div className="w-20 h-20 rounded-lg bg-emerald-100 flex items-center justify-center flex-shrink-0">
            <span className="text-4xl">👤</span>
          </div>

          <div>
            <h2 className="text-2xl font-bold text-gray-900">{user?.username}</h2>
            <p className="text-gray-600 mt-1">{user?.email}</p>
            <div className="mt-3 flex gap-2">
              {user?.role_name?.map((role) => (
                <span
                  key={role}
                  className="px-3 py-1 bg-emerald-100 text-emerald-700 text-sm font-medium rounded-full capitalize"
                >
                  {role}
                </span>
              ))}
            </div>
          </div>
        </div>

        {/* Info Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6 border-t pt-6">
          <div>
            <label className="block text-sm font-medium text-gray-500 mb-2">
              User ID
            </label>
            <p className="text-lg font-semibold text-gray-900">{user?.id}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-500 mb-2">
              Email Address
            </label>
            <p className="text-lg font-semibold text-gray-900">{user?.email}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-500 mb-2">
              Username
            </label>
            <p className="text-lg font-semibold text-gray-900">{user?.username}</p>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-500 mb-2">
              Role(s)
            </label>
            <p className="text-lg font-semibold text-gray-900 capitalize">
              {user?.role_name?.join(', ')}
            </p>
          </div>
        </div>

        {/* Account Status */}
        <div className="mt-6 pt-6 border-t">
          <div className="flex items-center gap-3">
            <div className="w-3 h-3 rounded-full bg-green-500"></div>
            <span className="text-gray-700">Account Status: <span className="font-semibold">Active</span></span>
          </div>
        </div>
      </div>

      {/* Info Section */}
      <div className="bg-blue-50 border border-blue-200 rounded-lg p-4">
        <h3 className="font-semibold text-blue-900 mb-2">ℹ️ Account Information</h3>
        <ul className="text-sm text-blue-800 space-y-1">
          <li>• Your account is active and fully functional</li>
          <li>• Changes to your profile will be reflected immediately</li>
          <li>• For security issues, please contact the administrator</li>
        </ul>
      </div>
    </div>
  );
}
