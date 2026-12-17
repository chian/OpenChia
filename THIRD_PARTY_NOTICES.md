# Third-party notices

OpenChia is based on Hermes Agent at commit
`b6fe96178345eb2898a136792b66f14034645471`, licensed under the repository's
MIT `LICENSE` (copyright 2025 Nous Research).

The `method_loop/` package is adapted from `chian/nano-graphrag` at commit
`efe161dfec7595f7168b3ea626d61011147cc130`.

Numerical code in the reference library `function_library/` comes from
nano-graphrag, by way of the former `numeric_control_library/`, which was
removed when its functions were ported into the library:

- `function_library/yield_estimators/paired_incidence.py` (the incidence
  estimate, Chao2 from singletons and doubletons, with its bands) and the
  dominated-volume credit in `function_library/credit_assignors/column_volume.py`
  come from nano-graphrag commit `546526a77bd34ca79ea16f16549640d22fa86851`.
- `function_library/yield_estimators/preferential_discovery.py` and the
  balanced-volume credit in `function_library/credit_assignors/column_volume.py`
  are adapted from `question_pipeline/utilities/rarefaction.py` at
  nano-graphrag commit `60a167f9eeda0c9ea2ca294724174948947baf3f`. They differ
  from that file in how their uncertainty bands and the covariance behind them
  are computed.
- `function_library/yield_estimators/completion.py`, and GPAL's own copy
  `gpal/episodic_workflow/episode_support/completion.py`, carry the incidence
  kernel of that same file and revision (its numeric band, quadrature kernel
  and full-history fit), reduced to the parts the completion estimator uses.

These remain covered by the nano-graphrag MIT license:

> MIT License
>
> Copyright (c) 2024 Gustavo Ye
>
> Permission is hereby granted, free of charge, to any person obtaining a copy
> of this software and associated documentation files (the "Software"), to deal
> in the Software without restriction, including without limitation the rights
> to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
> copies of the Software, and to permit persons to whom the Software is
> furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all
> copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
> OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
> SOFTWARE.
