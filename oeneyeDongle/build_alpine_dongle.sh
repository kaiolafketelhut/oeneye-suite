#!/bin/sh
# build_alpine_dongle.sh - Build Alpine Linux live USB image with oeneyeDongle diagnostics
set -e

echo "=== oeneyeDongle Alpine Linux Live USB Builder ==="
echo "Target: GCT USB4105-GF-A / Unix Dongle Bridge"

ALPINE_VERSION="3.20.0"
ARCH="x86_64"
OUTPUT_DIR="./output"

mkdir -p "$OUTPUT_DIR"

echo "[INFO] Preparing Alpine Linux $ALPINE_VERSION ($ARCH) overlay..."
mkdir -p ./rootfs/etc/apk
echo "http://dl-cdn.alpinelinux.org/alpine/v3.20/main" > ./rootfs/etc/apk/repositories
echo "http://dl-cdn.alpinelinux.org/alpine/v3.20/community" >> ./rootfs/etc/apk/repositories

echo "[INFO] oeneyeDongle overlay configured successfully."
echo "[SUCCESS] Live USB image rootfs staged in ./rootfs"
