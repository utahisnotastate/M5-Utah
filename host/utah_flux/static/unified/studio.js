/* Utah Studio unified shell */

const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => [...document.querySelectorAll(sel)];

let ws = null;
let flashBusy = false;

function logTo(el, text, level = "info") {
  if (!el) return;
  const line = document.createElement("div");
  line.className = `log-line ${level}`;
  line.textContent = `[${new Date().toLocaleTimeString()}] ${text}`;
  el.appendChild(line);
  el.scrollTop = el.scrollHeight;
}

function hubLog(text, level = "info") {
  logTo($("#hub-log"), text, level);
}

function setPanel(name) {
  $$(".panel").forEach((p) => p.classList.remove("active"));
  $$(".nav-item").forEach((n) => n.classList.remove("active"));
  const panel = $(`#panel-${name}`);
  const nav = $(`.nav-item[data-panel="${name}"]`);
  if (panel) panel.classList.add("active");
  if (nav) nav.classList.add("active");
  if (name === "deploy") refreshProjects();
}

async function refreshStatus() {
  try {
    const res = await fetch("/api/status");
    const data = await res.json();
    $("#stat-link").textContent = data.linked ? "Online" : "Offline";
    $("#stat-port").textContent = data.port ? `Port ${data.port}` : "No COM port";
    $("#stat-units").textContent = String((data.units || []).length);
    $("#stat-watchdog").textContent = data.watchdog ? "On" : "Off";
    $("#stat-watchdog-file").textContent = data.watchdog_last || "—";
    $("#watchdog-toggle").checked = !!data.watchdog;
    if (data.flash?.busy) {
      $("#stat-flash").textContent = "Flashing…";
      flashBusy = true;
    } else if (data.flash?.ok) {
      $("#stat-flash").textContent = "OK";
    } else {
      $("#stat-flash").textContent = flashBusy ? "Flashing…" : "Ready";
    }
    renderUnits(data.units || []);
  } catch (e) {
    hubLog(`Status error: ${e}`, "error");
  }
}

function renderUnits(units) {
  const grid = $("#discovery-grid");
  if (!grid) return;
  if (!units.length) {
    grid.innerHTML = '<p class="hint">Connect hardware to see units.</p>';
    return;
  }
  grid.innerHTML = units
    .map(
      (u) => `
    <div class="unit-chip">
      <strong>${u.unit || u.unit_id || "UNIT"}</strong>
      <span>0x${(u.hex_address ?? 0).toString(16)}</span>
    </div>`
    )
    .join("");
}

async function refreshProjects() {
  const list = $("#project-list");
  if (!list) return;
  try {
    const res = await fetch("/api/projects");
    const data = await res.json();
    const files = data.projects || [];
    if (!files.length) {
      list.innerHTML = "<li><span>No projects yet — use Build or save to projects/</span></li>";
      return;
    }
    list.innerHTML = files
      .map(
        (f) => `
      <li>
        <span>${f}</span>
        <button class="btn btn-primary btn-deploy" data-file="${f}">Deploy</button>
      </li>`
      )
      .join("");
    $$(".btn-deploy").forEach((btn) => {
      btn.onclick = () => deployFile(btn.dataset.file);
    });
  } catch (e) {
    list.innerHTML = `<li><span>Error: ${e}</span></li>`;
  }
}

async function deployFile(file) {
  hubLog(`Deploying ${file}…`);
  const res = await fetch("/api/deploy", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ file }),
  });
  const data = await res.json();
  if (data.ok) hubLog(`Deployed ${file}`, "ok");
  else hubLog(`Deploy failed: ${data.error || "unknown"}`, "error");
}

async function connectDevice() {
  const res = await fetch("/api/connect", { method: "POST" });
  const data = await res.json();
  if (data.ok) hubLog(`Linked on ${data.port}`, "ok");
  else hubLog("No device found — plug in USB (VID 303A)", "error");
  refreshStatus();
}

async function startFlash() {
  if (flashBusy) return;
  flashBusy = true;
  $("#stat-flash").textContent = "Flashing…";
  logTo($("#flash-log"), "Starting flash…");
  hubLog("Firmware flash started");
  const res = await fetch("/api/flash", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
  const data = await res.json();
  if (!data.ok) {
    flashBusy = false;
    logTo($("#flash-log"), data.error || "Flash failed", "error");
    hubLog(data.error || "Flash failed", "error");
    refreshStatus();
  }
}

async function setWatchdog(enable) {
  const res = await fetch("/api/watchdog", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ enable }),
  });
  const data = await res.json();
  if (!data.ok) {
    logTo($("#watchdog-log"), data.error || "Failed", "error");
    $("#watchdog-toggle").checked = false;
  }
  refreshStatus();
}

function connectHub() {
  const proto = location.protocol === "https:" ? "wss" : "ws";
  ws = new WebSocket(`${proto}://${location.host}/ws/hub`);
  ws.onopen = () => hubLog("Hub connected", "ok");
  ws.onclose = () => {
    hubLog("Hub disconnected — retrying…", "error");
    setTimeout(connectHub, 2000);
  };
  ws.onmessage = (ev) => {
    let msg;
    try {
      msg = JSON.parse(ev.data);
    } catch {
      return;
    }
    if (msg.type === "link") {
      $("#stat-link").textContent = msg.linked ? "Online" : "Offline";
      $("#stat-port").textContent = msg.port ? `Port ${msg.port}` : "No COM port";
      if (msg.linked) hubLog(`Device linked: ${msg.port}`, "ok");
    }
    if (msg.type === "flash_log") {
      logTo($("#flash-log"), msg.message, msg.level === "error" ? "error" : msg.level === "ok" ? "ok" : "info");
    }
    if (msg.type === "flash_done") {
      flashBusy = false;
      $("#stat-flash").textContent = msg.ok ? "OK" : "Failed";
      hubLog(msg.ok ? "Flash complete" : `Flash failed: ${msg.error}`, msg.ok ? "ok" : "error");
      refreshStatus();
    }
    if (msg.type === "watchdog_log") {
      logTo($("#watchdog-log"), msg.message);
      hubLog(msg.message);
    }
    if (msg.type === "discovery") {
      refreshStatus();
      hubLog(`Discovery: ${msg.data?.unit || JSON.stringify(msg.data)}`, "ok");
    }
    if (msg.type === "serial") {
      hubLog(msg.data);
    }
    if (msg.type === "agent") {
      logTo($("#vibe-log"), msg.data);
      hubLog(msg.data);
    }
  };
}

function sendVibe() {
  const intent = $("#vibe-text").value.trim();
  if (!intent || !ws || ws.readyState !== WebSocket.OPEN) return;
  ws.send(JSON.stringify({ type: "vibe_request", intent }));
  logTo($("#vibe-log"), `You: ${intent}`);
  $("#vibe-text").value = "";
}

$$(".nav-item").forEach((btn) => {
  btn.onclick = () => setPanel(btn.dataset.panel);
});

$$("[data-goto]").forEach((btn) => {
  btn.onclick = () => setPanel(btn.dataset.goto);
});

$("#btn-connect")?.addEventListener("click", connectDevice);
$("#btn-flash")?.addEventListener("click", startFlash);
$("#btn-flash-quick")?.addEventListener("click", () => {
  setPanel("flash");
  startFlash();
});
$("#btn-vibe")?.addEventListener("click", sendVibe);
$("#vibe-text")?.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendVibe();
});
$("#watchdog-toggle")?.addEventListener("change", (e) => setWatchdog(e.target.checked));

connectHub();
refreshStatus();
setInterval(refreshStatus, 8000);
