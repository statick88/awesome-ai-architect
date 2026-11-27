SHELL := /bin/sh

PYTHON ?= python3
NODE ?= node
BUILD_DIR ?= .build/site

.PHONY: build docs test check verify-published clean

build: clean
	mkdir -p "$(dir $(BUILD_DIR))"
	$(PYTHON) sitio/generar_sitio.py --output "$(BUILD_DIR)"

test:
	$(PYTHON) -m unittest sitio/tests/test_validacion.py
	$(NODE) sitio/tests/mermaid.cjs

docs: build
	rm -rf docs
	cp -R "$(BUILD_DIR)" docs

verify-published: build
	diff -qr docs "$(BUILD_DIR)"

check: build test verify-published

clean:
	rm -rf .build
