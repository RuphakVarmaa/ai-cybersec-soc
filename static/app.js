const feed = document.getElementById("feed");
const btn = document.getElementById("btn-tick");
const auto = document.getElementById("auto");

const els = {
  total: document.getElementById("stat-total"),
  alerts: document.getElementById("stat-alerts"),
  blocked: document.getElementById("stat-blocked"),
  risk: document.getElementById("stat-risk"),
  level: document.getElementById("stat-level"),
};

function rowHtml(e) {
  return `
    <tr>
      <td>${e.ts.replace("T", " ").replace("Z", "")}</td>
      <td>${e.src_ip} → ${e.dst_ip}</td>
      <td>${e.user}</td>
      <td>${e.log_message}</td>
      <td>${e.attack_type}</td>
      <td class="level-${e.risk_level}">${e.risk_score}</td>
      <td><span class="action ${e.action}">${e.action}</span></td>
    </tr>`;
}

async function tick() {
  const res = await fetch("/api/tick");
  const e = await res.json();
  feed.insertAdjacentHTML("afterbegin", rowHtml(e));
  while (feed.rows.length > 50) feed.deleteRow(feed.rows.length - 1);

  const stats = await (await fetch("/api/stats")).json();
  els.total.textContent = stats.total;
  els.alerts.textContent = stats.alerts;
  els.blocked.textContent = stats.blocked;
  els.risk.textContent = e.risk_score;
  els.level.textContent = e.risk_level;
  els.risk.className = `level-${e.risk_level}`;
}

btn.addEventListener("click", tick);

let timer = null;
function syncAuto() {
  if (auto.checked && !timer) timer = setInterval(tick, 2000);
  if (!auto.checked && timer) { clearInterval(timer); timer = null; }
}
auto.addEventListener("change", syncAuto);
syncAuto();
tick();
