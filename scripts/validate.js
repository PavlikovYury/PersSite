import { existsSync } from 'fs';
import { execSync } from 'child_process';

const files = [
  'main.py',
  'config.py',
  'database.py',
  'models.py',
  'requirements.txt',
  'templates/base.html',
  'templates/index.html',
  'templates/projects.html',
  'templates/contact.html',
  'static/css/style.css',
];

console.log('🔍 Validating FastAPI project structure...\n');

let allOk = true;

for (const file of files) {
  if (existsSync(file)) {
    console.log(`  ✅ ${file}`);
  } else {
    console.log(`  ❌ ${file} — NOT FOUND`);
    allOk = false;
  }
}

if (allOk) {
  console.log('\n✅ All project files are present!');
  console.log('\n📋 To run the project:');
  console.log('   1. pip install -r requirements.txt');
  console.log('   2. Set DATABASE_URL environment variable');
  console.log('   3. uvicorn main:app --reload');
  process.exit(0);
} else {
  console.log('\n❌ Some files are missing!');
  process.exit(1);
}
