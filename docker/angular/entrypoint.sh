#!/bin/sh
set -e

cd /app

build_once() {
  echo "[angular] Building landing.css..."
  npm run build:css
}

watch_css() {
  echo "[angular] Watching CSS (Tailwind)..."
  npm run build:css:watch
}

case "${1:-watch}" in
  build)
    build_once
    ;;
  watch)
    build_once
    watch_css
    ;;
  *)
    exec "$@"
    ;;
esac
