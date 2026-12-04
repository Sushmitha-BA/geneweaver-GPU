
// Page controller: engine badge, form submit, demo button.
window.GW = window.GW || {};

GW.setBusy = function (busy) {
   document.querySelectorAll("#scan-form button").forEach(b => b.disabled = busy);
};
GW.showError = function (msg) {
   const el = document.getElementById("error");
   el.textContent = msg; el.hidden = !msg;
};

async function startJob(request) {
  GW.showError(""); GW.setBusy(true);
  try {
    const res = await request;
    if (!res.ok) throw new Error((await res.json()).detail || "Request failed");
    GW.poll((await res.json()).id);
  } catch (err) {
    GW.showError(err.message); GW.setBusy(false);
  }
}

document.getElementById("scan-form").addEventListener("submit", e => {
  e.preventDefault();
  const file = document.getElementById("file").files[0];
  if (!file) return GW.showError("Please choose a FASTA file or use the demo.");
  const fd = new FormData();
  fd.append("file", file);
  fd.append("guide", document.getElementById("guide").value);
  fd.append("max_mismatches", document.getElementById("mm").value);
  startJob(fetch("/api/jobs", { method: "POST", body: fd }));
});

document.getElementById("demo-btn").addEventListener("click", () =>
  startJob(fetch("/api/demo", { method: "POST" })));

fetch("/api/health").then(r => r.json()).then(h => {
  document.getElementById("backend").textContent = "Engine: " + h.backend;
});
