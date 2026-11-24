# `functions` — the course's helper functions

A **function** is a named command that does a job for you: you hand it some
input, it hands back a result. `sqrt(4)` is a function — `sqrt` is the name, `4`
is the input, `2` is what comes back.

R and Python each ship with hundreds of functions built in, but a course like
this needs a few of its own: control chart limits, reliability curves, factorial
effects, k-factors. That's what this folder is. A file full of functions like
this is usually called a **function library** — on its own it doesn't do
anything, it just teaches your session a handful of new commands.

**You never need to edit these files.** You only need to load one.

## Loading a library

In R, use `source()`:

```r
source("functions/functions_process_control.R")
```

`source()` means "run this whole file for me, quietly." Nothing visible happens
— but from that point on, every function in the file is available to you, the
same way `sqrt()` always is. Put the `source()` line near the top of your script
and run it once per session, before the first line that needs one of the
functions.

In Python, add this folder to the search path, then import what you want:

```python
import sys
sys.path.append("functions")
from functions_distributions import rnorm, dnorm
```

Both of these assume you're running from the top of the project folder. If you
get a "file not found," see [`workshops/README.md`](../workshops/README.md) —
the fix is usually to open `project.Rproj`.

### If it says it can't find the function

`could not find function "ggxbar"` almost always means the `source()` line hasn't
been run yet in this session, or a different file got sourced. Scroll up, run
the `source()` line, and try again. This is a normal thing to get wrong.

## The `workflow_*` files

Next to most libraries sits a short `workflow_*` script that loads it and calls
each of its functions once on real data. If you'd rather watch a function work
than read about it, open the `workflow_` file and run it a few lines at a time.

## Every function, by file

The tables below list everything these libraries give you, grouped by file.
Each name links to the source, if you're curious how it works.

## R Functions

### `functions_factorial.R`

