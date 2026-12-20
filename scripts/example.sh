#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd -P)
XU_ROOT=$(CDPATH= cd -- "${XU_ROOT:-$ROOT/../xu}" && pwd -P)
mode=${1:-run}
example=${2:-01_hello}
case "$mode" in run|check|build) ;; *) echo "expected run, check or build" >&2; exit 2 ;; esac
case "$example" in */../*|../*|/*) echo "example must be relative to repository root" >&2; exit 2 ;; esac
source="$ROOT/$example"
[ -d "$source" ] || { echo "missing example: $source" >&2; exit 1; }
if [ ! -f "$source/xu.xun" ]; then source="$source/main.xu"; fi
target=
kind=host
extra_build_flags=
case "$example" in
    52_wasm)
        target=wasm32
        kind=wasm
        ;;
    66_xuos_hosted_app)
        target=xuos-x64
        kind=xuos_xex
        ;;
    67_xuos_darwin_mach|68_xuos_xucore_cap)
        target=x64-none
        kind=xuos_freestanding
        ;;
    69_xuos_embedded_rv32)
        target=xuos-rv32
        kind=xuos_xex
        extra_build_flags=--allow-int64-pairs
        ;;
esac
compiler=$(cd "$XU_ROOT" && XU_ALLOW_ORACLE_SEED=0 XU_SEED="${XU:-}" "$XU_ROOT/scripts/xu_host_seed.sh")
runner="$XU_ROOT/scripts/run_product_compiler.sh"
if [ "$mode" = check ]; then
    if [ -n "$target" ]; then exec "$runner" "$compiler" check "$source" --target "$target"; fi
    exec "$runner" "$compiler" check "$source"
fi
mkdir -p "$ROOT/build"
if [ "$kind" = wasm ]; then
    artifact="$ROOT/build/$(basename "$example").wasm"
    "$runner" "$compiler" build "$source" --target "$target" -O0 -o "$artifact"
    if [ "$mode" = run ]; then exec node "$ROOT/$example/run.mjs" "$artifact"; fi
    exit 0
fi
if [ "$kind" = xuos_xex ]; then
    artifact="$ROOT/build/$(basename "$example").xex"
    if [ -n "$extra_build_flags" ]; then
        "$runner" "$compiler" build "$source" --target "$target" "$extra_build_flags" -o "$artifact"
    else
        "$runner" "$compiler" build "$source" --target "$target" -o "$artifact"
    fi
    if [ "$mode" = run ]; then
        inspector="$ROOT/build/65_xuos_xex_inspector.bin"
        "$runner" "$compiler" build "$ROOT/65_xuos_xex_inspector" -o "$inspector"
        cd "$ROOT"
        exec "$inspector" "$artifact"
    fi
    exit 0
fi
if [ "$kind" = xuos_freestanding ]; then
    artifact="$ROOT/build/$(basename "$example").o"
    "$runner" "$compiler" build "$source" --profile=freestanding --target="$target" --chip=x86-64-generic --emit-obj -o "$artifact"
    if [ "$mode" = run ]; then
        python3 - "$artifact" <<'PY'
import struct, sys
path = sys.argv[1]
data = open(path, "rb").read()
assert data[:4] == b"\x7fELF" and data[4] == 2 and data[5] == 1, "expected 64-bit little-endian ELF object"
e_type, e_machine = struct.unpack_from("<HH", data, 16)
assert e_type == 1 and e_machine == 62, f"expected ET_REL(1)/EM_X86_64(62), got {e_type}/{e_machine}"
assert b"_start" in data, "expected exported Ring 3 _start entry symbol"
print(f"Verified XuOS Ring 3 freestanding ELF64 object: {path} ({len(data)}B, EM_X86_64, _start=OK)")
PY
    fi
    exit 0
fi
artifact="$ROOT/build/$(basename "$example").bin"
"$runner" "$compiler" build "$source" -o "$artifact"
if [ "$mode" = run ]; then cd "$ROOT"; exec "$artifact"; fi
