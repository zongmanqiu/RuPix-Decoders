# pro 历史

> 只记 DLL 对外可见的变化。ABI 版本史见 `解码器开发规范.md` §九。

## 0.4.5 — 2026-12-30 — abi 6

- **HDR 内存预算修正**：浮点工作缓冲的峰值按每像素 16 字节（输出 4 + 浮点 12）核算，预算闸不再低估大尺寸 HDR 图的实际占用。

## 0.4.4 — 2026-11-25 — abi 6

- **可并发调用**：新增能力位 `CAP_PARALLEL`（v6 内加法，`1 << 8`）。宿主据此对
  pro 跳过"同一枚 DLL 串行锁"——多窗口同后缀、同窗多车道（m349）不再排队。
- **审计依据**：七个成员（jp2/jxr/exr/psd/hdr/xcf/ase）全部纯 Rust、零 C 库
  （jp2=hayro-jpeg2000、jxr=mxr 纯 Rust、exr=OpenEXR crate）；各成员 lib.rs 无
  任何 static/Mutex/thread_local 全局量，解码状态全部每调用新建。
- **并发压力验收**：4 线程 × 多格式（psd/hdr）× 200 次，像素与单线程逐字节一致。
- **未变**：后缀集合、ABI 版本（v6 内加法）、单线程解码路径与像素输出。

## 0.4.3 — 2026-11-02 — abi 6

- **动图**：Aseprite（`.ase/.aseprite`）从"只出第 0 帧"改为**逐帧服务**。查询报
  `frames().len()` 与首帧时长，渲染按 `frame_index` 调 `render_frame(i)`，每帧报自己的
  `duration`（毫秒，0 钳到 ≥10ms 防忙转）。合成口径仍固定为可见图层。
- **PSD 不跟进**：PSD 的时间轴动画是私有时间轴，不是通用多帧图片语义；看图器打开 PSD
  的预期是拼合图。本档 PSD 继续只出拼合图，这不是缺陷而是范围界定。
- 未变：后缀集合、能力位、ABI。

## 0.4.2 — 2026-10-29 — abi 6

- `ktx` / `ktx2` 移出（目标 texture），`dcm` / `dicom`、`nii`、`nrrd`、`mrc` / `mrcs` / `ccp4` / `map` 移出（目标 medical）。
- `pro` 后缀从 26 降到 **16**；`ktx/ktx2` 归 texture，DICOM/NIfTI/MRC 等归 medical。
- 本档只保留：JPEG2000 家族、JXR/WDP/HDP、EXR、PSD、HDR、XCF、ASE/ASEPRITE。

## 0.4.1 — 2026-10-28 — abi 6

- `icns` 移交 common；`pcx/pcc/dcx/wbmp/xbm` 暂时移出，随后由 classic 0.1.0 接管。
- pro 后缀从 32 降到 26；不再装配 `pro-small`；单库仍保留供 common/classic 复用。
- 本轮是所有权重排，不是解码器行为变更；classic 0.1.0 已接管这些后缀；本档不再声明。

## 0.4.0 — 2026-10-28 — abi 6

- WMF/WMZ、DjVu/DjV 移交给 `doc` 合并档；`pro` 后缀从 35 降到 32，不再声明 `CAP_REGION` / `vector_exts`。
- `pro` 装配层不再依赖 `pro-wmf` / `pro-djvu`；单库保留给 `doc` 复用。

## 0.3.0 — 2026-10-28 — abi 6

- **变更**：① ABI 代次前移到 **6**（纯加法，既有导出签名与结构体布局逐字节未动）。② WMF/WMZ 成员实现可选导出 `iv_render_region`（**ABI v6 区域渲染**）：宿主给出"看得见的那一块"与目标画布，解码器按密度**重新光栅化**——矢量图放大到 4000% 也无损。③ 矢量路线改为**解码器自渲染**：不再实现 `iv_export_svg`、不再声明 `CAP_VECTOR`（矢量格式一律由解码器按目标尺寸渲染）。
- **能力位**：`CAP_FULL | CAP_REGION`。
- **证据**：`pro-wmf` 的 `region_render_is_rasterized_at_density_not_upscaled`（边缘锐利 = 重画而非插值）与 `region_outside_the_document_is_transparent`；pro 档的 `caps_declare_region_capability_and_not_vector_export` 与 `render_region_rejects_bytes_no_member_claims`。
- **回归**：后缀集合与像素格式不变；WMF/WMZ 仍走同一条 WMF → SVG → resvg 管线。

## 0.2.2 — 2026-10-28 — abi 5

- **变更**：WMF 成员新增可选导出 `iv_export_svg`（矢量场景导出为 UTF-8 SVG 文本字节，
  两阶段缓冲；`.wmz` 的 gzip 包装导出前先解包）并声明 `CAP_VECTOR`；`iv_render` 落实
  `req.target_w/target_h`（矢量场景等比缩进目标框，0 = 原始尺寸）；`iv_metadata` 末尾追加
  `vector_exts` = `wmf;wmz`（成员级矢量声明，合并档 `is_vector` 是 DLL 级单值）。
- **证据**：`pro-wmf` 的 `probe_claims_wmz_only_when_named` / `export_rejects_bytes_outside_the_vector_family`；
  pro 档的 `metadata_declares_member_level_vector_exts` / `export_svg_rejects_bytes_no_member_claims`。
- **认领**：后缀、成员不变；能力位新增 `CAP_VECTOR`（WMF/WMZ 成员）。
- **实现补齐（2026-10-28 同日）**：上面那条"声明 `CAP_VECTOR`"当时只写进了文档与本记录，
  `export_caps!` 实际还停在 `CAP_FULL` —— 宿主按规范 §十五「只应由声明了 `CAP_VECTOR` 的解码器
  实现 `iv_export_svg`」筛候选时，把整枚 DLL 排除掉，表现为「没有支持矢量文档导出的解码器认领
  wmf」。现补上 `CAP_FULL | CAP_VECTOR`，并加用例 `caps_declare_vector_export_capability` 钉住
  （版本号不变：与 0.2.2 同批落地）。

## 0.2.1 — 2026-10-27 — abi 5

- **变更**：JXR 无 alpha（24bpp RGB）输入不再错误地请求 RGBA；先解 RGB 再补 alpha=255，
  普通 JPEG XR 现在可打开。带 alpha 的 BGRA JXR 路径保持不变。
- **证据**：`pro-jxr` 的 `decodes_no_alpha_jxr_as_rgba` 使用 `testdata/golden/jxr_rgb_64x64.jxr`；
  真实 800x600 BGRA fixture 仍通过档端到端。
- **认领**：后缀、成员与能力位不变。

## 0.2.0 — 2026-10-27 — abi 5

- **变更**：DLL 自述增加可扩展 `iv_metadata()`（version/author/license/released）；
  包格式改为 ZIP + 同版本许可证目录。
- **首版内容**：33 个后缀、11 个成员；`pro-small` 的 WBMP 探测修复；独立 workspace；
  纯 Rust；已知空白见 `README.md`。
- **认领**：33 个后缀、成员与能力位不变。
