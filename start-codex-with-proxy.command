#!/bin/zsh

set -euo pipefail

readonly PROXY_URL="socks5h://127.0.0.1:7890"
readonly ELECTRON_PROXY_URL="socks5://127.0.0.1:7890"
readonly CODEX_APP="/Applications/ChatGPT.app/Contents/MacOS/ChatGPT"

if [[ ! -x "$CODEX_APP" ]]; then
  echo "未找到 Codex：$CODEX_APP" >&2
  exit 1
fi

if ! nc -z 127.0.0.1 7890 >/dev/null 2>&1; then
  echo "ClashX 代理未监听 127.0.0.1:7890。" >&2
  exit 1
fi

if pgrep -x ChatGPT >/dev/null 2>&1; then
  echo "Codex 已在运行。请完全退出 Codex 后，再次运行此启动器。" >&2
  exit 1
fi

# These variables are inherited only by this Codex process and its children.
export HTTP_PROXY="$PROXY_URL"
export HTTPS_PROXY="$PROXY_URL"
export ALL_PROXY="$PROXY_URL"
export http_proxy="$PROXY_URL"
export https_proxy="$PROXY_URL"
export all_proxy="$PROXY_URL"
export NO_PROXY="localhost,127.0.0.1,::1,.local"
export no_proxy="$NO_PROXY"
exec "$CODEX_APP" --proxy-server="$ELECTRON_PROXY_URL"
