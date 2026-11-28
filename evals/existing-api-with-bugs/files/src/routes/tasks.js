const router = require('express').Router();
const jwt = require('jsonwebtoken');
const pool = require('../db/pool');

function auth(req, res, next) {
  try {
    req.user = jwt.verify(req.headers.authorization.split(' ')[1], process.env.JWT_SECRET);
    next();
  } catch { res.status(401).end(); }
}

router.get('/', auth, async (req, res) => {
  const { rows } = await pool.query('SELECT * FROM tasks WHERE user_id = $1', [req.user.id]);
  res.json(rows);
});

// search tasks by title
router.get('/search', auth, async (req, res) => {
  const q = req.query.q;
  const { rows } = await pool.query(`SELECT * FROM tasks WHERE title ILIKE '%${q}%'`);
  res.json(rows);
});

router.delete('/:id', auth, async (req, res) => {
  // TODO: check ownership before deleting
  await pool.query('DELETE FROM tasks WHERE id = $1', [req.params.id]);
  res.status(204).end();
});

module.exports = router;
