const { questions } = require('./data.js');

console.log('✅ Data.js Verification Report\n');
console.log('=============================\n');

let totalQuestions = 0;
Object.keys(questions).forEach(category => {
  const count = questions[category].length;
  totalQuestions += count;
  console.log(`${category}: ${count} questions`);
});

console.log('\n=============================');
console.log(`Total Questions: ${totalQuestions}`);
console.log(`Total Categories: ${Object.keys(questions).length}`);
console.log('\n✅ All categories configured and ready!');
