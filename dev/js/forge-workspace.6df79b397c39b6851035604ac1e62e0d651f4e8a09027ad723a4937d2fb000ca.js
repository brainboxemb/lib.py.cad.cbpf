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

  // Both selections use only records already rendered for this example.
  const relatedPane = workspace.querySelector("[data-forge-related-pane]");
  const recordPicker = workspace.querySelector("[data-forge-record-picker]");
  const primaryPane = workspace.querySelector("[data-forge-primary-pane]");
  const primaryPicker = workspace.querySelector("[data-forge-primary-picker]");
  const modelContent = workspace.querySelector("[data-forge-model-content]");
  const primaryRecord = workspace.querySelector("[data-forge-primary-record]");
  if (relatedPane && recordPicker && primaryPane && primaryPicker && modelContent && primaryRecord) {
    const right = recordPicker.querySelector("select");
    const left = primaryPicker.querySelector("select");
    const records = new Map();
    for (const record of relatedPane.querySelectorAll("[data-workspace-record]")) {
      records.set(record.id, record);
      right.add(new Option(record.dataset.workspaceRecord, record.id));
      left.add(new Option(record.dataset.workspaceRecord, record.id));
    }
    recordPicker.hidden = primaryPicker.hidden = records.size === 0;
    let leftId = "";
    let rightId = "";
    let modelScroll = 0;
    const previousRestoration = history.scrollRestoration;
    history.scrollRestoration = "manual";
    window.addEventListener("pagehide", () => { history.scrollRestoration = previousRestoration; });
    const valid = (id) => records.has(id) ? id : "";

    function selectRight(id) {
      rightId = id;
      right.value = id;
      const record = records.get(id);
      if (record) record.open = true;
      if (getComputedStyle(relatedPane).overflowY === "visible") {
        (record || recordPicker).scrollIntoView({ block: "start" });
      } else if (record) {
        relatedPane.scrollTop += record.getBoundingClientRect().top
          - relatedPane.getBoundingClientRect().top - recordPicker.offsetHeight - 16;
      } else {
        relatedPane.scrollTop = 0;
      }
    }

    function selectLeft(id) {
      if (id === leftId) return;
      if (!leftId) modelScroll = primaryPane.scrollTop;
      leftId = id;
      left.value = id;
      primaryRecord.replaceChildren();
      modelContent.hidden = Boolean(id);
      primaryRecord.hidden = !id;
      if (id) {
        const copy = records.get(id).cloneNode(true);
        copy.removeAttribute("id");
        copy.removeAttribute("data-workspace-record");
        copy.removeAttribute("data-example-verification");
        for (const element of copy.querySelectorAll("[id]")) element.removeAttribute("id");
        copy.open = true;
        primaryRecord.append(copy);
        primaryPane.scrollTop = 0;
      } else {
        primaryPane.scrollTop = modelScroll;
      }
    }

    function restoreRecords() {
      const url = new URL(location.href);
      const nextLeft = valid(url.searchParams.get("left"));
      const nextRight = valid(url.hash.slice(1));
      if (nextLeft !== leftId) selectLeft(nextLeft);
      if (nextRight !== rightId) selectRight(nextRight);
    }

    function navigateRecord(side, id) {
      const url = new URL(location.href);
      if (side === "left") {
        if (id) url.searchParams.set("left", id);
        else url.searchParams.delete("left");
      } else {
        url.hash = id;
      }
      if (url.href !== location.href) history.pushState(null, "", url);
      restoreRecords();
    }

    function followRecord(event, side) {
      const link = event.target.closest("[data-forge-record-link]");
      if (!link || event.button !== 0 || event.ctrlKey || event.metaKey ||
          event.shiftKey || event.altKey) return;
      const id = link.hash.slice(1);
      if (!records.has(id)) return;
      event.preventDefault();
      navigateRecord(side, id);
    }
    right.addEventListener("change", () => navigateRecord("right", right.value));
    left.addEventListener("change", () => navigateRecord("left", left.value));
    relatedPane.addEventListener("click", (event) => followRecord(event, "right"));
    primaryPane.addEventListener("click", (event) => followRecord(event, "left"));
    window.addEventListener("popstate", restoreRecords);
    window.addEventListener("hashchange", restoreRecords);
    restoreRecords();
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
