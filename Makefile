.PHONY: setup-dev help

default: __help

__RED   := \033[0;31m
__GREEN := \033[0;32m
__BLUE  := \033[0;34m
__RESET := \033[0m

__help:
	@cat README.md

__setup-hooks:
	@echo -e "\nUpdating $(__BLUE)pre-commit$(__RESET) hooks\n" &&\
		uv run pre-commit install -t pre-push

setup-dev:
	@echo -e "\nInstalling $(__GREEN)Dev$(__RESET) dependencies\n" &&\
		uv sync --group dev
	$(MAKE) __setup-hooks
