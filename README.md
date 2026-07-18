# Codex Proxy for macOS

在 ClashX 保持运行、但不开启 TUN/增强模式时，通过本机 SOCKS5 代理启动 Codex。

## 使用条件

- macOS Apple Silicon 或 Intel
- 已安装 `/Applications/ChatGPT.app`
- ClashX 监听 `127.0.0.1:7890`

## 使用方式

双击 `Codex Proxy.app`，或运行 `start-codex-with-proxy.command`。

代理环境变量只传给 Codex 进程及其子进程，不会修改系统代理、路由、DNS、TUN 或 Java 网络配置。

## 图标构建

`build_codex_proxy_icon.py` 用于生成图标源文件。应用包内已包含可直接运行的 `Codex Proxy.app`。
