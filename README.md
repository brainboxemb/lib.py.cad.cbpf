# Step0040 — SolidCraft 0.53 runtime qualification

This independent snapshot upgrades the accepted source-first Forge and
embedded connector from SolidCraft 0.50.0 to 0.53.0, using the immutable
CAD runtime v0.3.10. The consumer modeling API and application API are
unchanged. Previous snapshots retain their original runtime.

The first qualification deliberately retains the S39 chamfer flip
restriction. Native orientation must be proven independently before
enabling the option. See design-log.md and change 0064.
