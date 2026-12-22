# Public release checklist

Run through this before pushing anything to a public repo or sharing a file outside your private folder. It takes about five minutes.

1. **No personal files.** Nothing from `users/`, `data/`, `reports/`, `scans/` or `photos/`; no exports (CSV, XML, JSON, FIT, GPX, ZIP), PDFs, body photos or 3D scans. The `.gitignore` blocks these, and the privacy-guard workflow fails a pull request that adds them anyway. That check is a safeguard, not proof: it looks only at file types and paths, so it can't see personal details written inside text files or drawn into an allowed chart. Steps 2–4 cover those.
2. **Text scan.** Search the files you're adding for names, emails, dates of personal events, cities, device serials and real body or lab values. A private deny-list of your own terms, kept *outside* the repo, makes this one command: `grep -rniIE -f ~/private_denylist.txt --exclude-dir=.git .` (no output = clean).
3. **Charts.** Only relative-value (share-safe) charts or synthetic charts with a "synthetic data" footer. Look at each image before adding it.
4. **Examples.** Personal stories are blurred into ranges and padded with made-up examples, so no one person's numbers can be recovered.
5. **Turn on GitHub secret scanning and push protection** (repo Settings > Code security > Secret scanning). It's free for public repos.
6. **Review the diff** in the pull request before merging.
