# Oeneye Suite

Unified workspace and release suite for **F# Main Sets**, **oeneye QxD NASTRAN**, and **oeneyeDongle**.

## Repositories & Modules

- **`FSharpMainSets/`** — .NET 8.0 F# library and console application implementing core set operations (Union, Intersection, Difference) with xUnit unit tests, x64/x86 MSIX packaging, and Partner Center validation compliance via `makeappx.exe`.
- **`OeneyeQxDNASTRAN/`** — MSIX package suite for oeneye QxD NASTRAN Finite Element Analysis and Trit-State Solver (`KaiOlafKetelhut.oeneyeQxDNASTRAN`, Store ID: `9N59VK7P9XS5`).
- **`oeneyeDongle/`** — Alpine Linux live USB image builder scripts and hardware/diagnostic bridge (including GCT USB4105-GF-A / Unix dongle support) for portable `oeneyeOS` and `MOSFETQ DOS` workflows, interacting with user-connected USB/diagnostic hardware devices on local host paths when explicitly invoked.

## CI/CD Workflow

The unified GitHub Actions workflow (`.github/workflows/combined-ci-msix.yml`) automatically:
1. Restores, builds, and tests the F# Main Sets project (`dotnet test`).
2. Builds and packs the oeneye QxD NASTRAN MSIX package using `makeappx.exe` with SHA256 integrity block maps.
3. Builds and packs x64 and x86 MSIX packages for F# Main Sets.
4. Uploads all generated MSIX artifacts.

## Publisher & Identity

- **Publisher:** `CN=88544420-228E-4D31-8839-1D4CADF99C43`
- **Publisher Display Name:** `Kai Olaf Ketelhut`
