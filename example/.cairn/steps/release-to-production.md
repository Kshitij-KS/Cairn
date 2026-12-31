---
check: scripts/release.sh exists
---
Release to production

1. Check that main is green.
2. Run `scripts/release.sh --dry-run` and read the list of changes. It should hold nothing you do not know.
3. Run `scripts/release.sh`. It is done when it prints the new version.
4. Open the shop, buy the test product and refund it.

If step 3 stops at "stock is locked", a count is running. Wait for it; starting again makes a second lock.
