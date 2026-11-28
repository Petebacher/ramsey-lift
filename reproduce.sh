#!/bin/bash
# Rebuild the three graphs from their definition, compare with the shipped files, and check them with the exact program.
# Needs: python3 with numpy, gcc with OpenMP. Default run: a few minutes at 4 threads.
#   bash reproduce.sh full   adds the no-symmetry search of N0 for the two large graphs (about 15 and 45 minutes)
#   bash reproduce.sh selftest   adds the self test of clq.c against brute force on random graphs
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
echo "== Rebuild from the definition"
python3 build_lift.py
echo "== Exact checks"
if [ "$1" = "full" ]; then python3 verify_lift.py --full --threads 4; else python3 verify_lift.py --threads 4; fi
if [ "$1" = "selftest" ]; then
  (cd work && cp ../selftest_clq.py . && python3 selftest_clq.py)
fi
echo "ALL DONE"
