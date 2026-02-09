const { proxyRequest } = require("../_utils");

module.exports = async (req, res) => {
  await proxyRequest(req, res, "/admin/stats", { cacheControl: "no-store" });
};
