"""Explicit suffix -> writer module registry.

No filesystem auto-discovery: a missing or renamed format module must fail loudly
at review time, not silently change the generated corpus. One module per suffix
keeps a format's writer readable in isolation; aliases are still explicit modules
so callers can always map an extension to exactly one file.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FormatEntry:
    ext: str
    module: str
    phase: str
    family: str
    note: str = ""

    @property
    def import_path(self) -> str:
        return f"corpus.formats.{self.module}"


# 2026-12-29 (F-07): REGISTRY holds ONLY claimed suffixes with a concrete
# fmt_<ext>.py writer; claimed suffixes without a writer are mirrored one-for-one
# in GENERATION_EXCEPTIONS and testdata/GENERATION_EXCEPTIONS.md.
_GROUPS: tuple[tuple[str, str, str, str], ...] = (
    ("A1", "pil", "png", ""),
    ("A1", "jpeg", "jpg jpeg jpe jfif jif jfi exif jps mpo", "aliases share the JPEG core"),
    ("A1", "pil", "gif", ""),
    ("A1", "tiff", "tif tiff", "aliases share the TIFF core"),
    ("A1", "bmp", "bmp dib rle", "aliases share the BMP core"),
    ("A1", "ico", "ico icon cur ani", "aliases share the ICO core"),
    ("A1", "pnm", "ppm pnm pgm pbm", "aliases share the PNM family"),
    ("A1", "legacy", "pam", ""),
    ("A1", "pil", "tga", ""),
    ("A1", "legacy", "dds", ""),
    ("A1", "pil", "webp", ""),
    ("A1", "pil", "apng", ""),
    ("A1", "pil", "pcx pcc", "aliases share the PCX core"),
    ("A1", "legacy", "qoi", ""),
    ("A1", "legacy", "hdr", ""),
    ("A1", "legacy", "psd", ""),
    ("A1", "jp2", "jp2 j2k j2c jpc jpx jpf jpt", "aliases share the JP2 core"),
    ("A1", "pil", "icns", ""),
    ("A1", "pil", "xbm", ""),
    ("A1", "legacy", "wbmp", ""),
    ("A1", "legacy", "dcx", ""),
    ("A1", "legacy", "ktx", ""),
    ("A1", "pil", "exr", ""),
    ("A1", "pil", "djvu djv", "aliases share the DjVu core"),
    ("A1", "pil", "ff", ""),
    ("A1", "heif", "heic heif", "aliases share the HEIF core"),
    ("A1", "heif", "hif", ""),
    ("A1", "avif", "avif avifs", "aliases share the AVIF core"),
    ("A1", "jng", "jng", "JPEG + PNG alpha"),
    ("A1", "jxl", "jxl", ""),
    ("A1", "jxr", "jxr wdp hdp", "aliases share the JXR core"),
    ("A1", "rawpx", "gray gry bgra rgb rgba i420 nv12 uyvy yuv yuy2 yv12", ""),
)

GENERATION_EXCEPTIONS: dict[str, str] = {
    "3fr": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "ari": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "arw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "cr2": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "cr3": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "crm": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "crw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "dcr": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "dcs": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "dng": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "erf": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "fff": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "iiq": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "kdc": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "mef": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "mos": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "mrw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "nef": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "nrw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "orf": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "ori": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "pef": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "qtk": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "raf": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "raw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "rw2": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "rwl": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "srw": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "x3f": "Vendor-specific RAW/BMFF container; no CC0/publicly redistributable synthetic writer or sample.",
    "ai": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "dxf": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "dwg": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "dwt": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "emf": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "emz": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "eps": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "oxps": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "pdf": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "ps": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "ps1": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "ps2": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "ps3": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "wmz": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "wmf": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "xps": "Document/vector page format outside the synthetic raster corpus; public golden samples are used for decoder tests instead.",
    "hg": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hgl": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hp": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hp1": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hp2": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hpg": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hpgl": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "hpgl2": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "lbm": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "pct": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "pic": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "pict": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "plo": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "plt": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "prn": "Plotter/CAD command stream or legacy bitmap, not a raster pixel format; no synthetic writer.",
    "astc": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "basis": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "blp": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "ktx2": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "pvr": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "vtf": "Block-compressed or engine-proprietary texture container; requires an external GPU texture encoder.",
    "bw": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "ccx": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "cmx": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "gl2": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "iff": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "ilbm": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "iris": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "sgi": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "wpg": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "xpm": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "zbr": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "zmf": "Legacy metafile, palette bitmap or nibbled preview format; no synthetic writer in this tree.",
    "ase": "Layered sprite container with an undocumented/partial writer; no synthetic writer in this tree.",
    "aseprite": "Layered sprite container with an undocumented/partial writer; no synthetic writer in this tree.",
    "xcf": "Layered sprite container with an undocumented/partial writer; no synthetic writer in this tree.",
}


def _module_name(ext: str) -> str:
    return "fmt_" + ext.replace(".", "_").replace("-", "_")


def _build() -> tuple[FormatEntry, ...]:
    entries: list[FormatEntry] = []
    for phase, family, raw_exts, note in _GROUPS:
        for ext in raw_exts.split():
            entries.append(
                FormatEntry(
                    ext=ext,
                    module=_module_name(ext),
                    phase=phase,
                    family=family,
                    note=note,
                )
            )
    entries.sort(key=lambda e: e.ext)
    return tuple(entries)


REGISTRY: tuple[FormatEntry, ...] = _build()
SUFFIXES: tuple[str, ...] = tuple(e.ext for e in REGISTRY)
BY_EXT: dict[str, FormatEntry] = {e.ext: e for e in REGISTRY}


def entry_for(ext: str) -> FormatEntry:
    key = ext.lower().lstrip(".")
    try:
        return BY_EXT[key]
    except KeyError:
        raise KeyError(f"unknown suffix {ext!r}") from None


def select(exts: str | None) -> tuple[FormatEntry, ...]:
    if not exts:
        return REGISTRY
    wanted = {e.strip().lower().lstrip(".") for e in exts.split(",") if e.strip()}
    unknown = sorted(wanted - set(BY_EXT))
    if unknown:
        raise ValueError("unknown suffix(es): " + ", ".join(unknown))
    return tuple(e for e in REGISTRY if e.ext in wanted)
