/* planetc mockup runtime (D-423) — semantic actions on real DOM elements, one reducer state, one reflect.
   No coordinate map: every control is an element with `data-act`; the browser hit-tests it. */
(function () {
  "use strict";
  const GRAPH = /*__GRAPH__*/{ edges: [], tabbar: {} };
  const PANELS = ["6G","6H","6I","6J","6K","6L","6M","6N","6O","6P","6Q","6R","6S","6T","6U","6V","6Y","6W","6X","6Z"];
  const SHEET = ["6A","6B","6C","6D","6E","6F"];
  const GORDER = ["camera", "comment", "score"];
  const UNITS = ["day", "week", "month", "year"];
  const DURATIONS = ["15 min", "30 min", "45 min", "1 hr", "2 hr"];
  const DAY_NAMES = ["mon", "tues", "wed", "thurs", "fri", "sat", "sun"];
  const DAY_INITIALS = ["M", "T", "W", "T", "F", "S", "S"];
  const SWATCHES = ["#DBAD8B","#6196BD","#4C9690","#50976F","#88A85D","#8F75B6","#B0739E","#B9687B","#CE956C","#C38A50"];
  const SWATCH_POS = [[162,127],[194,127],[226,127],[258,127],[290,127],[146,161],[178,161],[210,161],[242,161],[274,161]];
  const stage = document.getElementById("stage");
  const nameEl = document.getElementById("hname");
  let S, history;
  function fresh() {
    return { screen: null, choice: null, gates: [], penalty: "all lost", goalUnit: "week",
             duration: "30 min", durationFrom: "6I", timeMode: "one time", due: true,
             streak: false, specificDays: false, days: [0, 2], goalCount: 1,
             customDay: false, customPct: true };
  }
  function resetChoices() {
    const keep = S ? S.screen : null;
    S = fresh(); S.screen = keep;
  }
  const screenEl = id => document.querySelector(`.section[data-id="${id}"], .screen[data-id="${id}"]`);

  // ---- colour: derived from the sheetPlan orange, mapped to the chosen swatch by the same mixes ----
  const ORG = [0xDB, 0xAD, 0x8B];
  const TARGETS = [[0, 0, 0], [0x2A, 0x0A, 0x0D], [0x30, 0x26, 0x1F]];
  const hex2 = h => [parseInt(h.slice(1,3),16), parseInt(h.slice(3,5),16), parseInt(h.slice(5,7),16)];
  const toHex = (r,g,b) => "#" + [r,g,b].map(v => Math.max(0,Math.min(255,Math.round(v))).toString(16).padStart(2,"0")).join("").toUpperCase();
  function mapColour(hex) {
    if (!S || !S.choice) return hex;
    const c = hex2(hex), ch = hex2(S.choice);
    const rr = [c[0]/ORG[0], c[1]/ORG[1], c[2]/ORG[2]];
    if (Math.max(...rr) - Math.min(...rr) < 0.055 && Math.max(...rr) <= 1.06) {
      const s = (rr[0]+rr[1]+rr[2])/3;
      return toHex(ch[0]*s, ch[1]*s, ch[2]*s);
    }
    for (const T of TARGETS) {
      const d = [T[0]-ORG[0], T[1]-ORG[1], T[2]-ORG[2]];
      const den = d[0]*d[0] + d[1]*d[1] + d[2]*d[2];
      let a = ((c[0]-ORG[0])*d[0] + (c[1]-ORG[1])*d[1] + (c[2]-ORG[2])*d[2]) / den;
      a = Math.max(0, Math.min(1, a));
      const p = [ORG[0]+d[0]*a, ORG[1]+d[1]*a, ORG[2]+d[2]*a];
      if (Math.max(Math.abs(p[0]-c[0]), Math.abs(p[1]-c[1]), Math.abs(p[2]-c[2])) <= 2.5) {
        return toHex(ch[0] + (T[0]-ch[0])*a, ch[1] + (T[1]-ch[1])*a, ch[2] + (T[2]-ch[2])*a);
      }
    }
    return hex;
  }
  function recolour(el) {
    if (!el || !el.getAttribute) return;
    if (el.classList && el.classList.contains("act")) return;
    if (el.tagName === "circle" && el.getAttribute("r") === "14") return;  // swatch discs keep their colours
    for (const attr of ["fill", "stroke", "stop-color"]) {
      const v = el.getAttribute(attr);
      if (v && /^#[0-9a-fA-F]{6}$/.test(v)) {
        const key = "data-orig-" + attr;
        if (!el.getAttribute(key)) el.setAttribute(key, v);
        el.setAttribute(attr, mapColour(el.getAttribute(key)));
      }
    }
    const st = el.getAttribute("style");
    if (st && st.includes("#")) {
      if (!el.getAttribute("data-orig-style")) el.setAttribute("data-orig-style", st);
      el.setAttribute("style", el.getAttribute("data-orig-style").replace(/#[0-9a-fA-F]{6}/g, c => mapColour(c)));
    }
  }

  function dayLabel(days) {
    const ds = [...days].sort((a, b) => a - b);
    if (!ds.length) return "—";
    if (ds.length < 3) return ds.map(i => DAY_NAMES[i]).join(", ");
    return ds.map(i => DAY_INITIALS[i]).join(" ");
  }
  const repeatScreen = () => S.specificDays ? "6L" : "6M";
  function timeFieldValue() {
    let v;
    if (S.timeMode === "repeat") {
      if (!S.specificDays) v = `${S.goalCount || 1}x per ${S.goalUnit}`;
      else v = dayLabel(S.days);
    } else {
      v = S.due ? "Dec 8 · 11:59 pm" : "anytime";
    }
    if (S.streak) v = "\uD83D\uDD25 " + v;
    return v;
  }

  // ---- the one place every choice is reflected on the drawings ----
  function rowByLabel(sc, prefix) {
    if (!sc) return null;
    for (const row of sc.querySelectorAll(".prow")) {
      const lab = row.querySelector(".lab, .lab-left");
      if (lab && lab.textContent.trim().startsWith(prefix)) return row;
    }
    return null;
  }
  function reflect() {
    if (!S || !S.screen) return;
    stage.querySelectorAll(".screen svg *, .screen .panel *").forEach(recolour);
    // the selection ring follows the chosen swatch on 6A / 6B
    const idx = S.choice ? SWATCHES.indexOf(S.choice) : (S.screen === "6A" ? 0 : 8);
    for (const sid of ["6A", "6B"]) {
      const sc = screenEl(sid); if (!sc) continue;
      const ring = sc.querySelector('circle[r="18"]');
      if (ring && idx >= 0) { ring.setAttribute("cx", SWATCH_POS[idx][0]); ring.setAttribute("cy", SWATCH_POS[idx][1]); }
    }
    // sheet rows
    for (const sid of SHEET) {
      const sc = screenEl(sid); if (!sc) continue;
      const gateRow = rowByLabel(sc, "Gate?");
      if (gateRow) { const v = gateRow.querySelector(".muted"); if (v) { v.textContent = S.gates.length ? S.gates.join(" ") : "select"; v.style.fontSize = S.gates.length >= 3 ? "17px" : ""; v.style.lineHeight = S.gates.length >= 3 ? "23px" : ""; } }
      const timeRow = rowByLabel(sc, "Time?");
      if (timeRow) { const v = timeRow.querySelector(".muted"); if (v) v.textContent = timeFieldValue(); }
    }
    // gates: chosen pills on 6U/6V/6Y and darkened options on 6W/6X/6R
    for (const [sid, n] of [["6U",1],["6V",2],["6Y",3]]) {
      const sc = screenEl(sid); if (!sc) continue;
      sc.querySelectorAll(".pill.fill:not(.muted) span").forEach((sp, i) => { sp.textContent = S.gates[i] || GORDER[i]; });
    }
    for (const sid of ["6W","6X","6R"]) {
      const sc = screenEl(sid); if (!sc) continue;
      const spans = [...sc.querySelectorAll(".prow span")].filter(sp => sp.className.includes("opt-line")
        || sp.className.includes(" off") || GORDER.includes(sp.textContent.trim()));
      spans.forEach((sp, i) => {
        const w = GORDER[i]; if (!w) return;
        sp.textContent = w;
        sp.className = S.gates.includes(w) && sid !== "6R" ? "opt-line off" : "opt-line";
      });
    }
    // repeat panel: Goal unit and Penalty word
    const m = screenEl("6M");
    if (m) {
      const goal = rowByLabel(m, "Goal");
      if (goal) {
        const c = goal.querySelector('[data-role="goal-count"]');
        if (c) c.textContent = `${S.goalCount || 1}x`;
        const u = goal.querySelector('[data-role="goal-unit"]');
        if (u) u.textContent = S.goalUnit;
      }
      const pen = rowByLabel(m, "Penalty");
      if (pen) { const v = pen.querySelector(".pills .muted"); if (v) v.textContent = S.penalty + " ▾"; }
    }
    const o = screenEl("6O");
    if (o) {
      const v = o.querySelector(".prow .muted");
      if (v) v.textContent = S.goalUnit + " ▾";
      const cur = S.goalCount || 1;
      const up = o.querySelector('[data-role="goal-up"]');
      const mid = o.querySelector('[data-role="goal-cur"]');
      const dn = o.querySelector('[data-role="goal-down"]');
      if (up) up.textContent = cur < 7 ? String(cur + 1) : "";
      if (mid) mid.textContent = String(cur);
      if (dn) dn.textContent = cur > 1 ? String(cur - 1) : "";
    }
    const p6 = screenEl("6P");
    if (p6) {
      [...p6.querySelectorAll(".prow .opt-centre")].forEach((sp, i) => {
        if (UNITS[i]) { sp.textContent = UNITS[i]; sp.style.opacity = UNITS[i] === S.goalUnit ? "0.45" : ""; }
      });
    }
    // duration row on both time panels; chosen duration in 6T
    for (const sid of ["6H","6I"]) {
      const sc = screenEl(sid); if (!sc) continue;
      const row = rowByLabel(sc, "Duration");
      if (row) { const v = row.querySelector(".pill, .muted"); if (v) v.textContent = S.duration; }
    }
    const t6 = screenEl("6T");
    if (t6) { [...t6.querySelectorAll(".prow .opt-centre")].forEach((sp, i) => { if (DURATIONS[i]) { sp.textContent = DURATIONS[i]; sp.style.opacity = DURATIONS[i] === S.duration ? "0.45" : ""; } }); }
    // segment sel on time/repeat panels
    for (const sid of ["6H","6I","6L","6M"]) {
      const sc = screenEl(sid); if (!sc) continue;
      const seg = sc.querySelector(".segsel"); if (seg) seg.classList.toggle("right", S.timeMode === "repeat");
    }
    // custom penalty switches on 6S
    const s6 = screenEl("6S");
    if (s6) {
      const sws = s6.querySelectorAll(".sw");
      if (sws[0]) sws[0].className = "sw" + (S.customDay ? " on" : "");
      if (sws[1]) sws[1].className = "sw" + (S.customPct ? " on" : "");
    }
    // penalty options: chosen darkened on 6N
    const n6 = screenEl("6N");
    if (n6) { [...n6.querySelectorAll(".prow .opt-centre")].forEach(sp => { sp.style.opacity = sp.textContent.trim() === S.penalty ? "0.45" : ""; }); }
    // repeat panels: the Days value and the Streak switch in its separate box
    const l6 = screenEl("6L");
    if (l6) {
      const daysRow = rowByLabel(l6, "Days");
      if (daysRow) { const v = daysRow.querySelector(".pill"); if (v) v.textContent = dayLabel(S.days); }
    }
    for (const sid of ["6L", "6M"]) {
      const sc = screenEl(sid); if (!sc) continue;
      // two switches on these screens: the Specific day(s)? row and the Streak box — each drives its own
      const specRow = rowByLabel(sc, "Specific");
      const specSw = specRow && specRow.querySelector(".sw");
      if (specSw) specSw.className = "sw" + (S.specificDays ? " on" : "");
      const streakRow = rowByLabel(sc, "Streak");
      const streakSw = streakRow && streakRow.querySelector(".sw");
      if (streakSw) streakSw.className = "sw" + (S.streak ? " on" : "");
    }
    // the days menu: selected circles and letters
    const z6 = screenEl("6Z");
    if (z6) {
      z6.querySelectorAll("[data-day]").forEach(g => {
        const i = +g.getAttribute("data-day");
        const sel = S.days.includes(i);
        const c = g.querySelector("circle"), t = g.querySelector("text");
        if (c) c.setAttribute("stroke", sel ? "#C9C9D2" : "none");
        if (t) t.setAttribute("fill", sel ? "#C9C9D2" : "#70707A");
      });
    }
  }

  // ---- reducer / navigation ----
  function screenExists(id) { return !!stage.querySelector(`.screen[data-id="${id}"]`); }
  function go(id, push) {
    if (!screenExists(id)) return;
    const cur = S.screen;
    if (id === "6A" && !PANELS.includes(cur) && !["6A","6B"].includes(cur)) resetChoices();
    if (push && cur && cur !== id) history.push(cur);
    S.screen = id;
    stage.querySelectorAll(".screen").forEach(s => s.classList.toggle("on", s.dataset.id === id));
    nameEl.textContent = id;
    reflect();
    document.getElementById("back").disabled = history.length === 0;
  }
  function goBack() {
    const prev = history.pop();
    if (prev) go(prev, false);
    else document.getElementById("back").disabled = true;
  }
  function doAct(action) {
    if (!action) return;
    if (action.startsWith("sheet:")) {
      const w = action.slice(6);
      if (w === "gate") {
        const n = S.gates.length;
        go(n === 0 ? "6Q" : n === 1 ? "6U" : n === 2 ? "6V" : "6Y", true);
      } else if (w === "time") {
        if (S.timeMode === "repeat") go(S.specificDays ? "6L" : "6M", true);
        else go(S.due ? "6I" : "6H", true);
      }
      else if (w === "charge") go("6G", true);
      else if (w === "description") go("6E", true);
      else if (w === "title") go("6C", true);
      return;
    }
    const [verb, ...rest] = action.split(":");
    const arg = rest.join(":");
    switch (verb) {
      case "goto": go(arg, true); break;
      case "tab": { const t = (GRAPH.tabbar || {})[arg]; if (t) go(t, true); } break;
      case "continue": {
        const e = (GRAPH.edges || []).find(e => e.from === S.screen && e.trigger === "continue");
        if (e) go(e.to, true);
      } break;
      case "back": goBack(); break;
      case "swipe-up":
        if (S.screen === "7A" || S.screen === "7B") go("8A", true);
        else if (S.screen === "8A") go("8B", true);
        else if (S.screen === "8B") go("8C", true);
        break;
      case "save": go("7A", true); break;
      case "colour":
        S.choice = arg; go("6B", S.screen !== "6B"); break;
      case "new-plan": resetChoices(); history = []; go("6A", false); break;
      case "panel-outside":
        if (S.screen === "6S") { S.penalty = "custom"; go(repeatScreen(), true); }
        else if (S.screen === "6Z") go(repeatScreen(), true);
        else go(S.choice ? "6B" : "6A", true);
        break;
      case "gate-select": {
        const n = S.gates.length;
        go(n === 0 ? "6R" : n === 1 ? "6W" : n === 2 ? "6X" : "6Y", true);
      } break;
      case "gate-pick": {
        if (S.gates.includes(arg)) break;             // already chosen: nothing changes
        S.gates.push(arg);
        const n = S.gates.length;
        go(n === 1 ? "6U" : n === 2 ? "6V" : "6Y", true);
      } break;
      case "gate-remove": {
        const i = +arg;
        if (Number.isInteger(i) && i >= 0 && i < S.gates.length) S.gates.splice(i, 1);
        const n = S.gates.length;
        go(n === 0 ? "6Q" : n === 1 ? "6U" : n === 2 ? "6V" : "6Y", true);
      } break;
      case "duration": S.duration = arg; go(S.durationFrom || "6I", true); break;
      case "open-duration": S.durationFrom = S.screen === "6H" ? "6H" : "6I"; go("6T", true); break;
      case "penalty": S.penalty = arg; go(arg === "custom" ? "6S" : repeatScreen(), true); break;
      case "open-penalty": go("6N", true); break;
      case "open-goal": go("6O", true); break;
      case "open-units": go("6P", true); break;
      case "unit": S.goalUnit = arg; go("6M", true); break;
      case "goal-count": {
        const cur = S.goalCount || 1;
        S.goalCount = arg === "up" ? Math.min(7, cur + 1) : Math.max(1, cur - 1);
        reflect(); break;
      }
      case "time-mode":
        S.timeMode = arg === "repeat" ? "repeat" : "one time";
        go(S.timeMode === "repeat" ? repeatScreen() : (S.due ? "6I" : "6H"), false); break;
      case "toggle-due": S.due = !S.due; go(S.due ? "6I" : "6H", false); break;
      case "toggle-specific":
        if (S.specificDays) {
          S.specificDays = false;
          go("6M", false);
        } else if (!S.days.length) {
          // no day selected yet: open the days menu; the toggle turns on with the first day
          S.specificDays = false;
          go("6Z", true);
        } else {
          S.specificDays = true;
          go("6L", false);
        }
        break;
      case "open-days": go("6Z", true); break;
      case "day-toggle": {
        const i = +arg;
        if (S.days.includes(i)) S.days = S.days.filter(x => x !== i);
        else S.days.push(i);
        if (!S.days.length) {
          // an empty selection turns Specific day(s)? off and the form returns to Goal
          S.specificDays = false;
          if (history[history.length - 1] === "6L") history.pop();
          if (S.screen === "6Z" || S.screen === "6L") go("6M", false);
        } else if (S.screen === "6Z") {
          S.specificDays = true;
        }
        reflect(); break;
      }
      case "toggle-streak": S.streak = !S.streak; reflect(); break;
      case "toggle-custom-day": S.customDay = !S.customDay; reflect(); break;
      case "toggle-custom-pct": S.customPct = !S.customPct; reflect(); break;
      case "prompt": go(S.screen === "15F" ? "15A" : "15B", true); break;
      case "today": break;
      case "plan-row": go("14B", true); break;
      case "details": go("14C", true); break;
    }
  }

  document.addEventListener("click", ev => {
    const el = ev.target.closest && ev.target.closest("[data-act]");
    if (!el) return;
    ev.stopPropagation();
    try { doAct(el.getAttribute("data-act")); }
    catch (err) { console.error("mockup action failed", el.getAttribute("data-act"), err); }
  });
  window.__mock = { state: () => S, doAct };
  document.getElementById("back").addEventListener("click", goBack);
  document.getElementById("home").addEventListener("click", ev => { ev.preventDefault(); location.href = "/"; });
  addEventListener("keydown", e => {
    if (e.key === "Escape" || e.key === "Backspace") { e.preventDefault(); goBack(); }
  });
  function seedStateFor(id) {
    if (id === "6H") S.due = false;
    if (id === "6L" || id === "6Z") { S.timeMode = "repeat"; S.specificDays = true; }
    if (["6M", "6N", "6O", "6P", "6S"].includes(id)) { S.timeMode = "repeat"; S.specificDays = false; }
    if (id === "6S") S.penalty = "custom";
    if (id === "6U" || id === "6W") S.gates = ["camera"];
    if (id === "6V" || id === "6X") S.gates = ["camera", "comment"];
    if (id === "6Y") S.gates = ["camera", "comment", "score"];
    if (id === "6Q" || id === "6R") S.gates = [];
  }
  S = fresh(); history = [];
  const start = new URLSearchParams(location.search).get("s") || "0A";
  const validStart = screenExists(start);
  if (validStart) seedStateFor(start);
  go(validStart ? start : "0A", false);
  // the Goal wheel also answers the mouse wheel
  stage.addEventListener("wheel", ev => {
    if (S.screen !== "6O") return;
    ev.preventDefault();
    doAct(ev.deltaY < 0 ? "goal-count:up" : "goal-count:down");
  }, { passive: false });
})();
