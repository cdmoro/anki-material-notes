PYTHON ?= python3

.PHONY: build-css build-addon install-addon test

build-css:
	$(PYTHON) utils/build_css.py

build-addon: build-css
	$(PYTHON) utils/package.py

install-addon: build-addon
	$(PYTHON) utils/install_addon.py

test:
	$(PYTHON) -m unittest discover -s tests
