const express = require('express');
const authRoutes = require('./routes/auth');
const taskRoutes = require('./routes/tasks');

const app = express();
app.use(express.json());
app.use('/auth', authRoutes);
app.use('/tasks', taskRoutes);

// TODO: add rate limiting on /auth
app.listen(process.env.PORT || 3000, () => console.log('listening'));
module.exports = app;
