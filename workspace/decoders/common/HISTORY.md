# common 历史

> 只记 DLL 对外可见的变化。ABI 版本史见 `解码器开发规范.md` §九。

## 0.2.9 — 2026-12-30 — abi 6

- **WebP 动画内存收敛**：连续解码多帧动画时按累计字节预算推进，不再让全帧 RGBA 常驻导致内存持续增长。
- **动图帧缓存更准**：GIF/APNG/WebP 的帧指纹改用全字节哈希，中段内容变化不再误命中旧缓存而显示错帧。

## 0.2.8 — 2026-11-25 — abi 6

- **可并发调用**：新增能力位 `CAP_PARALLEL`（v6 内加法，`1 << 8`）。宿主据此对
  common 跳过"同一枚 DLL 串行锁"——多窗口同后缀、同窗多车道（m349）不再排队。
- **审计依据**：成员（jpeg/png/gif/tiff/icns/core）除 core 的动画会话池外无进程级
  共享态；三处会话池（webp/gif/apng）改**线程本地**（每线程 2 槽 LRU；同一窗口的
  动画帧恒在同一条解码线程上续用会话，单线程行为逐字节一致）；`LAST_ERROR` 早已
  线程本地。
- **并发压力验收**：4 线程 × 多格式 × 200 次（JPEG/PNG/GIF/TIFF/BMP/ICO/ICNS/WebP/
  APNG 混合），像素与单线程逐字节一致，无 panic / 挂死 / 错误文案串味。
- **未变**：后缀集合、ABI 版本（v6 内加法）、单线程解码路径与像素输出。

## 0.2.7 — 2026-11-25 — abi 6

- **缩略图快路径**：新增能力位 `CAP_THUMB`。宿主对胶片条那一格置 `REQ_THUMBNAIL` 时，
  JPEG 成员先读 EXIF IFD1 的内嵌缩略图（`0x0201` / `0x0202`），只解那张小图；
  没有、最大边 < 160、或解不开时回整解。
- **为什么不是 `CAP_SCALED`**：内嵌预览与主图不是“同一份数据的两种尺寸”，不满足
  `CAP_SCALED` 的首屏/升级同源约束；`REQ_THUMBNAIL` 只服务缩略图请求，主画面首屏、
  原图档升级、预读都不受影响。
- **未变**：后缀集合、ABI、主画面整解路径、PNG/GIF/TIFF/WebP/ICNS 行为。
  新增的 EXIF 读取只扫 APP1 段表，不碰熵数据；畸形 IFD 一律回整解。

## 0.2.6 — 2026-11-02 — abi 6

- **MPO 多图**：从"只出首图"改为**按 `page_index` 取子图**。查询报真实 `page_count`
  （按段链实走一遍数出几份完整 JPEG），渲染按 `page_index` 切出对应那一份再交给解码库。
  `page_index` 越界如实报 `ERR_CORRUPT`（不冒充首页）。
  为什么不读 MPF（APP2）里的 MPEntry 偏移：实测那份 Pillow 生成的 MPO，APP2 长度字段
  少报 26 字节、MPF 的 TIFF 头字节序位全是 0，按字段解会拿到垃圾偏移。
  为什么不"扫所有 FFD8"：EXIF 缩略图本身就是一份内嵌的完整 JPEG，裸扫会让**每张带缩略图
  的普通照片**都凭空多出一页。走段链时 APP1 有长度字段、整段跳过，页数恒为 1。
- 未变：后缀集合、能力位、ABI。JPEG/TIFF/GIF/PNG 的单张行为与 0.2.5 逐字节相同。

## 0.2.5 — 2026-11-02 — abi 6

- **动图**：WebP 从"只出首帧"改为**逐帧服务**。查询阶段经 `WebPAnimDecoderGetInfo`
  （libwebp）/ `num_frames`（image-webp）报真实帧数，渲染阶段按 `frame_index` 取帧，
  每帧报自己的时长（libwebp 的累计 timestamp 已换算成相邻差值）。静态 WebP 行为不变。
