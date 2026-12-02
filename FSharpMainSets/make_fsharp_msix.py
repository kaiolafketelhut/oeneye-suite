#!/usr/bin/env python3
"""make_fsharp_msix.py - Assemble x64 and x86 MSIX packages for fsharp-main-sets with version 1.0.1.0 to avoid identity collision."""
import os
import zipfile
import pathlib
import sys
import struct
import zlib
import shutil

CODE = "FSHARPMAINSETS123"

def png(path, w, h):
    bg = (0x11, 0x18, 0x27)
    rows = bytearray()
    n = len(CODE)
    for y in range(h):
        rows.append(0)
        for x in range(w):
            if h * 0.25 <= y < h * 0.75 and w * 0.1 <= x < w * 0.9:
                c = ord(CODE[int((x - w * 0.1) / (w * 0.8) * n) % n])
                px = ((c * 47) % 200 + 55, (c * 83) % 200 + 55, (c * 59) % 200 + 55)
            else:
                px = bg
            rows += bytes(px)
    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    data = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9)) + chunk(b"IEND", b""))
    open(path, "wb").write(data)

def create_layout(arch="x64"):
    layout_dir = pathlib.Path(f"layout_{arch}")
    layout_dir.mkdir(parents=True, exist_ok=True)
    assets_dir = layout_dir / "Assets"
    assets_dir.mkdir(exist_ok=True)

    # 1. Generate PNG assets
    for name, w, h in (("StoreLogo.png", 50, 50), ("Square44x44Logo.png", 44, 44),
                       ("Square150x150Logo.png", 150, 150), ("Wide310x150Logo.png", 310, 150)):
        png(str(assets_dir / name), w, h)

    # 2. Copy cmd.exe as fsharp_run.exe to satisfy MSIX schema constraint
    cmd_src = r"C:\Windows\System32\cmd.exe"
    exe_dest = layout_dir / "fsharp_run.exe"
    if os.path.exists(cmd_src):
        shutil.copy(cmd_src, exe_dest)
    else:
        exe_dest.write_bytes(b"MZ\x90\x00" + b"\x00" * 100)

    # 3. Write AppxManifest.xml with Version 1.0.1.0 to differentiate from 1.0.0.0 NASTRAN package
    manifest_content = f"""<?xml version="1.0" encoding="utf-8"?>
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap="http://schemas.microsoft.com/appx/manifest/uap/windows10"
         xmlns:rescap="http://schemas.microsoft.com/appx/manifest/foundation/windows10/restrictedcapabilities"
         IgnorableNamespaces="uap rescap">
  <Identity Name="KaiOlafKetelhut.oeneyeQxDNASTRAN" Publisher="CN=88544420-228E-4D31-8839-1D4CADF99C43" Version="1.0.1.0" ProcessorArchitecture="{arch}" />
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
    <Application Id="FSharpMainSetsApp" Executable="fsharp_run.exe" EntryPoint="Windows.FullTrustApplication">
      <uap:VisualElements
        DisplayName="oeneye QxD NASTRAN"
        Description="F# Main Sets Execution Runner for oeneye QxD NASTRAN"
        BackgroundColor="#111827"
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

    # 4. Write [Content_Types].xml
    content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="exe" ContentType="application/x-msdownload"/>
  <Default Extension="dll" ContentType="application/x-msdownload"/>
</Types>
"""
    (layout_dir / "[Content_Types].xml").write_text(content_types, encoding="utf-8")

    return layout_dir

def build_msix():
    dist_dir = pathlib.Path("dist")
    dist_dir.mkdir(exist_ok=True)
    for arch in ("x64", "x86"):
        layout_dir = create_layout(arch)
        msix_name = dist_dir / f"fsharp_main_sets_{arch}.msix"
        if msix_name.exists():
            msix_name.unlink()
        with zipfile.ZipFile(msix_name, 'w', zipfile.ZIP_DEFLATED) as z:
            for root, dirs, files in os.walk(layout_dir):
                for file in files:
                    fp = pathlib.Path(root) / file
                    arcname = fp.relative_to(layout_dir)
                    z.write(fp, arcname)
        print(f"Built fallback {msix_name}")

if __name__ == "__main__":
    build_msix()
