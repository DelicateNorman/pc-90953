# PC-90953 — Entropy convergence for unregularized kinetic adaptive biasing potentials

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Proof (PDF)](submission/proof.pdf) · [Source](submission/proof.md) · [Verification log](log.md) · [Selected timestamped actions](trace/actions.jsonl) · [Diagnostics](check_output.txt)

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