- **多页**：TIFF 从"只解首页"改为**按 `page_index` 导航**。查询报真实 `page_count`，
  逐页渲染各页像素；`page_index` 越界如实报 `ERR_CORRUPT`（不冒充首页）。
- 未变：后缀集合、能力位、ABI。`JPS/MPO` 仍只出首图——它们是立体对/多图容器，
  不是动画（见 0.2.2）。

## 0.2.4 — 2026-10-29 — abi 6

- 收口为 24 个默认后缀：移出 `pnm/ppm/pgm/pbm/pam`、`qoi`、`ff`、`dds`。
- 迁入 `icns`（来自 pro），使用 pro-small 的 ICNS 实现；common 只声明 `icns`，不声明 PCX/DCX/WBMP/XBM。
- PNM/PAM 目标 classic、DDS 目标 texture、QOI/FF 目标 modern；classic/texture 未建期间这些后缀暂不由任何 DLL 认领。

## 0.2.3 — 2026-10-28 — abi 6

- **变更**：ABI 代次前移到 **6**。v6 是**纯加法**（新增可选导出 `iv_render_region` 与新结构体 `IvRegionReq`），既有导出签名与结构体布局**逐字节未动** ⇒ 本档的解码行为与上一版完全一致。
- **未变**：后缀集合、像素格式、识别与容错逻辑均不变；本档不提供任何矢量能力。

## 0.2.2 — 2026-10-28 — abi 5

- **变更**：新增 JPS、MPO、CUR、ANI；JPS/MPO 复用 JPEG 首图，CUR 复用 ICO 类型 2，
  ANI 解析 RIFF/ACON 的 ICO 帧并回填帧数与帧延时。
- **认领**：33 个后缀；成员与能力位不变。
- **证据**：`jps_and_mpo_reuse_the_jpeg_member`、`cur_uses_the_existing_ico_decoder`、
  `ani_plays_ico_frames_with_delay`。

## 0.2.1 — 2026-10-27 — abi 5

- **变更**：支持真正的 headerless DIB（补合成 `BITMAPFILEHEADER`）；`.dib` 不再依赖“带 BM 头的 BMP”冒充。
- **认领**：29 个后缀、成员与能力位不变。
- **基线**：仍为纯 Rust；无 C 编译依赖。

## 0.2.0 — 2026-10-27 — abi 5

- **变更**：DLL 自述增加可扩展 `iv_metadata()`（version/author/license/released）；包格式改为 ZIP + 同版本许可证目录。
- **认领**：29 个后缀、成员与能力位不变。
- **基座**：仍为纯 Rust；无 C 编译依赖。

## 0.1.0 — 2026-10-26 — abi 5

- **认领**：29 个后缀（jpg/jpeg/jpe/jfif/jif/jfi/exif/png/apng/gif/tif/tiff/qoi/
  webp/bmp/dib/rle/ico/icon/pnm/ppm/pgm/pbm/pam/dds/ff/tga/psd/hdr）。
- **成员**：8 个（jpeg、png、gif、tiff、qoi、psd、hdr、core）。
- **合并**：8 个独立解码器合并为一枚 DLL，底座只留一份；体积
  1,967,104 B（对原 6 枚独立解码器口径约 −50%）。
- **纯 Rust**：无 `-sys`、无 `cc`、无 `bindgen`；JPEG 不带 turbo，WebP 走
  `image-webp`，PSD 自解像素，HDR 走 float 路径。
- **让位**：查询阶段软失败换成员；渲染阶段换人前重问尺寸，装不下报
  `ERR_BUFFER_TOO_SMALL`。动图第 2 帧起由 `core` 会话缓存接住。
- **能力位**：只声明整解；不声明 `CAP_SCALED`（缩放归宿主基座）。
- **证据**：`fallback_chain_hands_over_to_the_generalist`、
  `animation_frames_fall_back_inside_the_dll`、
  `psd_and_hdr_render_through_the_merged_entry_point`。
- **升级建议**：首个发布版本；无更早版本可升级。
