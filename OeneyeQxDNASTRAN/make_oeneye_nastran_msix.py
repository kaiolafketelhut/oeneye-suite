#!/usr/bin/env python3
"""make_oeneye_nastran_msix.py - Assemble oeneye QxD NASTRAN MSIX package."""
import os
import zipfile
import pathlib
import sys
import struct
import zlib

CODE = "OENEYENASTRA123"

def png(path, w, h):
    bg = (0x0d, 0x11, 0x17)
    rows = bytearray()
    n = len(CODE)
    for y in range(h):
        rows.append(0)
        for x in range(w):
            if h * 0.25 <= y < h * 0.75 and w * 0.1 <= x < w * 0.9:
                c = ord(CODE[int((x - w * 0.1) / (w * 0.8) * n) % n])
                px = ((c * 43) % 200 + 55, (c * 89) % 200 + 55, (c * 61) % 200 + 55)
            else:
                px = bg
            rows += bytes(px)
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))
    open(path, "wb").write(data)

def build_msix(output_path="oeneye_qxdu_nastran.msix"):
    layout_dir = pathlib.Path("oeneye_qxdu_layout")
    layout_dir.mkdir(exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150)):
        png(str(assets_dir / name), w, h)

    # 2. Write AppxManifest.xml with exact identity details provided
    manifest_content = """<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <Identity Name="KaiOlafKetelhut.oeneyeQxDNASTRAN" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.0.0" ProcessorArchitecture="x64" />
  <Properties>
    <DisplayName>oeneye QxD NASTRAN</DisplayName>
    <PublisherDisplayName>Kai Olaf Ketelhut</PublisherDisplayName>
    <Logo>Assets\\StoreLogo.png</Logo>
  </Properties>
  <Dependencies>
    <TargetDeviceFamily Name="Windows.Desktop" MinVersion="10.0.17763.0" MaxVersionTested="10.0.22621.0" />
  </Dependencies>
  <Resources>
    <Resource Language="en-us" />
  </Resources>
  <Applications>
    <Application Id="OeneyeNastranApp" Executable="nastran.bat" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="oeneye QxD NASTRAN"
        Description="oeneye QxD NASTRAN Finite Element Analysis and Trit-State Solver"
        BackgroundColor="#0d1117"
        Square150x150Logo="Assets\\Square150x150Logo.png"
        Square44x44Logo="Assets\\Square44x44Logo.png" />
    </Application>
  </Applications>
  <Capabilities>
    <rescap:Capability Name="runFullTrust" />
  </Capabilities>
</Package>
"""
    (layout_dir / "AppxManifest.xml").write_text(manifest_content, encoding="utf-8")

    # 3. Write [Content_Types].xml
    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="html" ContentType="text/html"/>
  <Default Extension="bat" ContentType="text/plain"/>
</Types>
"""
    (layout_dir / "[Content_Types].xml").write_text(content_types, encoding="utf-8")

    # 4. Write nastran.bat wrapper
    nastran_bat = """@echo off
echo ========================================
echo   oeneye QxD NASTRAN FEA Solver
echo   Publisher: Kai Olaf Ketelhut
echo   Store ID: 9N59VK7P9XS5
echo ========================================
pause
"""
    (layout_dir / "nastran.bat").write_text(nastran_bat, encoding="utf-8")

    # 5. Build MSIX package (ZIP archive)
    if os.path.exists(output_path):
        os.remove(output_path)

    with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(layout_dir):
            for file in files:
                fp = pathlib.Path(root) / file
                arcname = fp.relative_to(layout_dir)
                z.write(fp, arcname)

    print(f"Successfully built {output_path}")

if __name__ == "__main__":
    build_msix()
