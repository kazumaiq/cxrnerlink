const { proxyRequest } = require("../../../_utils");

module.exports = async (req, res) => {
  const { slug } = req.query;
  await proxyRequest(req, res, `/releases/${slug}/presaves/count`, { cacheControl: "public, max-age=30" });
};
