const express = require("express");
const app = express();

app.get("/greet", (req, res) => {
  const name = req.query.name;
  res.send(`
    <html>
      <body>
        <h1>Hello, ${name}!</h1>
        <p>Your message: ${req.query.message}</p>
        <script>
          const user = ${JSON.stringify({ name })};
        </script>
      </body>
    </html>
  `);
});

app.get("/search", (req, res) => {
  const q = req.query.q;
  res.send(`<p>Search results for: ${q}</p>`);
});

module.exports = app;