| Function | Description |
|----------|-------------|
| [`effects_factorial`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.R) | Table of Factorial Effects |
| [`se_factorial`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.R) | Standard Error of Each Factorial Effect |
| [`dbar_oneway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.R) | One-Way (Main) Effect |
| [`dbar_twoway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.R) | Two-Way Interaction Effect |
| [`dbar_threeway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.R) | Three-Way Interaction Effect |

### `functions_crosstab.R`

| Function | Description |
|----------|-------------|
| [`crosstab`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_crosstab.R) | Crosstabulate Data into intervals where r >= 5 |

### `functions_process_control.R`

| Function | Description |
|----------|-------------|
| [`set_theme`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Set Theme of All ggplots |
| [`describe`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Describe a vector `x` |
| [`ggprocess`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Make a Process Overview Diagram in ggplot |
| [`get_stat_s`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Subgroup Statistics |
| [`get_stat_t`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Total Statistics |
| [`get_labels`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Labels from Subgroup Statistics |
| [`dn`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Calculate control constants for range charts |
| [`bn`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Calculate control constants for standard deviation charts |
| [`limits_avg`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Upper and Lower Control Limits for an Averages Chart |
| [`limits_s`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Upper and Lower Control Limits for a Standard Deviation Chart |
| [`limits_r`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Upper and Lower Control Limits for a Range Chart |
| [`limits_mr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Get Upper and Lower Control Limits for a Moving Range Chart |
| [`ggxbar`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Average Control Chart with ggplot |
| [`ggs`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Standard Deviation Chart with ggplot |
| [`ggr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Range Chart with ggplot |
| [`ggmr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Moving Range Chart with ggplot |
| [`ggp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Fraction Defective (p) Chart in ggplot |
| [`ggnp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Number of Defects (np) Chart in ggplot |
| [`ggu`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Defects per Product (u) Chart in ggplot |
| [`cp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Capability Index (for centered, stable processes) |
| [`pp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Process Performance Index (for centered, unstable processes) |
| [`cpk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Capability Index (for uncentered, stable processes) |
| [`ppk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Process Performance Index (for uncentered, unstable processes) |
| [`get_index`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Bootstrap Process Capability/Performance Index with Confidence Intervals |
| [`spc_tests_from`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Run the 8 Tests for Special Causes on Any Control Chart |
| [`spc_tests`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.R) | Is This Process Stable? The 8 Tests for Special Causes |

### `functions_k.R`

| Function | Description |
|----------|-------------|
| [`qk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_k.R) | k-factor Quantiles |
| [`rk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_k.R) | k-factor Random Deviates |
| [`pk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_k.R) | k-factor Cumulative Distribution Function |
| [`dk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_k.R) | k-factor Probability Density Function |

### `functions_reliability.R`

| Function | Description |
|----------|-------------|
| [`f`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_reliability.R) | Failure Function |
| [`r`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_reliability.R) | Reliability Function |
| [`z`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_reliability.R) | Failure Rate Function |
| [`h`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_reliability.R) | Accumulative Hazard Function |
| [`afr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_reliability.R) | Average Failure Rate Function |

### `functions_mle.R`

| Function | Description |
|----------|-------------|
| [`plife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Failure Function F(t) for the Exponential, Weibull, Gamma or Lognormal |
| [`dlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Density f(t) for Any of the Four Life Distributions |
| [`qlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Quantile: Time by Which a Share p Has Failed |
| [`rlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Random Failure Times |
| [`hlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Cumulative Hazard H(t) |
| [`get_mle`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Fit One Life Distribution by Maximum Likelihood: `get_mle(times)` for a vector of failure times (the easy case), or a crosstab; censored or complete |
| [`get_expected`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Observed and Expected Failures by Cell, Including the Last Cell for Units Still Running |
| [`get_chisq`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Chi-Squared Goodness-of-Fit Test (last cell to infinity, cells merged to 5 expected) |
| [`get_fit`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.R) | Fit and Test All Four Life Distributions at Once, Highest Log-Likelihood First |

### `functions_planning.R`

| Function | Description |
|----------|-------------|
| [`plan_test`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_planning.R) | Plan a Life Test: Solve for Units, Test Time, Failures Allowed or a Life Parameter |

## Python Functions

### `functions_distributions.py`

| Function | Description |
|----------|-------------|
| [`hist`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Make a quick histogram |
| [`skewness`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Calculate skewness |
| [`kurtosis`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Calculate kurtosis |
| [`seq`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate a sequence of numbers |
| [`density`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Estimate density using Gaussian KDE |
| [`tidy_density`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Create tidy dataframe of density values |
| [`approxfun`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Approximate a data.frame of x and y data into a function |
| [`exp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Euler's number |
| [`dnorm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Normal distribution PDF |
| [`pnorm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Normal distribution CDF |
| [`qnorm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Normal distribution quantile function |
| [`rnorm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random normal values |
| [`dexp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Exponential distribution PDF |
| [`pexp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Exponential distribution CDF |
| [`qexp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Exponential distribution quantile function |
| [`rexp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random exponential values |
| [`dweibull`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Weibull distribution PDF |
| [`pweibull`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Weibull distribution CDF |
| [`qweibull`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Weibull distribution quantile function |
| [`rweibull`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random Weibull values |
| [`dgamma`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Gamma distribution PDF |
| [`pgamma`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Gamma distribution CDF |
| [`qgamma`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Gamma distribution quantile function |
| [`rgamma`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random gamma values |
| [`dpois`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Poisson distribution PMF |
| [`ppois`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Poisson distribution CDF |
| [`qpois`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Poisson distribution quantile function |
| [`rpois`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random Poisson values |
| [`dbinom`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Binomial distribution PMF |
| [`pbinom`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Binomial distribution CDF |
| [`qbinom`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Binomial distribution quantile function |
| [`rbinom`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random binomial values |
| [`dunif`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Uniform distribution PDF |
| [`punif`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Uniform distribution CDF |
| [`qunif`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Uniform distribution quantile function |
| [`runif`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_distributions.py) | Generate random uniform values |

### `functions_models.py`

| Function | Description |
|----------|-------------|
| [`lm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_models.py) | Create a linear model |
| [`tidy`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_models.py) | Create a tidy data.frame of model coefficient statistics |
| [`glance`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_models.py) | Summarize a model with a glance as a data.frame of model statistics |

### `functions_process_control.py`

| Function | Description |
|----------|-------------|
| [`describe`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Describe a vector x |
| [`ggprocess`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Make a Process Overview Diagram |
| [`get_stat_s`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Subgroup Statistics |
| [`get_stat_t`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Total Statistics |
| [`get_labels`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Labels from Subgroup Statistics |
| [`rnorm`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Generate random normal values |
| [`dn`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Calculate control constants for range charts |
| [`bn`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Calculate control constants for standard deviation charts |
| [`limits_avg`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Upper and Lower Control Limits for an Averages Chart |
| [`limits_s`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Upper and Lower Control Limits for a Standard Deviation Chart |
| [`limits_r`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Upper and Lower Control Limits for a Range Chart |
| [`limits_mr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Get Upper and Lower Control Limits for a Moving Range Chart |
| [`ggxbar`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Average Control Chart with ggplot |
| [`ggavg`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Average Control Chart with ggplot (alias for ggxbar) |
| [`ggs`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Standard Deviation Chart with ggplot |
| [`ggr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Range Chart with ggplot |
| [`ggmr`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Moving Range Chart with ggplot |
| [`ggp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Fraction Defective (p) Chart in ggplot |
| [`ggnp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Number of Defects (np) Chart in ggplot |
| [`ggu`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Defects per Product (u) Chart in ggplot |
| [`cp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Capability Index (for centered, stable processes) |
| [`pp`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Process Performance Index (for centered, unstable processes) |
| [`cpk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Capability Index (for uncentered, stable processes) |
| [`ppk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Process Performance Index (for uncentered, unstable processes) |
| [`get_index`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Bootstrap Process Capability/Performance Index with Confidence Intervals |
| [`spc_tests_from`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Run the 8 Tests for Special Causes on Any Control Chart |
| [`spc_tests`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_process_control.py) | Is This Process Stable? The 8 Tests for Special Causes |

### `functions_factorial.py`

| Function | Description |
|----------|-------------|
| [`effects_factorial`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.py) | Table of Factorial Effects |
| [`se_factorial`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.py) | Standard Error of Each Factorial Effect |
| [`dbar_oneway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.py) | One-Way (Main) Effect |
| [`dbar_twoway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.py) | Two-Way Interaction Effect |
| [`dbar_threeway`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_factorial.py) | Three-Way Interaction Effect |

### `functions_kfactors.py`

| Function | Description |
|----------|-------------|
| [`qk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_kfactors.py) | k-factor Quantiles |
| [`rk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_kfactors.py) | k-factor Random Deviates |
| [`pk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_kfactors.py) | k-factor Cumulative Distribution Function |
| [`dk`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_kfactors.py) | k-factor Probability Density Function |

### `functions_crosstab.py`

| Function | Description |
|----------|-------------|
| [`crosstab`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_crosstab.py) | Crosstabulate Data into intervals where r >= 5 |

### `functions_mle.py`

| Function | Description |
|----------|-------------|
| [`plife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Failure Function F(t) for the Exponential, Weibull, Gamma or Lognormal |
| [`dlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Density f(t) for Any of the Four Life Distributions |
| [`qlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Quantile: Time by Which a Share p Has Failed |
| [`rlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Random Failure Times |
| [`hlife`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Cumulative Hazard H(t) |
| [`get_mle`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Fit One Life Distribution by Maximum Likelihood: `get_mle(times)` for a vector of failure times (the easy case), or a crosstab; censored or complete |
| [`get_expected`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Observed and Expected Failures by Cell, Including the Last Cell for Units Still Running |
| [`get_chisq`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Chi-Squared Goodness-of-Fit Test (last cell to infinity, cells merged to 5 expected) |
| [`get_fit`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_mle.py) | Fit and Test All Four Life Distributions at Once, Highest Log-Likelihood First |

### `functions_planning.py`

| Function | Description |
|----------|-------------|
| [`plan_test`](https://github.com/timothyfraser/sysen/tree/main/functions/functions_planning.py) | Plan a Life Test: Solve for Units, Test Time, Failures Allowed or a Life Parameter |
