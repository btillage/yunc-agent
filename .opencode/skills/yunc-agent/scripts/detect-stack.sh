#!/usr/bin/env bash
# detect-stack.sh — Auto-detect project language, test runner, and verify command

set -euo pipefail

PROJECT_ROOT="${1:-.}"
cd "$PROJECT_ROOT"

DETECTED_LANG=""
DETECTED_TEST=""
DETECTED_VERIFY=""
DETECTED_LINT=""

# Detect language and tools
if [ -f "package.json" ]; then
    DETECTED_LANG="javascript"
    if [ -f "jest.config.js" ] || [ -f "jest.config.ts" ] || grep -q '"jest"' package.json 2>/dev/null; then
        DETECTED_TEST="jest"
        DETECTED_VERIFY="npm test -- --coverage"
    elif [ -f "vitest.config.ts" ] || grep -q '"vitest"' package.json 2>/dev/null; then
        DETECTED_TEST="vitest"
        DETECTED_VERIFY="npx vitest run --coverage"
    elif [ -f "playwright.config.ts" ] || grep -q '"@playwright/test"' package.json 2>/dev/null; then
        DETECTED_TEST="playwright"
        DETECTED_VERIFY="npx playwright test"
    else
        DETECTED_TEST="npm"
        DETECTED_VERIFY="npm test"
    fi
    if grep -q '"eslint"' package.json 2>/dev/null; then
        DETECTED_LINT="npm run lint"
    fi
elif [ -f "Cargo.toml" ]; then
    DETECTED_LANG="rust"
    DETECTED_TEST="cargo"
    DETECTED_VERIFY="cargo test"
    DETECTED_LINT="cargo clippy"
elif [ -f "pyproject.toml" ] || [ -f "setup.py" ] || [ -f "requirements.txt" ]; then
    DETECTED_LANG="python"
    if [ -f "pyproject.toml" ] && grep -q '\[tool.pytest' pyproject.toml 2>/dev/null; then
        DETECTED_TEST="pytest"
        DETECTED_VERIFY="pytest --cov"
    elif command -v pytest >/dev/null 2>&1; then
        DETECTED_TEST="pytest"
        DETECTED_VERIFY="pytest --cov"
    else
        DETECTED_TEST="unittest"
        DETECTED_VERIFY="python -m unittest discover"
    fi
    if command -v ruff >/dev/null 2>&1; then
        DETECTED_LINT="ruff check ."
    elif command -v flake8 >/dev/null 2>&1; then
        DETECTED_LINT="flake8"
    fi
elif [ -f "go.mod" ]; then
    DETECTED_LANG="go"
    DETECTED_TEST="go"
    DETECTED_VERIFY="go test ./..."
    DETECTED_LINT="go vet ./..."
elif [ -f "Gemfile" ]; then
    DETECTED_LANG="ruby"
    DETECTED_TEST="rspec"
    DETECTED_VERIFY="bundle exec rspec"
    DETECTED_LINT="bundle exec rubocop"
elif [ -f "pom.xml" ] || [ -f "build.gradle" ]; then
    DETECTED_LANG="java"
    if [ -f "pom.xml" ]; then
        DETECTED_TEST="maven"
        DETECTED_VERIFY="mvn test"
        DETECTED_LINT="mvn checkstyle:check"
    else
        DETECTED_TEST="gradle"
        DETECTED_VERIFY="./gradlew test"
        DETECTED_LINT="./gradlew check"
    fi
else
    DETECTED_LANG="unknown"
    DETECTED_TEST="unknown"
    DETECTED_VERIFY="echo 'No test runner detected. Please specify Verify command manually.' && false"
fi

echo "LANG=$DETECTED_LANG"
echo "TEST=$DETECTED_TEST"
echo "VERIFY=$DETECTED_VERIFY"
if [ -n "$DETECTED_LINT" ]; then
    echo "LINT=$DETECTED_LINT"
fi
