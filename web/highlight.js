
// Shows a 23-letter site: mismatching bases in red, the PAM in blue.
window.GW = window.GW || {};

GW.highlight = function (guide, site) {
  let html = "";
  for (let i = 0; i < site.length; i++) {
    const ch = site[i];
    if (i >= guide.length) html += `<span class="pam">${ch}</span>`;
    else if (ch !== guide[i]) html += `<span class="mm">${ch}</span>`;
    else html += ch;
  }
  return `<span class="site">${html}</span>`;
};
