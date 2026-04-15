# Pan-Cancer tooling — orchestration helpers. Consortium pipelines (MutSigCV, GISTIC2, iCluster+, MC3)
# are *not* bundled; use public code from Broad/MSK and GDC for full replication.

.PHONY: help report catalog program-detail inventory install checks serve-stop

help:
	@echo "Targets:"
	@echo "  make install         - ./atlas install (dirs + quick checks)"
	@echo "  make checks          - ./atlas checks (GDC smoke)"
	@echo "  make report          - Regenerate pancan12_full_report.md (network; slow inventory)"
	@echo "  make report-fast     - Same without live Table-1 analog"
	@echo "  make catalog         - Print downstream program table (DOIs, tools)"
	@echo "  make program-detail  - Long catalog (per-paper)"
	@echo "  make inventory       - GDC case × platform matrix only"
	@echo "  make serve-stop      - ./atlas stop"

install:
	chmod +x ./atlas
	./atlas install

checks:
	./atlas checks

serve-stop:
	./atlas stop

report:
	python3 -m pancancer full-report -o pancan12_full_report.md

report-fast:
	python3 -m pancancer full-report -o pancan12_full_report.md --skip-inventory

catalog:
	python3 -m pancancer program-catalog

program-detail:
	python3 -m pancancer program-catalog --detail

inventory:
	python3 -m pancancer inventory --with-paper-table
