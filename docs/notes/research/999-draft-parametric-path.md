# Parameter-dependent named Path2D Draft — consumer research

Research only, on the S156 merged tree 95e11a46; no step advance,
product, catalog or production SCPF changes. S156 permanent
acceptance remains separate. Unlike the public trapezoid example,
the clamp uses relative path elements, parameter-derived sketch
coordinates, a derived neutral-plane expression, and angle from
cadmath.atan(dimensionless ratio) (degrees). Verify both actual
nominal profiles with named LineTo/Up/Down/Close segments.

Compute the independent analytic profile volume and flank/neck
sections as in #1005, now for changes of width, thickness, wall,
pitch, ratio, opening margin and edge land. Check exact unchanged
X and Z bounds, actual two/four selected face identities, and closed
volume/section points before and after each edit/reopen. Restore
all inputs. This test proves the standalone tool path, not assembly
fit, applied pattern eligibility, or catalog migration.
