
// Tiny bar chart (no library): number of hits per mismatch count.
window.GW = window.GW || {};

GW.drawChart = function (hits) {
  const canvas = document.getElementById("chart");
  const ctx = canvas.getContext("2d");
  const counts = {};
  hits.forEach(h => counts[h.mismatches] = (counts[h.mismatches] || 0) + 1);
  const keys = Object.keys(counts).map(Number).sort((a, b) => a - b);
  const max = Math.max(1, ...Object.values(counts));
  const W = canvas.width, H = canvas.height, pad = 36;
  ctx.clearRect(0, 0, W, H);
  ctx.font = "13px system-ui"; ctx.fillStyle = "#14263a";
  ctx.fillText("Off-target sites by number of mismatches", pad, 16);
  const bw = (W - pad * 2) / Math.max(keys.length, 1);
  keys.forEach((k, n) => {
    const h = (counts[k] / max) * (H - pad * 2);
    const x = pad + n * bw + 8, y = H - pad - h;
    ctx.fillStyle = k <= 1 ? "#d63a3a" : k <= 3 ? "#e0a030" : "#0e8fa8";
    ctx.fillRect(x, y, bw - 16, h);
    ctx.fillStyle = "#14263a";
    ctx.fillText(counts[k], x + (bw - 16) / 2 - 6, y - 5);
    ctx.fillText(k + " mm", x + (bw - 16) / 2 - 14, H - 14);
  });
};
