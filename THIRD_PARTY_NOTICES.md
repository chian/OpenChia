# Third-party notices

OpenChia is based on Hermes Agent at commit
`b6fe96178345eb2898a136792b66f14034645471`, licensed under the repository's
MIT `LICENSE` (copyright 2025 Nous Research).

The `method_loop/` package is adapted from `chian/nano-graphrag` at commit
`efe161dfec7595f7168b3ea626d61011147cc130`. The source-backed question-pipeline
Episode collection in `episode_library/` and its numerical components in
`numeric_control_library/` come from commit
`546526a77bd34ca79ea16f16549640d22fa86851`.

`numeric_control_library/preferential_discovery.py` is adapted from
`question_pipeline/utilities/rarefaction.py` at nano-graphrag commit
`60a167f9eeda0c9ea2ca294724174948947baf3f`, under the same license. It differs
from that file in how its uncertainty bands and the covariance behind them are
computed.
`numeric_control_library/preferential_control.py` supplies OpenChia library
registration and closed-record integration around it.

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
