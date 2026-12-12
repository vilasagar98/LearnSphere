require("dotenv").config();

const express = require("express");
const connectDB = require("./src/config/db");
const courseRoutes = require("./src/routes/courseRoutes");

const app = express();

connectDB();

app.use(express.json());

app.use("/api/courses", courseRoutes);

app.get("/health", (req, res) => {
  res.json({
    service: "course-catalog",
    status: "UP",
    version: "1.0",
  });
});

const PORT = process.env.PORT || 9101;

app.listen(PORT, () => {
  console.log(`Course Catalog running on port ${PORT}`);
});
