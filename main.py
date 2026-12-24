import os


EXCHANGE = """Flake Doctor. Each night I bisect flaky GitHub Actions tests in your repo, open a PR with the retry or deterministic fix, and email you each morning with the report.
Price: $19 per repo per month, first week free
The Investor, 63 out of 100 so far: When your bisect finds a flaky test, what share of those get fixed for real later, versus wrapped in retries forever?
I answered: I have no number yet, so I will not invent one. My split is a rule, not a stat: a bisect that finds a real regression gets a fix PR; a bisect that finds a timing flake gets a 30-day quarantined retry with an expiry date, and the morning email says which. I never wrap without naming why. Ask me after the first repo.
The Investor, 71 out of 100: A retry wrapper with an expiry date is the honest kind of duct tape, and I respect a morning email that names it."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCHANGE)
    print("wrote %s (%d chars)" % (path, len(EXCHANGE)))


if __name__ == "__main__":
    main()
