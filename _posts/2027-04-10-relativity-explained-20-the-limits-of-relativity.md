---
title: "Relativity, Explained (20/20): The Limits of Relativity"
date: 2027-04-10 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, singularities, quantum-gravity, planck-scale, black-holes, penrose, lorentz-invariance, spacetime, series]
math: true
description: "General relativity predicts its own breakdown, and the evidence for where it stops is thin. Penrose's 1965 theorem and the Hawking-Penrose theorem of 1970 show that classical collapse ends in incomplete paths; a body dropped into a Schwarzschild black hole has pi GM/c^3 of proper time left at the horizon (15.5 microseconds for one solar mass, 62 seconds for four million), and the curvature reaches the Planck value about 1.4e-22 m from the centre of a solar-mass hole, long before r = 0. The Planck length is 1.616e-35 m, and the 31 GeV photon of GRB 090510 carries 2.5e-18 of the Planck energy. Observed bounds (GW170817, GRB 090510), a calculated but unobservable quantum correction, untested quantum-gravity proposals and philosophical interpretation are kept in separate bins, with what was read from each source."
---

**Where this sits:** Part IV of IV - Evidence, interpretation and open questions. This is article 20 of 20 in *Relativity, Explained*, the last one. Article 19 sorted the theory's statements into frame-dependent, invariant and path-dependent. This article asks where the theory itself stops: what it says about its own breakdown, what the evidence does and does not show about the regime beyond it, and which parts of the discussion are physics and which are interpretation.

