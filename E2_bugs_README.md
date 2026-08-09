# Bugs for Experiment E2

## Real Bug Files
./samples/buldLoadPhotinus (HIT01 to HIT08.java)

## Rationale
We selected our sample of software bugs using four criteria:

1. **Replicability** — bugs from popular open-source projects, so source code and bug reports are easy for others to access and reproduce.
2. **Intra-procedural scope** — faults confined to a single Java method, as a starting point before tackling more complex inter-procedural bugs.
3. **Diversity of location and size** — faults spread across all four types of code elements and across methods of varying size, to evaluate how fault localization outcomes are affected by fault type, code element, and source code size.
4. **Difficulty of manual localization** — faults that are typically hard to find by code inspection alone, such as null pointer dereferencing and missing code.

We considered several open-source repositories, including Eclipse Bugzilla, GitHub, Apache Bugzilla, and [Defects4J](https://github.com/rjust/defects4j). We settled on Defects4J because it already provides everything needed to set up the experiment: failure messages, tests reproducing each failure, and both the faulty and fixed versions of the source code.

We selected **8 bugs from 4 popular projects** available in Defects4J ([Just et al., 2014](https://doi.org/10.1145/2610384.2628055)): Joda-Time, JFreeChart, Apache Commons Lang, and Closure Compiler. The faulty methods range from **7 to 78 lines of code**, measured in both LOC and [Halstead Volume](https://en.wikipedia.org/wiki/Halstead_complexity_measures), and cover diverse failure types — wrong range, wrong variable, exception raised, wrong output, null pointer dereferencing, and wrong format.

## Selected Bugs (Failing Java Methods)

| Project | LOC | Failure Explanation |
|---|---|---|
| Joda-Time | 23 | Wrong range; missing validation in a conditional variable |
| JFreeChart | 7 | Wrong range; wrong variable used in a conditional |
| Commons Lang | 23 | Exception raised; wrong variable in a loop conditional |
| JFreeChart | 78 | Wrong output; wrong field in a conditional method call |
| Commons Lang | 7 | Exception raised; wrong type casting in a conditional |
| Closure Compiler | 28 | Wrong output; missing conditional around a method call |
| Commons Lang | 12 | Exception raised; null pointer dereferencing via a loop method-call variable |
| Commons Lang | 33 | Wrong format; missing conditional on a variable |
