.PHONY: fetch prepare models figures paper all check clean sync-template

# Thin wrappers. Analyses change through config.yaml.

fetch:
	uv run python scripts/01_fetch.py

prepare:
	uv run python scripts/02_prepare.py

models:
	uv run python scripts/03_models.py

figures:
	uv run python scripts/04_figures.py

paper:
	uv run python scripts/05_render_paper.py

all: fetch prepare models figures paper

check:
	uv lock --check
	uv run ruff check .
	uv run ruff format --check .
	uv run pytest
# pillow (via matplotlib) carries CVE-2026-137940: an ImageMath crash on an
# INT32_MIN / -1 division. Nothing here calls ImageMath, so the path is
# unreachable. No fixed release exists; the fix is merged upstream for 13.1.0,
# which is not on PyPI. Pinning an older pillow trades this one unreachable bug
# for roughly seventy reachable ones. tests/test_dependencies.py fails once
# 13.1.0 lands, which is the signal to remove this flag.
	uv run pip-audit --skip-editable --ignore-vuln CVE-2026-137940

clean:
	rm -rf data/raw/* data/processed/* results/* paper/manuscript.md
	find . -type d -name __pycache__ -exec rm -rf {} +

# Keep in step with repo-template. Resolve conflicts in favour of the Python layer.
sync-template:
	git fetch upstream
	git merge upstream/main
