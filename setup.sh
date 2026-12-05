#!/usr/bin/env bash
set -e

uv sync

# pre-commit refuses to install while a local core.hooksPath is set; clear a stale one first
git config --local --unset-all core.hooksPath || true
pre-commit install --hook-type pre-commit --hook-type pre-push
