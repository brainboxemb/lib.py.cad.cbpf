// Read-only inline History experiment: reconstruct only verified exact bytes.
(async () => {
  const entry = document.getElementById("history-storage-entry");
  const status = document.getElementById("history-storage-status");
  try {
    const digest = entry.dataset.sha256;
    const size = Number(entry.dataset.bytes);
    const compressedSize = Number(entry.dataset.compressedBytes);
    const prefix = "data:application/gzip;base64,";
    const href = document.getElementById("history-storage-download").getAttribute("href");
    if (!/^[a-f0-9]{64}$/.test(digest) ||
        !Number.isSafeInteger(size) || size <= 0 ||
        !Number.isSafeInteger(compressedSize) || compressedSize <= 0 ||
        !href.startsWith(prefix)) {
      throw new Error("Invalid History inline descriptor");
    }
    const encoded = href.slice(prefix.length);
    if (encoded.length !== Math.ceil(compressedSize / 3) * 4 ||
        !/^[A-Za-z0-9+/]+={0,2}$/.test(encoded)) {
      throw new Error("Invalid History encoded length");
    }
    const binary = atob(encoded);
    if (binary.length !== compressedSize) throw new Error("History compressed length differs");
    const compressed = Uint8Array.from(binary, byte => byte.charCodeAt(0));
    const stream = new Blob([compressed]).stream().pipeThrough(new DecompressionStream("gzip"));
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
