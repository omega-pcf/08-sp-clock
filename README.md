# The lifetime of a superposition as the clock of a level: Penrose's criteria for state reduction on the golden tower

<!-- selfcite:begin id="badge" -->
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25225157.svg)](https://doi.org/10.5281/zenodo.25225157)
<!-- selfcite:end id="badge" -->

## Authors

**Jorge Armando González García**¹, **Luz María García Ordóñez**¹, **Víctor Manuel González García**¹, **Itzel Marion Dressler Pérez**²

¹ *TTAMAYO PUNTO COM, S.A.P.I. de C.V., Research & Development Division, Mexico*
² *Independent Researcher*

---

## Abstract

Penrose has argued that the principle of equivalence and the principle of superposition are in conflict, that the conflict gives a superposition of two placements of a mass a lifetime τ ≈ ħ/E_G, and that the theory to which this estimate belongs is missing. We take the conditions that his analysis imposes on such a theory as criteria, and build a theory of the scale of the reduction that meets them on one object: the vacuum as a geometry of tensor type, represented via a throat that accumulates localised information of the vacuum itself, whose localised accumulations, the observers-particles, have mass and keep time, and which places the observer in de Sitter space without the choice of a vacuum. Its levels hold the entropy S(σ)=πφ^σ, measured with the golden ratio φ and π. On it the phase that separates the two descriptions of a falling particle is the clock of its mass, the lifetime is the orthogonalisation time πħ/E_G, the energy E_G is an entropy at a temperature and the square root of a Fisher information, and a body has a clock-level, which belongs to the tower above its saturation if and only if the two placements differ by at least half a cell, π/2 bits.

**Keywords:** quantum state reduction, equivalence principle, gravitational self-energy, quantum speed limit, quantum Fisher information, quantum Darwinism, de Sitter space, golden ratio.

<!-- selfcite:begin id="citation" -->
## Citation

González García, J. A., García Ordóñez, L. M., González García, V. M., & Dressler Pérez, I. M. (2026). *The lifetime of a superposition as the clock of a level: Penrose's criteria for state reduction on the golden tower*. Preprint. DOI: [10.5281/zenodo.25225157](https://doi.org/10.5281/zenodo.25225157).

```bibtex
@article{Gonzalez2026SuperpositionClock,
  author  = {González García, J. A. and García Ordóñez, L. M. and González García, V. M. and Dressler Pérez, I. M.},
  title   = {The lifetime of a superposition as the clock of a level: Penrose's criteria for state reduction on the golden tower},
  journal = {Preprint},
  year    = {2026},
  doi     = {10.5281/zenodo.25225157},
  url     = {https://doi.org/10.5281/zenodo.25225157}
}
```
<!-- selfcite:end id="citation" -->

## Repository Structure

### Manuscript sources

- **`main.tex`**: the manuscript, received as `penrose_clock_level.tex` and placed at the family build path; the `amsart`/biblatex conversion is recorded in [`MRG-001`](docs/reports/20261214_MRG-001_class_and_bibliography_conversion_plan.md) and the scaffold in [`SCF-001`](docs/reports/20261214_SCF-001_scaffold_and_gate_status.md).
- **`tests/`**: the verification suite — 14 claim modules plus the contract test, one test per result the manuscript cites, ported from the delivered script (its formulas live once in `tests/src/spclock/harness.py`, and the script itself is retired with the port); the module → manuscript-site table is in [`tests/README.md`](tests/README.md).
- **`lean/`**: this article's Lean companion, `LifetimeSuperposition.lean` (153 declarations, no `sorry`), landed from the 2026-12-16 provenance with its pinned family toolchain; built by `pnpm run verify:lean` (`lake build LifetimeSuperposition`) and named by the witness brackets that point at declarations.
- **`puente_twistor.py`**, **`handoff_newton_dS.py`**: the twistor-bridge and Newton-dS checks (T1–T10, H1–H10).

### Build and metadata pipeline

- **`scripts/`**: the TypeScript tasks of the family build — citation, compile, checksums, self-citations, counts, manifest. Their chains are tabulated in [`docs/architecture.md`](docs/architecture.md).
- **`scripts/figures/`**: the figure entry point. No generator is registered: the manuscript carries no figure.
- **`docs/`**: the family documentation — index at [`docs/README.md`](docs/README.md).

## Verification Execution

```bash
pnpm run validate     # = selfcitations:check + parity + counts:check + inventory:check + manifest:check + csl:check + verify
pnpm run verify       # = type-check + test:build + verify:py (pytest) + verify:lean (lake)
pnpm run verify:lean  # cd lean && lake build LifetimeSuperposition
```

## Build and Compilation

```bash
pnpm install           # once
pnpm run type-check    # tsc --noEmit
pnpm run build         # citation sync + Docker latexmk + checksums
pnpm run build:full    # generate:figures first, then build
pnpm metadata          # metadata only: re-render CITATION.cff + .zenodo.json, no LaTeX
```

> [!IMPORTANT]
> - **Metadata flow**: `package.json` + `citation.csl.json` → `CITATION.cff` + `.zenodo.json`; `citation.csl.json` → `src/bibliography.bib`, all regenerated by `pnpm run build`.
> - **Verification**: `build` produces the PDF only; the verification suite runs through `pnpm run verify` (`verify:py` is the Python suite alone: 78 tests, of which 76 are in the fast subset and 2 are marked `slow`).

## Release

```bash
pnpm run release
```

Releases, tags and GitHub publication are handled by `release-it` and are **not** executed in this repository without an explicit instruction from the author.

## License

See [LICENSE](LICENSE) for details.
