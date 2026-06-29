/**
 * PharmaCare API Debugging Script
 * 
 * Run this in the browser console (F12) to test API connectivity and data fetching
 * 
 * Copy and paste the entire script into the browser console
 */

(async function debugAPI() {
  console.log('🔍 Starting PharmaCare API Debug...\n');
  
  const API_BASE = 'http://127.0.0.1:8000';
  
  // Test 1: Check backend connectivity
  console.log('📡 Test 1: Backend Connectivity');
  try {
    const response = await fetch(`${API_BASE}/medicines/`, {
      method: 'GET',
      headers: { 'Content-Type': 'application/json' }
    });
    console.log(`✗ Status: ${response.status}`);
    if (response.status === 401) {
      console.log('✓ Backend is running (401 = needs auth token)');
    } else if (response.status === 200) {
      console.log('✓ Backend is running and endpoint is accessible');
      const data = await response.json();
      console.log(`✓ Got ${data.length} medicines`);
    } else {
      console.log(`⚠️  Unexpected status: ${response.status}`);
    }
  } catch (error) {
    console.error('✗ Backend not accessible:', error.message);
    console.error('   Make sure backend is running on http://127.0.0.1:8000');
    return;
  }
  
  // Test 2: Check stored token
  console.log('\n🔐 Test 2: Stored Auth Token');
  const token = localStorage.getItem('access_token');
  if (token) {
    console.log('✓ Token found in localStorage');
    console.log(`  Token preview: ${token.substring(0, 20)}...`);
  } else {
    console.log('✗ No token found - you need to login first');
  }
  
  // Test 3: Check auth state
  console.log('\n👤 Test 3: Auth State (Zustand Store)');
  try {
    const userStr = localStorage.getItem('user');
    const user = userStr ? JSON.parse(userStr) : null;
    if (user) {
      console.log('✓ User logged in:', user.username);
      console.log(`  Email: ${user.email}`);
      console.log(`  Roles: ${user.role_name.join(', ')}`);
    } else {
      console.log('✗ No user logged in');
    }
  } catch (error) {
    console.error('✗ Error parsing user data:', error.message);
  }
  
  // Test 4: Test authenticated API call
  if (token) {
    console.log('\n🏥 Test 4: Fetch Medicines (Authenticated)');
    try {
      const response = await fetch(`${API_BASE}/medicines/`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });
      console.log(`Status: ${response.status}`);
      
      if (response.status === 200) {
        const medicines = await response.json();
        console.log(`✓ Successfully fetched ${medicines.length} medicines`);
        if (medicines.length > 0) {
          console.log('\n📋 First 3 medicines:');
          medicines.slice(0, 3).forEach(med => {
            console.log(`  - ${med.name}: ₦${med.price} (Stock: ${med.quantity})`);
          });
        } else {
          console.log('ℹ️  No medicines in database yet');
        }
      } else if (response.status === 401) {
        console.error('✗ Token expired or invalid');
        console.log('   Solution: Log out and log back in');
      } else {
        const error = await response.json();
        console.error('✗ Error:', error);
      }
    } catch (error) {
      console.error('✗ Failed to fetch medicines:', error.message);
    }
    
    // Test 5: Test GET sales
    console.log('\n🛒 Test 5: Fetch Sales (Authenticated)');
    try {
      const response = await fetch(`${API_BASE}/sales/`, {
        method: 'GET',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`
        }
      });
      console.log(`Status: ${response.status}`);
      
      if (response.status === 200) {
        const sales = await response.json();
        console.log(`✓ Successfully fetched ${sales.length} sales`);
        if (sales.length > 0) {
          console.log('\n💰 Recent sales:');
          sales.slice(0, 3).forEach(sale => {
            console.log(`  - Sale #${sale.id}: ₦${sale.total_price} (${sale.quantity_sold} units)`);
          });
        }
      } else if (response.status === 401) {
        console.error('✗ Unauthorized');
      } else {
        const error = await response.json();
        console.error('✗ Error:', error);
      }
    } catch (error) {
      console.error('✗ Failed to fetch sales:', error.message);
    }
  }
  
  console.log('\n✅ Debug complete!\n');
  console.log('📌 Summary:');
  console.log('  1. Backend connectivity: Check above');
  console.log('  2. Authentication: Check if logged in');
  console.log('  3. Data fetching: Check medicines and sales responses');
  console.log('\n💡 Next steps:');
  console.log('  - If backend not running: Start it with: python -m uvicorn main:app --reload');
  console.log('  - If not authenticated: Use login/register forms');
  console.log('  - If data not showing: Check response above for errors');
})();
