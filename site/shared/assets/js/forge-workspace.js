/* Current CBPF workspace only: independent panes and persistent split. */
(() => {
  "use strict";
  const workspace = document.querySelector("[data-forge-workspace]");
  if (!workspace) return;
  const divider = workspace.querySelector("[data-forge-divider]");
  if (!divider) return;

  const key = "cbpf-workspace-pane-share-v1";
  const clamp = (value) => Math.min(75, Math.max(25, value));
  let share = 50;
  let drag = null;

  function apply(value, save) {
    share = clamp(value);
    workspace.style.setProperty("--forge-workspace-left", share + "fr");
    workspace.style.setProperty("--forge-workspace-right", (100 - share) + "fr");
    divider.setAttribute("aria-valuenow", String(Math.round(share)));
    if (save) {
      try {
        localStorage.setItem(key, String(share));
      } catch {
        // Storage is optional; the workspace remains usable.
      }
    }
  }

  try {
    const stored = localStorage.getItem(key);
    if (stored !== null && Number.isFinite(Number(stored))) {
      share = clamp(Number(stored));
    }
  } catch {
    // Default split works when storage is disabled.
  }
  apply(share, false);
  divider.hidden = false;
  workspace.classList.add("forge-workspace-adjustable");

  divider.addEventListener("pointerdown", (event) => {
    if (event.button !== 0 || drag !== null) return;
    const width = workspace.getBoundingClientRect().width - divider.offsetWidth;
    if (width <= 0) return;
    drag = { id: event.pointerId, x: event.clientX, share, width };
    divider.setPointerCapture(event.pointerId);
    divider.focus();
    event.preventDefault();
  });
  divider.addEventListener("pointermove", (event) => {
    if (drag === null || event.pointerId !== drag.id) return;
    apply(drag.share + ((event.clientX - drag.x) / drag.width) * 100, false);
  });
  function finish(event) {
    if (drag === null || event.pointerId !== drag.id) return;
    drag = null;
    apply(share, true);
  }
  divider.addEventListener("pointerup", finish);
  divider.addEventListener("pointercancel", finish);
  divider.addEventListener("lostpointercapture", finish);
  divider.addEventListener("dblclick", () => apply(50, true));
  divider.addEventListener("keydown", (event) => {
    const values = {
      ArrowLeft: share - 2,
      ArrowRight: share + 2,
      Home: 25,
      End: 75,
    };
    if (!Object.hasOwn(values, event.key)) return;
    event.preventDefault();
    apply(values[event.key], true);
  });

  // Select a related record without navigating away from the model.
  const relatedPane = workspace.querySelector("[data-forge-related-pane]");
  const recordPicker = workspace.querySelector("[data-forge-record-picker]");
  if (relatedPane && recordPicker) {
    const select = recordPicker.querySelector("select");
    const records = new Map();
    for (const record of relatedPane.querySelectorAll("[data-workspace-record]")) {
      records.set(record.id, record);
      select.add(new Option(record.dataset.workspaceRecord, record.id));
    }
    recordPicker.hidden = records.size === 0;

    function selectRecord(id, scroll) {
      const record = records.get(id);
      select.value = record ? id : "";
      if (record) record.open = true;
      if (!scroll) return;
      if (getComputedStyle(relatedPane).overflowY === "visible") {
        (record || recordPicker).scrollIntoView({ block: "start" });
      } else if (record) {
        relatedPane.scrollTop += record.getBoundingClientRect().top
          - relatedPane.getBoundingClientRect().top - recordPicker.offsetHeight - 16;
      } else {
        relatedPane.scrollTop = 0;
      }
    }

    function restoreRecord() {
      const id = location.hash.slice(1);
      if (!id || records.has(id)) selectRecord(id, true);
    }
    function navigateRecord(id) {
      const url = new URL(location.href);
      url.hash = id;
      if (url.href !== location.href) history.pushState(null, "", url);
      selectRecord(id, true);
    }
    select.addEventListener("change", () => navigateRecord(select.value));
    relatedPane.addEventListener("click", (event) => {
      const link = event.target.closest("[data-forge-record-link]");
      if (!link || event.button !== 0 || event.ctrlKey || event.metaKey ||
          event.shiftKey || event.altKey) return;
      const id = link.hash.slice(1);
      if (!records.has(id)) return;
      event.preventDefault();
      navigateRecord(id);
    });
    window.addEventListener("popstate", restoreRecord);
    window.addEventListener("hashchange", restoreRecord);
    if (location.hash) restoreRecord();
  }

  const picker = document.querySelector("[data-forge-workspace-picker]");
  if (picker) {
    picker.hidden = false;
    picker.addEventListener("submit", (event) => {
      event.preventDefault();
      const slug = picker.elements.example.value;
      if (slug) location.assign(new URL("../" + encodeURIComponent(slug) + "/", document.baseURI));
    });
  }
})();
