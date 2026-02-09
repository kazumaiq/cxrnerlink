const { proxyRequest } = require("../../_utils");

module.exports = async (req, res) => {
  const { slug } = req.query;
  await proxyRequest(req, res, `/releases/${slug}/presave`, { cacheControl: "no-store" });
};