![The four parts of the series as a row of boxes, with Part IV, Evidence, interpretation and open questions, highlighted, above a strip of twenty numbered cells with cell 20 highlighted.]({{ '/assets/pic/relativity-post-20-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part IV, highlighted, covers articles 17 to 20; this is article 20. The grouping is this series' own._

A physical theory is a claim with a range. Newton's mechanics works for planets and cannon balls and fails for particles near the speed of light; special relativity works for flat spacetime and fails where gravity is strong; general relativity works for everything it has been checked against and predicts, in its own equations, a place where it ceases to make sense. Four questions organise this article. What does the theory say about its own breakdown, and how is that shown? How far have measurements pushed it, and what would a deviation look like? Why is a quantum theory of gravity wanted, and what is actually known about it? And which questions in this area can be settled by measurement, and which cannot?

## The setting and its conditions

- **Frames and units.** Calculations use general relativity as set out in articles 11 to 16: geodesics, curvature and the Schwarzschild solution of article 15. Distances are in metres and times in seconds unless a table says otherwise, and $$G = c = 1$$ is used only where the text says so.
- **Three different meanings of "limit".** A *tested range* is the set of conditions in which a prediction has been compared with data. An *internal breakdown* is a place where the theory's own equations stop giving answers. A *conflict with another theory* is a place where two well-supported theories cannot both be applied as they stand. The sections below take them in that order, and the answer differs for each.
- **Sources read.** [Penrose (1965)](https://doi.org/10.1103/PhysRevLett.14.57), "Gravitational Collapse and Space-Time Singularities": the full three pages, and the sentence quoted below was checked against a rendering of the printed page. The [abstract of Hawking and Penrose (1970)](https://doi.org/10.1098/rspa.1970.0021); the paper's body was not read. The Stanford Encyclopedia of Philosophy entries on [spacetime singularities](https://plato.stanford.edu/entries/spacetime-singularities/), read through the definition of singularities and the discussion of the lack of a settled definition, and [absolute and relational space and motion](https://plato.stanford.edu/entries/spacetime-theories/), the part on general relativity. [Carlip (2001)](https://arxiv.org/abs/gr-qc/0108040), a review of quantum gravity: the abstract and the passages found by searching the full text on whether gravity must be quantized, on the conceptual problems including a minimal length, and on nonrenormalizability; the review as a whole was not read. [Donoghue (1994)](https://arxiv.org/abs/gr-qc/9405057), on general relativity as an effective field theory: the abstract, the introduction and the section giving the form of the quantum correction to the Newtonian potential. [Abbott et al. (2017)](https://arxiv.org/abs/1710.05834), GW170817 and GRB 170817A: the abstract, with the body searched for the passages on the speed of gravity. The [Fermi collaborations (2009)](https://arxiv.org/abs/0908.1832) on GRB 090510: the abstract, the section on Lorentz-invariance violation and the limits table. The [NIST CODATA values](https://physics.nist.gov/cuu/Constants/index.html) of the constants used.
- **Not read.** Hawking and Penrose's proofs; the theorems of Hawking and Geroch; the literature on cosmic censorship; any review of quantum gravity written after 2001; the string-theory and loop-quantum-gravity literature itself; observational cosmology and dark energy. Statements about the present state of quantum gravity are limited by that gap.
- **Own calculations.** Every number labelled as computed here came from code and was checked a second way, as listed in the section on checking. The sorting into five kinds of claim is this article's own organisation.

## Where the theory stops by its own account: singularities

Article 15 described the interior of a black hole with its centre at $$r = 0$$, where the equations give infinite curvature. The question here is how strongly that follows from the theory, because a solution with a singularity could be an artefact of perfect symmetry. Penrose's 1965 paper opens on exactly that doubt. The spherical solution has a singularity at the centre, but the paper asks: "Could not the presence of perturbations which destroy the spherical symmetry alter the situation drastically?"

The paper's answer is a theorem. It shows that once a collapsing body has formed what Penrose calls a *trapped surface*, "deviations from spherical symmetry cannot prevent space-time singularities from arising". A trapped surface is a closed two-dimensional surface from which both the inward-going and the outward-going light rays that start perpendicular to it converge. Inside it, even light cannot make the surface larger. The theorem's assumptions are stated in the paper: Einstein's equations, a non-negative energy condition on matter, a Cauchy hypersurface (a surface on which initial data fix the whole evolution), and the trapped surface. They are inconsistent with one more assumption, that every null geodesic can be extended to arbitrarily large values of its parameter. The conclusion is that, under the first set of assumptions, some light rays must come to an end after a finite parameter.

Hawking and Penrose (1970) removed some of the assumptions. Their abstract says "space-time singularities are to be expected if either the universe is spatially closed", or there is an object undergoing collapse with a trapped surface, or a third condition on the past light cone of a point holds. The four physical assumptions it lists include that "Einstein's equations hold (with zero or negative cosmological constant)" and an energy condition, and the abstract states the criterion: "timelike or null geodesic incompleteness is used here as the indication of the presence of space-time singularities".

**What incompleteness means.** The Stanford Encyclopedia's entry puts the meaning in a picture: a particle or observer following such a path would "run out of world" after a finite time. The path is a worldline that cannot be continued and has finite proper time, the quantity of article 19. The entry also says that the work of Penrose, Hawking and others "produced no consensus on what ought to count as a necessary condition for singular structure", and so "no consensus on a fixed definition for it". Its first sentence gives the working idea: "A spacetime singularity is a breakdown in spacetime, either in its geometry or in some other basic physical structure."

### Worked example: how long until the end?

Take a body dropped from rest at the horizon radius $$r_0 = 2GM/c^2$$ of a Schwarzschild black hole, radially inward. In units with $$G = c = 1$$ its proper time to reach $$r = 0$$ is

$$\tau = \int_0^{2M} \frac{dr}{\sqrt{2M/r - 1}} = \pi M.$$

**Optional algebra.** For radial free fall from rest at $$r_0$$, energy conservation per unit mass gives $$(dr/d\tau)^2 = 2M/r - 2M/r_0$$. Setting $$r_0 = 2M$$ gives the integrand above, and the substitution $$r = 2M\sin^2\theta$$ turns it into $$4M\int_0^{\pi/2}\sin^2\theta\,d\theta = \pi M$$. Restoring units, $$\tau = \pi GM/c^3$$. The integral was also computed numerically to 15 digits and symbolically, and both agree. This is the infall in one specific case; other histories give other values, and this article does not claim a general bound.

Table 1 evaluates it for three masses. The 4-million-solar-mass row is an illustrative round number chosen to be of the order of a large galactic black hole, not a measured one.

| Mass | Horizon radius $$2GM/c^2$$ | Proper time from the horizon to $$r = 0$$, $$\pi GM/c^3$$ |
|---|---|---|
| 1 solar mass | 2.954 km | 15.5 microseconds |
| 10 solar masses | 29.54 km | 155 microseconds |
| 4 million solar masses | 1.182e10 m | 61.9 seconds |

The numbers show that, for the classical theory, the end is not far away in proper time and not at all gradual. A body that crosses a stellar-mass horizon has well under a millisecond left, and the classical solution assigns it no further proper time.

### What the theorems do not say

The theorems say that, given their assumptions, geodesics are incomplete. They do not say that infinite density exists, and they do not locate the breakdown with a precise measure of curvature. They do not say what replaces the classical description. Penrose's own paper lists the alternatives, "at least one of the following holds": "Negative local energy occurs", Einstein's equations are violated, the space-time manifold is incomplete, or "The concept of space-time loses its meaning at very high curvatures", which he qualifies as "possibly because of quantum phenomena". He adds that the four possibilities are "somewhat interrelated". A 1965 paper therefore already treats the incompleteness as a pointer to a regime where the classical theory does not apply, not as a description of what happens there.

## How strong must the curvature get? The Planck scale

Which regime is that? Dimensional analysis gives a candidate. Three constants enter any theory of gravity that is relativistic and quantum: the speed of light $$c$$, Newton's constant $$G$$ and Planck's constant $$\hbar$$. Exactly one combination has units of length, $$\ell_P = \sqrt{\hbar G/c^3}$$, and the same constants give a time, a mass and an energy. Table 2 lists them, computed from the CODATA 2022 values of $$G$$, $$\hbar$$ and $$c$$ and compared with NIST's published values of the derived quantities.

| Quantity | Formula | Computed here | NIST value |
|---|---|---|---|
| Planck length | $$\sqrt{\hbar G/c^3}$$ | 1.616255e-35 m | 1.616255e-35 m |
| Planck time | $$\ell_P / c$$ | 5.391246e-44 s | 5.391247e-44 s |
| Planck mass | $$\sqrt{\hbar c/G}$$ | 2.176434e-8 kg | 2.176434e-8 kg |
| Planck energy | $$m_P c^2$$ | 1.220890e19 GeV | 1.220890e19 GeV |

The last digit of the time differs by rounding. A short argument shows why this length is where both theories must matter. A mass $$m$$ has a quantum size, its reduced Compton wavelength $$\hbar/(mc)$$, and a gravitational size, the Schwarzschild radius $$2Gm/c^2$$. They are equal at $$m = m_P/\sqrt{2}$$, where both are 2.2857e-35 m, of the order of the Planck length. That is a heuristic: it says where neither description can be ignored, not what the right description is.

The next question is how the classical curvature of a black hole compares with that scale. For the Schwarzschild solution, the curvature invariant called the Kretschmann scalar is

$$K = \frac{48\,r_g^2}{r^6}, \qquad r_g = \frac{GM}{c^2},$$

in units of m$$^{-4}$$. At the horizon, $$r = 2r_g$$, it equals $$3/(4 r_g^4)$$, which falls as the mass grows. Inside, it grows without limit as $$r \to 0$$. Setting $$K = 1/\ell_P^4$$, an own convention for a curvature scale at which Planck-scale effects would be expected, gives the radius $$r_* = (48\,r_g^2\,\ell_P^4)^{1/6}$$. Table 3 gives the results.

| Mass | $$K$$ at the horizon (m$$^{-4}$$) | $$r_*$$ where $$K = 1/\ell_P^4$$ | $$r_*$$ in Planck lengths |
|---|---|---|---|
| 1 solar mass | 1.576e-13 | 1.39e-22 m | 8.6e12 |
| 10 solar masses | 1.576e-17 | 2.99e-22 m | 1.9e13 |
| 4 million solar masses | 6.155e-40 | 2.20e-20 m | 1.4e15 |

![Log-log plot of the Kretschmann scalar against radius for three black hole masses, three nearly parallel falling lines, each with a circle at its horizon and a diamond where it crosses a dashed horizontal line marking the Planck curvature.]({{ '/assets/pic/relativity-post-20-curvature.png' | relative_url }})
_Figure 1. The curvature of three Schwarzschild black holes. Circles: horizons. Diamonds: where the curvature reaches one over the Planck length to the fourth power. The classical solution continues to $$r = 0$$; where the theory should stop being trusted is an inference from the units, not an observation. Own calculation._

Two readings follow, and the second is as important as the first. First, at the horizon of a large black hole the curvature is small, 6e-40 per metre to the fourth for the 4-million-solar-mass case, and the classical theory has no problem there. Second, the Planck curvature is reached at a radius about $$10^{13}$$ to $$10^{15}$$ Planck lengths from the centre, not at the centre. The classical solution has already left its likely range of validity far before the singularity, by this measure. Whether the measure itself is right is not established by any source read here.

## Why a quantum theory of gravity is wanted

General relativity treats spacetime as a classical field with definite values. Everything else that has been measured fits quantum theory. The review by Carlip begins by asking whether quantizing gravity is necessary at all, and gives the honest status: "there is not yet any direct experimental evidence that gravity is quantized". The argument for it is therefore one of consistency, not of data. Carlip gives several versions. The obvious objection to an unquantized gravitational field, he writes, is that it "could lead to a violation of the uncertainty principle". The simplest hybrid, in which the Einstein equations are sourced by the expectation value of the matter stress-energy, $$G_{\mu\nu} = 8\pi G \langle\psi|T_{\mu\nu}|\psi\rangle$$, is the "semiclassical gravity" of Moller and Rosenfeld, and he says that "further difficulties arise in more detailed proposals". The review is a 2001 text, and this article has not checked how any of these arguments have developed since.

### Quantizing in the ordinary way fails at high energy

The ordinary route is to treat the gravitational field as a quantum field on a flat background, in the way electromagnetism was treated. Carlip states what goes wrong. "The problem with a nonrenormalizable theory is that the effective action contains infinitely many terms, each with an undetermined coupling constant, thus drastically limiting predictive power." Every higher power of curvature can appear, each with a coefficient that must be measured, and at the Planck scale all of them are of the same size, so the theory predicts nothing there.

### An effective field theory works at low energy

Donoghue's 1994 paper turns the problem into a method. Its abstract says the approach "allows a natural separation of the (known) low energy quantum effects from the (unknown) high energy contributions", and that within it "gravity is a well behaved quantum field theory at ordinary energies". Quantum corrections are small and calculable at large distances; what happens near the Planck scale is left to the unknown complete theory. The paper writes the leading corrections to the Newtonian potential between two masses in the form

$$V(r) = -\frac{G m_1 m_2}{r}\left[1 + a\,\frac{G(m_1 + m_2)}{r c^2} + b\,\frac{G\hbar}{r^2 c^3} + \dots\right],$$

with the first correction classical, the second quantum, and a number $$b$$ that the paper calculates. The value of $$b$$ is not used here. What matters is the size of the dimensionless factor $$G\hbar/(r^2c^3) = (\ell_P/r)^2$$. At $$r = 1$$ m it is 2.6e-70. At the horizon radius of a solar-mass black hole, 2.954 km, it is 3.0e-77. A quantum correction of that size cannot be measured by any means that exist, and the effective theory is clear that this is what its equations say, not a defect.

### A minimal length, as one proposal

Carlip also describes why many authors expect a smallest length. Analyses of the measurement process suggest a modified uncertainty relation of the form $$\Delta x \ge \hbar/\Delta p + L^2\,\Delta p/\hbar$$ with $$L$$ "of the order of the Planck length". He adds that the analyses "differ in detail, and should not be taken as the final word". The shape of the relation is easy to check. The right-hand side has a minimum where its derivative vanishes, at $$\Delta p = \hbar/L$$, and there it equals $$2L$$. A symbolic calculation confirmed that. In the modified relation, making the momentum spread larger stops improving the position resolution, and Figure 2 shows the turn.

![Log-log plot of position spread against momentum spread: a dashed straight line for the ordinary relation and a solid curve that follows it, bottoms out at 2L, and rises again.]({{ '/assets/pic/relativity-post-20-uncertainty.png' | relative_url }})
_Figure 2. The form of the modified uncertainty relation quoted in Carlip (2001), with $$L$$ of the order of the Planck length. The curve is an illustration of that form, not a measured relation._

## What has been measured at the edges

Two measurements bear on the assumptions that general relativity and special relativity share, and each is a bound, not a detection of new physics.

**Speed of gravity.** On 17 August 2017 the Advanced LIGO and Virgo detectors recorded gravitational waves from a merging pair of neutron stars, GW170817, and the Fermi and INTEGRAL gamma-ray instruments recorded a burst, GRB 170817A. The abstract of Abbott et al. reports that the gamma rays arrived 1.74 plus or minus 0.05 seconds after the gravitational wave and uses that delay to "constrain the difference between the speed of gravity and the speed of light" to lie between -3e-15 and +7e-16 times the speed of light. The probability of the near-simultaneous coincidence occurring by chance is given as 5.0e-8. The bound is on the difference between two speeds; it assumes the emission times of the two signals are close, which the paper discusses and this article did not examine beyond its abstract.

**Energy dependence of the speed of light.** A violation of Lorentz invariance at the Planck scale could make photon speed depend slightly on photon energy. The Fermi collaborations' analysis of the short gamma-ray burst GRB 090510 detected a 31 GeV photon. The abstract states that this sets limits "requiring for the first time a quantum-gravity mass scale significantly above the Planck mass". Their Table 2 gives lower limits on the linear case of 1.19, 3.42, 5.63 and 10.0 Planck masses under four assumptions about when the emission began, and a limit that associates the photon with the contemporaneous low-energy spike gives more than 100. The paper also says that "models with n > 1 are not significantly constrained by our results", where $$n$$ is the power of energy over the quantum-gravity mass in the speed difference. The photon's energy is 31 GeV divided by 1.22089e19 GeV, or 2.5e-18, of the Planck energy; the test is sensitive only because a speed difference that tiny accumulates over a path of cosmological length.

Both results are what the edge of the tested range looks like. Each excludes a particular proposal about how the theory might fail, in one regime, at a stated precision, and finds no deviation. Neither excludes others, and neither reaches curvatures anywhere near those of Table 3.

## Five kinds of claim, kept apart

Figure 3 sorts the items above by what supports them. The groups are this article's own, and the point of the figure is that the same sentence, "relativity breaks down at the Planck scale", can be built from claims of very different strength.

![A table with six rows. Observed bound: GW170817 and GRB 170817A speed comparison. Observed bound: GRB 090510 photon of 31 GeV and linear Lorentz-invariance violation limits. Theorem in classical GR: singularity theorems. Calculated, not observed: low-energy quantum correction to the Newtonian potential. Proposed, untested: quantum gravity programs. Interpretation: absolute or relational spacetime. Each row names its source and what was read.]({{ '/assets/pic/relativity-post-20-evidence.png' | relative_url }})
_Figure 3. Five kinds of claim about the limits of relativity, each with its source and what was read of it. The grouping is this article's own._

- **Observed bounds** (rows 1 and 2) are data. They state what was measured, with a precision, under assumptions the papers spell out.
- **A theorem in classical relativity** (row 3) is a mathematical result about the theory. It tells what the theory implies, not what nature does.
- **A calculation inside an effective theory** (row 4) predicts a real effect that is too small to measure. It is evidence that the framework is coherent, and is not evidence for any particular complete theory.
- **Proposed programs** (row 5) are attempts at the complete theory. Carlip's 2001 abstract says: "Despite recent progress in string theory and loop quantum gravity, a complete solution remains out of reach." No source read here establishes what has changed in the years since, and this article makes no claim about the current standing of any program.
- **Interpretation** (row 6) is the subject of the next section.

## Physics and interpretation

A question belongs to physics if two answers to it predict different measurements. A question belongs to interpretation if they do not. The distinction is easy to state and harder to apply, and four cases show the difference.

1. **"Is the speed of gravity equal to the speed of light?"** Physics. Two answers differ in the arrival time of a signal, and GW170817 bounds the difference.
2. **"Do geodesics in a collapsing black hole end?"** Physics within the theory, as a theorem with stated assumptions. Whether the world has a singularity is a question about the regime where the theory is not expected to apply, and as of the sources read it has no empirical answer.
3. **"Is the Planck length the smallest possible length?"** Not established. It is a unit built from three constants. Carlip presents a minimal length as an expectation from analyses of measurement that "should not be taken as the final word". A unit with that name being the smallest meaningful distance is a proposal.
4. **"Is spacetime a thing that exists, or only a system of relations among events?"** Interpretation, so far as the theory's predictions go. The Stanford Encyclopedia's entry on the debate finds that general relativity leaves the question open: it leaves absolutists and relationists in a "frustrating and perplexing quandary": its anti-Machian models suggest that rotation and acceleration stay absolute, and its Mach-friendly models suggest that all motion is relative. Article 19's observation applies: what every observer can agree on, the invariants, is not in dispute. What those invariants are made of is.

Article 19 separated relativity from relativism, the claim that everything depends on the observer. The same discipline applies here in the other direction. The statement that relativity has limits is not the statement that relativity is wrong, and it is not the statement that it has been replaced.

## Where the analogies stop

The usual picture is that general relativity will relate to a future theory as Newtonian gravity relates to general relativity: as a limit that is excellent in its domain. The picture is probably useful and has two weaknesses.

- **How the limit was found.** Newton's mechanics was shown to have a limit by measurements, the speed of light among them, in the early articles of this series. The limits discussed here are found so far from the theory itself and from dimensional analysis, as in the section on the Planck scale, and from the constraints reported above. The sources read here report no observed failure of general relativity. This article does not survey cosmology, where other open questions exist.
- **What the successor must contain.** General relativity reduces to Newtonian gravity for weak fields and slow speeds, and that is how the older theory is recovered. Whether a successor has such a regime of agreement is not known, and nothing here says what it would look like. The one structural statement available is the effective-field-theory one: at ordinary energies, a quantum treatment of gravity gives general relativity with tiny corrections.

A second common picture is that a singularity is a place, a point of infinite density, and a black hole's centre is where the universe ends. The theorems speak of paths that cannot be continued, in the model. A place where a model fails is not an observed place.

## How the numbers were checked

- **Planck units.** A 40-digit computation from the CODATA 2022 values of $$G$$, $$\hbar$$ and $$c$$ gave the four values of Table 2, which match NIST's published values, with the Planck time differing in the last digit by rounding. The same computation gave 31 GeV / $$E_P$$ = 2.539e-18 and the equal Compton and Schwarzschild sizes of 2.285730e-35 m at $$m_P/\sqrt{2}$$.
- **Kretschmann scalar.** The result $$K = 48 r_g^2/r^6$$ was recomputed independently by building the Christoffel symbols and Riemann tensor of the Schwarzschild metric symbolically and contracting; the result was exactly $$48M^2/r^6$$ with $$G = c = 1$$. Table 3 uses it with $$M_\odot = 1.989 \times 10^{30}$$ kg, a round value chosen for illustration.
- **Proper time of infall.** The integral was evaluated by numerical quadrature at 40 digits, 3.14159265358979 against $$\pi$$, and symbolically, giving $$\pi M$$ exactly. Table 1 multiplies by $$GM_\odot/c^3$$ for the stated masses.
- **Minimal length.** The minimum of $$1/p + p$$ was found symbolically at $$p = 1$$ with value 2, which is the statement $$\Delta x_{\min} = 2L$$.
- **Quantum correction size.** $$(\ell_P/r)^2$$ was computed at $$r = 1$$ m and at the solar-mass horizon radius.
- **Figures.** Figures 1 to 3 and the stage diagram were drawn from those numbers and from the cited tables, and each was inspected for overlapping text and for labels sitting on the lines they describe.
- **Quotations.** Every quotation was checked as a string against the text of its source after normalising whitespace and typographic quotes. Penrose's passage, whose embedded text is garbled, was checked against a rendering of the printed page.

The scripts and their output are kept with the series working files.

## What the sources support

- **Penrose 1965.** Supports the statement of the problem, the trapped-surface theorem in outline, its assumptions, and the list of four alternatives with its remark on quantum phenomena. The proof in the middle of the paper was not worked through.
- **Hawking and Penrose 1970 (abstract).** Supports the three conditions, the four stated assumptions and the use of geodesic incompleteness as the criterion.
- **Stanford Encyclopedia, singularities.** Supports the definition, the "run out of world" picture and the lack of a settled definition. **Stanford Encyclopedia, absolute and relational space.** Supports the quandary sentence about general relativity.
- **Carlip 2001.** Supports the status of the question in 2001, the lack of direct evidence of quantization, the nonrenormalizability problem and the modified uncertainty relation as one expectation. Nothing after 2001 was read.
- **Donoghue 1994.** Supports the effective-field-theory statement and the form of the correction. It does not support the numerical value of $$b$$, which this article does not use.
- **Abbott et al. 2017, Fermi collaborations 2009.** Support the bounds quoted from their abstracts and, for the Fermi paper, Table 2 and the statement on $$n > 1$$. The assumptions behind each bound were not examined in full.
- **NIST.** Supports the constants and the Planck units.
- **Not supported by these sources.** The estimate of where the Planck curvature is reached, the choice of $$K = 1/\ell_P^4$$ as the marker, the Compton-Schwarzschild argument as heuristics, the reading of the infall time, the five-way grouping, the four test cases for physics versus interpretation and the discussion of analogies are this article's own reasoning and are marked where they appear.

## Scope

This article covers the internal limit of general relativity (singularities), the Planck scale as the expected regime of a quantum description, the standing of two measured bounds, and the division between observation, theorem, calculation, proposal and interpretation. It does not treat any specific quantum-gravity program, the information problem of black holes, cosmological singularities, inflation, dark matter or dark energy, cosmic censorship, or the current literature on any of them. It does not claim that general relativity will be replaced, and it does not claim that it will not.

## The series in one paragraph

Twenty articles ran from a clash of three well-supported ideas to the point where the theory that resolved it stops. Along the way the same few structures did the work: operational definitions of time and distance, the invariant interval, proper time along a path, and geometry fixed by matter and energy. What the theory says about the world is what every observer can agree on and what can be computed from a measurement. That is where it has been tested, to the precision of Part IV, and the same discipline marks its edge: the question of what lies past the singularity or below the Planck length is, in the sources read here, a question the theory raises and does not answer.

## Sources

- Penrose, R. (1965). [Gravitational Collapse and Space-Time Singularities](https://doi.org/10.1103/PhysRevLett.14.57), Physical Review Letters 14, 57.
- Hawking, S. W. and Penrose, R. (1970). [The singularities of gravitational collapse and cosmology](https://doi.org/10.1098/rspa.1970.0021), Proceedings of the Royal Society A 314, 529 (abstract read).
- [Singularities and Black Holes](https://plato.stanford.edu/entries/spacetime-singularities/), Stanford Encyclopedia of Philosophy (revision of 13 July 2025).
- [Absolute and Relational Space and Motion: Post-Newtonian Theories](https://plato.stanford.edu/entries/spacetime-theories/), Stanford Encyclopedia of Philosophy (revision of 19 July 2021).
- Carlip, S. (2001). [Quantum Gravity: a Progress Report](https://arxiv.org/abs/gr-qc/0108040), Reports on Progress in Physics 64, 885 (selected passages read).
- Donoghue, J. F. (1994). [General relativity as an effective field theory: The leading quantum corrections](https://arxiv.org/abs/gr-qc/9405057), Physical Review D 50, 3874.
- Abbott, B. P. et al. (2017). [Gravitational Waves and Gamma-Rays from a Binary Neutron Star Merger: GW170817 and GRB 170817A](https://arxiv.org/abs/1710.05834), The Astrophysical Journal Letters (abstract and selected passages read).
- Fermi GBM/LAT Collaborations (2009). [Testing Einstein's special relativity with Fermi's short hard gamma-ray burst GRB090510](https://arxiv.org/abs/0908.1832) (abstract and Lorentz-invariance section read).
- NIST. [Fundamental Physical Constants](https://physics.nist.gov/cuu/Constants/index.html), CODATA 2022 recommended values.
