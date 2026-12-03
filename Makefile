PYTHON ?= python3

.PHONY: build-css build-addon test

build-css:
	$(PYTHON) utils/build_css.py

build-addon: build-css
	$(PYTHON) utils/package.py

test:
	$(PYTHON) -m unittest discover -s tests
