#!/usr/bin/env node

/**
 * PharmaCare Frontend Verification Script
 * 
 * Usage: node verify-setup.js
 * 
 * Checks:
 * - Node/npm versions
 * - Dependencies installed
 * - Required files exist
 * - Configuration files present
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const checks = [];

console.log('\n🔍 PharmaCare Frontend Verification\n');
console.log('='.repeat(50));

// Check 1: Node version
try {
  const nodeVersion = execSync('node -v', { encoding: 'utf-8' }).trim();
  console.log(`✓ Node.js: ${nodeVersion}`);
  checks.push(true);
} catch {
  console.log('✗ Node.js: Not installed');
  checks.push(false);
}

// Check 2: npm version
try {
  const npmVersion = execSync('npm -v', { encoding: 'utf-8' }).trim();
  console.log(`✓ npm: ${npmVersion}`);
  checks.push(true);
} catch {
  console.log('✗ npm: Not installed');
  checks.push(false);
}

// Check 3: node_modules
if (fs.existsSync('node_modules')) {
  console.log('✓ node_modules: Installed');
  checks.push(true);
} else {
  console.log('✗ node_modules: Not found (run: npm install)');
  checks.push(false);
}

// Check 4: Required config files
const configFiles = [
  'package.json',
  'tsconfig.json',
  'vite.config.ts',
  'tailwind.config.js',
  'postcss.config.js',
  'index.html',
];

console.log('\n📁 Configuration Files:');
configFiles.forEach(file => {
  if (fs.existsSync(file)) {
    console.log(`  ✓ ${file}`);
    checks.push(true);
  } else {
    console.log(`  ✗ ${file} (missing)`);
    checks.push(false);
  }
});

// Check 5: Source files
console.log('\n📦 Source Files:');
const srcFiles = [
  'src/main.tsx',
  'src/App.tsx',
  'src/index.css',
  'src/types/index.ts',
  'src/api/client.ts',
  'src/store/authStore.ts',
  'src/components/common/Layout.tsx',
  'src/pages/auth/LoginPage.tsx',
  'src/pages/medicines/MedicinesPage.tsx',
  'src/pages/sales/SalesPage.tsx',
  'src/pages/profile/ProfilePage.tsx',
];

srcFiles.forEach(file => {
  if (fs.existsSync(file)) {
    console.log(`  ✓ ${file}`);
    checks.push(true);
  } else {
    console.log(`  ✗ ${file} (missing)`);
    checks.push(false);
  }
});

// Summary
console.log('\n' + '='.repeat(50));
const passed = checks.filter(Boolean).length;
const total = checks.length;
const percentage = Math.round((passed / total) * 100);

console.log(`\n📊 Results: ${passed}/${total} checks passed (${percentage}%)\n`);

if (percentage === 100) {
  console.log('✅ Setup looks good! Run: npm run dev\n');
  process.exit(0);
} else if (percentage >= 80) {
  console.log('⚠️  Setup is mostly complete. Fix missing items above.\n');
  process.exit(1);
} else {
  console.log('❌ Setup incomplete. Run: npm install\n');
  process.exit(1);
}
