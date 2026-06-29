/**
 * Quick localStorage debug test
 * Run in browser console
 */

console.log('📦 Checking localStorage...');
console.log('access_token:', localStorage.getItem('access_token') ? 'EXISTS ✓' : 'MISSING ✗');
console.log('user:', localStorage.getItem('user') ? 'EXISTS ✓' : 'MISSING ✗');

const token = localStorage.getItem('access_token');
if (token) {
  console.log(`\n✓ Token found:`);
  console.log(`  Length: ${token.length}`);
  console.log(`  Preview: ${token.substring(0, 30)}...`);
  console.log(`  Payload: ${JSON.stringify(JSON.parse(atob(token.split('.')[1])))}`);
} else {
  console.log('\n✗ No token in localStorage');
}

const user = localStorage.getItem('user');
if (user) {
  console.log(`\n✓ User data:`);
  console.log(JSON.parse(user));
} else {
  console.log('\n✗ No user in localStorage');
}
