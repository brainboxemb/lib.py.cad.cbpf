# Change 0155 — Historical navigation size experiment

Independent Pages preview experiment under #366. No stable or permanent
publication changes. Published baseline gh-pages 7f6db35a has 3,594 files,
2,284 HTML files and 5,434,214,180 raw logical bytes (4,972,265,831 HTML).
Median HTML is 2,820,353 bytes. The published Box page contains roughly
945k characters of sidebar before its article, with 590 occurrences of
historical step links. These are stored byte counts, not network transfer.

## Design and checkpoints

1. Use pinned Hextra 0.13.0 sidebar.exclude and Hugo cascade path matching.
   Hide nested historical step detail entries from the shared sidebar,
   while leaving historical step roots, current API/specifications and PR
   preview navigation present. No custom theme, generator or source changes.
2. Render actual Pages preview using the existing workflow. Compare raw
   HTML bytes and navigation against published baseline at the same evidence
   revision. Check step roots, historical API and specification URLs, active
   API/specification links, breadcrumbs and search index retention. Verify
   no page or evidence was removed and the historical step root still links
   to its detail views. If routes are hidden from the sidebar unintentionally
   or no longer reachable through content navigation, revise before acceptance.
3. Evaluate the usability tradeoff: historic details accessed from their
   step landing and content links rather than the shared expanded tree.
   Retain full current API and specification navigation. No merge or main
   deployment before reviewing actual preview and the navigation tradeoff.

The published site uses pinned Hugo 0.169.0 and Hextra 0.13.0. Hextra's
sidebar template filters children by Params.sidebar.exclude before recursion.
This experiment does not remove pages, change evidence provenance, change
qualification or claim an unmeasured speedup. It is separate from #427.
