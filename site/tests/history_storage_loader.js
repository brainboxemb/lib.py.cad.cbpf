// Experimental reader: only reconstruct exact, trusted Hugo HTML.
(async () => {
  const entry = document.getElementById("history-storage-entry");
  const status = document.getElementById("history-storage-status");
  try {
    const digest = entry.dataset.sha256;
    const size = Number(entry.dataset.bytes);
    const url = new URL(entry.dataset.object, location.href);
    if (!/^[a-f0-9]{64}$/.test(digest) ||
        !Number.isSafeInteger(size) || size <= 0 ||
        url.origin !== location.origin ||
        !url.pathname.endsWith("/_history_storage/" + digest + ".bin")) {
      throw new Error("Invalid History object descriptor");
    }
    const response = await fetch(url, {
      mode: "same-origin", credentials: "same-origin", redirect: "error"
    });
    if (!response.ok || !response.body) throw new Error("History object unavailable");
    const stream = response.body.pipeThrough(new DecompressionStream("gzip"));
    const reader = stream.getReader();
    const raw = new Uint8Array(size);
    let offset = 0;
    for (;;) {
      const {done, value} = await reader.read();
      if (done) break;
      if (offset + value.length > size) {
        await reader.cancel();
        throw new Error("History object exceeds its expected length");
      }
      raw.set(value, offset);
      offset += value.length;
    }
    if (offset !== size) throw new Error("History object length differs");
    const hash = new Uint8Array(await crypto.subtle.digest("SHA-256", raw));
    const actual = Array.from(hash, byte => byte.toString(16).padStart(2, "0")).join("");
    if (actual !== digest) throw new Error("History object digest mismatch");
    const original = new TextDecoder("utf-8", {fatal: true}).decode(raw);
    // Retain the original URL and parse the verified HTML as a full document,
    // including the existing Hextra assets, links and scripts.
    const fragment = location.hash;
    document.open();
    document.write(original);
    document.close();
    if (fragment) {
      const scroll = () => {
        try {
          document.getElementById(decodeURIComponent(fragment.slice(1)))?.scrollIntoView();
        } catch {
          // A malformed external fragment is not a document-load failure.
        }
      };
      if (document.readyState === "complete") scroll();
      else window.addEventListener("load", scroll, {once: true});
    }
  } catch (error) {
    status.textContent = "History page could not be loaded: " + error.message;
  }
})();
