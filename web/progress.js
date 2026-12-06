
// Polls the API and moves the progress bar.
window.GW = window.GW || {};

GW.poll = function (jobId) {
  const card = document.getElementById("progress-card");
  const fill = document.getElementById("bar-fill");
  const status = document.getElementById("status");
  card.hidden = false;
  document.getElementById("results-card").hidden = true;

  const timer = setInterval(async () => {
    const res = await fetch("/api/jobs/" + jobId);
    const job = await res.json();
    fill.style.width = job.progress + "%";
    status.textContent = `Job #${job.id}: ${job.status} - ${job.progress}% (${job.backend || "..."})`;
    if (job.status === "done") {
      clearInterval(timer);
      status.textContent += ` - finished in ${job.seconds}s`;
      if (GW.showResults) GW.showResults(job);
      GW.setBusy(false);
    } else if (job.status === "error") {
      clearInterval(timer);
      status.textContent = "Error: " + job.error;
      GW.setBusy(false);
    }
  }, 700);
};
