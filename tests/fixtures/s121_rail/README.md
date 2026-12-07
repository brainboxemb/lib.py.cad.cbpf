# S121 source regression fixtures

The two .py.txt files are unmodified catalog source, pinned to
[Simple MFT candidate 9eed1ab5](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/tree/9eed1ab532555d11fb022c09c7632a88d0acad49/models/components/mounting_rail_m8/cbpf).
Original blobs: MountingRailLengthDriven.py 947aa54d66cbe9994a6545e6f8bb2972b4710814;
MountingRailM8.py df88b9aedccc7adff5a427f22abefe2355e56286.
Retain the original bytes; .txt prevents local style changes from altering
the source witness. The source integration test copies both to a temporary
import directory. Its root assembly extracts the three actual rail
instances and placement expressions from Simple MFT length_driven.py
(blob 6de11a34e022e26f577b5d26e12acfaa0564c706).
This is a source/IR witness, not physical geometry or complete MFT evidence.
