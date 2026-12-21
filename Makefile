.PHONY: install lint test run clean

install:
	pip install -e . && pip install -r requirements.txt

lint:
	ruff check src tests && ruff format --check src tests

test:
	pytest -q

run:
	snakemake -s workflow/Snakefile --cores 2

clean:
	rm -rf results/figures/* results/tables/*
