require("dotenv").config();

const express = require("express");

const {
  createProxyMiddleware
} = require("http-proxy-middleware");

const app = express();

const PORT = process.env.PORT || 4000;

// Gateway health endpoint
app.get("/health", (req, res) => {
  res.json({
    service: "api-gateway",
    status: "UP",
    version: "1.0"
  });
});

// Course Catalog routing
app.use(
  "/api/courses",
  createProxyMiddleware({
    target: `${process.env.COURSE_SERVICE_URL}/api/courses`,
    changeOrigin: true
  })
);

// Learning Path routing
app.use(
  "/api/paths",
  createProxyMiddleware({
    target: `${process.env.LEARNING_SERVICE_URL}/paths`,
    changeOrigin: true
  })
);

app.listen(PORT, () => {
  console.log(`API Gateway running on port ${PORT}`);
});
