const { proxyRequest } = require("../_utils");

module.exports = async (req, res) => {
  await proxyRequest(req, res, "/releases/from-upc", { cacheControl: "no-store" });
};
