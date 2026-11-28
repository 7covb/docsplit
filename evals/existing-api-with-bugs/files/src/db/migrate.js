const pool = require('./pool');
(async () => {
  await pool.query(`CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, email TEXT UNIQUE, password TEXT)`);
  await pool.query(`CREATE TABLE IF NOT EXISTS tasks (id SERIAL PRIMARY KEY, user_id INT REFERENCES users(id), title TEXT, done BOOLEAN DEFAULT false)`);
  console.log('migrated');
  process.exit(0);
})();
