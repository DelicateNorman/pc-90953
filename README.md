# PC-90953 — Entropy convergence for unregularized kinetic adaptive biasing potentials

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof (PDF)](submission/proof.pdf) · [Source](submission/proof.md) · [Verification log](log.md) · [Redacted session](trace/session.jsonl) · [Scope and omissions](trace/manifest.json) · [Original index](trace/actions.jsonl) · [Diagnostics](check_output.txt)

The answer is yes for every admissible global solution of equations (22)–(23) of Lelièvre, Lin and Monmarché at finite positive tempering and inverse temperature, in all dimensions in the question. These are the kinetic **ABP** equations in the revised proposal. We prove relative entropy convergence conditional on the stated solution assumptions. Existence, uniqueness, convergence rates and the distinct standard ABF dynamics are outside the result.

The proof is analytic. A standard-library Python 3.11 diagnostic independently checks the commutations through adjoints, the positive tensor inequality on rational atomic examples, and the normalization of a separable example. It includes deliberate errors as controls.

```sh
python3 -B submission/audit.py
```

To regenerate the PDF using Pandoc, pdfLaTeX and AMS fonts, run

```sh
pandoc -V fontfamily=amsfonts submission/proof.md -o submission/proof.pdf
```

## Sources

* [Problem PC-90953](https://openrsi.foundation/openrsi-physics/commons/p/PC-090953/) and [revised proposal #8110](https://github.com/OpenRSI-Foundation/physics-commons/issues/8110).
* T. Lelièvre, X. Lin and P. Monmarché, [Convergence rates for an Adaptive Biasing Potential scheme from a Wasserstein optimization perspective](https://arxiv.org/abs/2501.17979v2), equations (22) and (23), Theorem 4.
* D. Serre, [Compensated integrability. Applications to the Vlasov–Poisson equation and other models in mathematical physics](https://arxiv.org/abs/1803.02641v3), Theorem 2.2.

Tools included OpenAI Codex (gpt-6.3-astra high), Python, Pandoc, pdfLaTeX, Poppler and GitHub tools.

## Session record for #9098

The JSONL is a redacted selection of original timestamped events, with the search results, #8110 revisions, model-specific work note (9), public progress excerpt (13), draft proof writes (14 and 16), missing SymPy diagnostic (19), standalone test program and results (20 and 22), final wording change (23) and original checksum (26). Some snippets are shortened; the manifest states the limits. Times are UTC. The original session used OpenAI Codex (gpt-6.3-astra high). The export and replay check used OpenAI Codex (gpt-6.3-astra xhigh), Python and pc_trace.py.

Run `python3 -B trace/replay.py` to reconstruct both source files in memory and compare the original checksum and output. No recorded command is executed. Use the separate audit command above to rerun the diagnostics.
