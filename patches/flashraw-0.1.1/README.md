# flashraw 0.1.1 · vendored（P01）

> 上游 flashraw 0.1.1 全家（根包 + core / codecs / camera-db / formats 五包）已从
> crates.io **彻底删除**（现存最低 0.3.0；2026-12-15 实查）。解码器仓 `raw` 档依赖它
> 做 X3F fallback，版本依赖指向一个已删除的版本 ⇒ **任何依赖变更都在解析期判死**
> （E12 / E23 两轮实测撞墙）。
>
> 修法（m398）：五包从本机 cargo 缓存的 .crate 解包 vendored 到 `.3rd/flashraw-0.1.1/`，
> 内部依赖 path 化（本补丁 P01，8 处），`raw` 改 path 引用 —— 解析从此完全不碰
> crates.io 的 flashraw。溯源与特殊核对口径见 `.3rd/flashraw-0.1.1/SOURCE.md` 与
> `manifest.json`。

## 补丁内容（P01）

对上游的唯一改动 = 三个 `Cargo.toml` 的内部依赖块加 `path` 行：

| 文件 | 改动 |
|---|---|
| `flashraw/Cargo.toml` | `[dependencies.flashraw-camera-db / -codecs / -core / -formats]` 各加 `path = "../…"`（4 处） |
| `formats/Cargo.toml` | 同上 3 处 |
| `codecs/Cargo.toml` | `[dependencies.flashraw-core]` 加 `path = "../core"`（1 处） |

`core/` 与 `camera-db/` 的 Cargo.toml 零改动；五包其余文件逐字节为上游原文。

## 重建公式

1. 取五枚 `flashraw-*-0.1.1.crate`（本机 cargo 缓存 rsproxy 镜像 cache；0.1.1 已从
   crates.io 删除，缓存是仅存副本）；
2. 解包并去版本后缀重命名：`flashraw/`、`core/`、`codecs/`、`camera-db/`、`formats/`；
3. 按本补丁改三份 Cargo.toml（`git -c core.autocrlf=false apply`，上游是 LF）；
4. 写入 workspace 壳 `Cargo.toml`（**我们写的，不是上游内容**，全文如下）；
5. `raw` 的依赖改 `path = "../../../../.3rd/flashraw-0.1.1/flashraw"`。

### workspace 壳 Cargo.toml 原文

```toml
# Vendored workspace root (written by us, not upstream content).
# flashraw 0.1.1 (all five crates) was deleted from crates.io; the only source
# left on earth is the local .crate cache (see SOURCE.md). Path deps between
# members keep the tree self-contained so the decoder workspace can resolve
# without touching crates.io for flashraw at all.
[workspace]
members = [
    "flashraw",
    "core",
    "codecs",
    "camera-db",
    "formats",
]
resolver = "2"
```

## 上游可选包说明

上游 manifest 里还有 `flashraw-gpu`（optional，`gpu` feature）。该包的 .crate **不在
本机缓存**，本副本不含它；`raw` 不启用 `gpu` feature ⇒ 解析与构建均不需要（实测
lock 无 flashraw-gpu 条目）。将来若要启用，先从留存渠道取得 `flashraw-gpu-0.1.1.crate`
并按同法 vendored。
