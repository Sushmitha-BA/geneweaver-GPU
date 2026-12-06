
// Fetches hits and fills the results table.
window.GW = window.GW || {};

GW.showResults = async function (job) {
  const res = await fetch(`/api/jobs/${job.id}/hits`);
  const hits = await res.json();
  document.getElementById("results-card").hidden = false;
  const body = document.getElementById("hits");
  body.innerHTML = "";
  hits.forEach((h, n) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>${n + 1}</td><td>${h.record}:${h.position.toLocaleString()}</td>
      <td>${h.strand}</td><td>${h.mismatches}</td>
      <td>${GW.highlight(job.guide, h.site)}</td><td>${h.score}</td>
      <td class="sev-${h.severity}">${h.severity}</td>`;
    body.appendChild(tr);
  });
  if (!hits.length) body.innerHTML = "<tr><td colspan='7'>No off-target sites found.</td></tr>";
  if (GW.drawChart) GW.drawChart(hits);
};
