const API_BASE_URL = process.env.API_BASE_URL;

if (!API_BASE_URL) {
  console.warn("API_BASE_URL is not set. Vercel functions will fail.");
}

function buildUrl(path) {
  const base = (API_BASE_URL || "").replace(/\/$/, "");
  const normalized = path.startsWith("/") ? path : `/${path}`;
  return `${base}${normalized}`;
}

async function proxyRequest(req, res, path, options = {}) {
  if (!API_BASE_URL) {
    res.status(500).json({ detail: "API_BASE_URL is not configured" });
    return;
  }

  const method = options.method || req.method || "GET";
  const headers = {
    "Content-Type": "application/json",
  };

  const auth = req.headers["x-admin-token"] || req.headers["authorization"];
  if (auth) {
    headers["x-admin-token"] = auth;
    headers["authorization"] = auth;
  }

  const body =
    method === "GET" || method === "HEAD"
      ? undefined
      : typeof req.body === "string"
      ? req.body
      : JSON.stringify(req.body || {});

  try {
    const response = await fetch(buildUrl(path), {
      method,
      headers,
      body,
    });

    const data = await response.text();
    const contentType = response.headers.get("content-type") || "application/json";

    res.status(response.status);
    res.setHeader("Content-Type", contentType);
    if (options.cacheControl) {
      res.setHeader("Cache-Control", options.cacheControl);
    }
    res.send(data);
  } catch (error) {
    res.status(502).json({ detail: "Upstream API error" });
  }
}

module.exports = { proxyRequest };
