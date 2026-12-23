---
title: "Relativity, Explained (2/20): The Speed of Light"
date: 2027-04-04 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, speed-of-light, romer, einstein, metre, series]
math: true
description: "What the number 299,792,458 m/s refers to: how Romer's Jupiter-moon timings showed that light takes time, why Einstein's definition of c rests on a round trip, why the metre is now defined through c, and what a 1964 CERN experiment measured about light from a source moving at 0.99975 of c. Second of 20 articles."
---

**Where this sits:** Part I of IV - The problem. This is article 2 of 20 in *Relativity, Explained*. Article 1 set three well-supported ideas side by side - the Galilean rule for adding speeds, the principle of relativity and Maxwell's single built-in speed for light - and showed that they cannot all hold. This article takes the third idea apart: what "the speed of light" refers to, how a finite value was first established, what a measurement of it consists of, and what has been tested about whether it depends on the motion of the source. Article 3 then turns to simultaneity.

![The four parts of the series as a row of boxes, with Part I, The problem, highlighted, above a strip of twenty numbered cells with cell 2 highlighted.]({{ '/assets/pic/relativity-post-2-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part I, highlighted, covers articles 1 to 4; this is article 2. The grouping is this series' own._

"The speed of light is 299,792,458 metres per second" sounds like a plain measured fact, like the height of a building. It is less plain than that, and the details decide what the later articles can and cannot claim. A speed needs a distance and a time, and a time between events at two different places needs clocks that agree; the figure itself is today fixed by definition rather than measured; it holds for vacuum, not for glass or air; and "the same for everyone" is a claim about observers that is separate from the claim that it does not depend on the source. This article separates those pieces.

It rests on five texts that were actually read: the 1677 English account of Romer's demonstration, Einstein's 1905 paper (sections 1 and 2 and the introduction), the 17th General Conference on Weights and Measures resolution of 1983, the 9th edition of the SI Brochure (2019), and the 1964 CERN paper by Alvager, Farley, Kjellman and Wallin. The Scope section at the end states what was read from each.

## Light takes time: Romer's moons

In 1677 whether light crosses distance instantly was still an open question. The 1677 English account of Romer's work, a translation of a notice in the *Journal des Scavans* printed in the *Philosophical Transactions*, opens by saying that philosophers had long laboured to decide by experiment "whether the action of Light be conveyed in an instance to distant places, or whether it requireth time". Romer's method used the first satellite of Jupiter, which disappears into Jupiter's shadow and reappears at regular intervals of about 42 and a half hours, as the account puts it. Those reappearances are a clock in the sky.

The reasoning in the account is simple. Suppose light needs time to cross the distance from Jupiter to Earth. While Earth is moving away from Jupiter, each reappearance is seen a little later than the last, because the light has a slightly longer path each time. While Earth is approaching, each is seen a little sooner. One orbit of the moon changes the Earth-Jupiter distance only slightly, so the effect per orbit is small. The account says exactly this: what "was not sensible in two revolutions, became very considerable in many being taken together". The delays add up. The account states that, if light needed a second for each Earth diameter of distance, the delay across the interval it considered would be noticeable between consecutive orbits, and that none was seen; it concludes from this that light "needs not one second of time" for a distance of about 3000 leagues, "very near the bigness of the Diameter of the Earth". That is an upper limit for a terrestrial distance, not a speed.

The cumulative effect is the evidence. The account also reports a prediction that was checked: Romer had predicted in early September that the reappearance observed at Paris on 9 November would come ten minutes later than expected from the August observations, when Earth was much nearer Jupiter, and it did. For the full change across the Earth's orbit, the English text says "in proportion of twenty two for the whole interval of H E, which is the double of the interval that is from hence to the Sun". The unit is missing from the extracted text; the usual reading is minutes, and this article treats it as a reading, not as something the text states.

![Left: a schematic of the Sun, Earth's orbit with Earth drawn at the point nearest Jupiter and at the point farthest from it, and Jupiter off to the right, with arrows for the light from Jupiter's moon reaching each position, marking an extra distance of 2 AU. Right: a bar chart comparing the delay of 22 minutes reported in the 1677 account with the 16.6 minutes computed from 2 AU divided by today's value of c.]({{ '/assets/pic/relativity-post-2-romer.png' | relative_url }})
_Left: why the Earth's orbit diameter appears as an extra light path, not to scale and with Jupiter treated as fixed. Right: the 22 in the 1677 account (unit assumed to be minutes) against 2 AU divided by today's value of c. The bar for today is this article's own calculation._

### Worked check

Take today's values: one astronomical unit is 149,597,870,700 m (exact under [IAU 2012 Resolution B2](https://syrte.obspm.fr/IAU_resolutions/Res_IAU2012_B2.pdf)) and $$c = 299{,}792{,}458$$ m/s. The extra path between the near and far positions of Earth is two astronomical units, so the extra delay is

$$\Delta t = \frac{2\,\mathrm{AU}}{c} = \frac{2.99\times10^{11}\ \mathrm{m}}{2.998\times10^{8}\ \mathrm{m/s}} \approx 998\ \mathrm{s} \approx 16.6\ \text{minutes}.$$

If the 1677 figure is read as 22 minutes, then the same two astronomical units give $$2\,\mathrm{AU}/(22\times60\ \mathrm{s}) = 2.27\times10^{8}$$ m/s, about 0.76 of the modern value. This is arithmetic with today's AU, not Romer's own calculation, and the comparison says only that the first estimate was of the right size. Two things make the inference less direct than it looks: it needs a model of the moon's orbit that does not itself vary, and it needs the Earth-Jupiter geometry. The account notes that Romer considered and rejected other causes of the inequality, such as eccentricity, as the explanation. In the terms of the next section, it is also a one-way signal whose arrival time is read from a pattern, not a time between two clocks.

## What a measurement of speed consists of

A speed is a distance divided by a time. For light, the time is the problem. The light starts at one place and arrives at another, and to say how long it took one needs a start time and an end time from clocks at the two places, which have to agree. Einstein's 1905 paper, *On the Electrodynamics of Moving Bodies*, addresses this directly in section 1. A clock at A gives "A time", a clock at B gives "B time", and, he says, it is not possible without further assumption to compare an event at A with an event at B:

> We have not defined a common "time" for A and B, for the latter cannot be defined at all unless we establish *by definition* that the "time" required by light to travel from A to B equals the "time" it requires to travel from B to A.

His protocol sends a ray from A at A-time $$t_A$$, reflects it at B at B-time $$t_B$$, and records its return to A at A-time $$t'_A$$. By definition the two clocks are synchronous if

$$t_B - t_A = t'_A - t_B.$$

Then, "in agreement with experience", he assumes that the quantity

$$\frac{2\,AB}{t'_A - t_A} = c$$

is a universal constant, "the velocity of light in empty space". Look at what is in that formula. Only the clock at A is used: the light leaves A and returns to A, and the distance is that of a round trip. The speed that is defined this way is a round-trip speed. A one-way speed would need the synchronization convention above, and it cannot be obtained from the round trip alone; that is the subject of article 3.

### Worked example

Put a mirror 1.5 m from a source and detector. A pulse of light goes out and comes back, covering $$2\times1.5 = 3$$ m. At $$c = 299{,}792{,}458$$ m/s the round trip takes 10.007 ns, so the instrument must resolve nanoseconds. The same number read backward gives the measurement: if the detector reports 10.007 ns for the 3 m round trip, the speed is $$3\ \mathrm{m} / 10.007\ \mathrm{ns} = 2.998\times10^{8}$$ m/s. Light covers about 0.2998 m per nanosecond, which is why a time-of-flight measurement over a table-top distance needs electronics, and why Einstein's formula is a statement about a round trip that a single clock can time.

The round trip is also how Michelson and Morley's apparatus in article 1 worked: each arm's light came back to the same place. A null result in a round-trip experiment does not by itself measure a one-way speed.

## The number is now a definition

Since 1983 the value of $$c$$ has not been measured in the sense a height is measured. In that year the 17th General Conference on Weights and Measures decided:

> The metre is the length of the path travelled by light in vacuum during a time interval of 1/299 792 458 of a second.

The reasons it listed are worth reading, because they show a measurement turning into a convention. Measurements of the speed of light had become precise enough that, in the resolution's words, their accuracy was "limited principally by the realization of the present definition of the metre", which at that time was a krypton-86 spectral line. It also notes that the value recommended in 1975, 299 792 458 m/s, would be kept unchanged, and that the possible new definitions all have "the effect of giving the speed of light an exact value". After 1983 the metre follows from the second and $$c$$. The 9th edition of the SI Brochure, in force from 20 May 2019, keeps it: the metre "is defined by taking the fixed numerical value of the speed of light in vacuum c to be 299 792 458 when expressed in the unit m/s, where the second is defined in terms of the caesium frequency".

Two consequences follow, and the second is this article's own reading.

1. The statement "light travels at 299,792,458 m/s in vacuum" no longer reports a measured quantity. It follows from how the metre is defined. What laboratories do now is realize the metre, for instance by measuring the frequency of a laser and computing its wavelength with this value of $$c$$.
2. A fixed number does not make the physical claim empty. What can be tested are statements that do not depend on the unit: that light from different sources, in different directions and at different times gives the same ratio of speeds, and that a unit of length defined this way agrees across laboratories. The 1983 resolution itself says that the change introduces "no appreciable discontinuity into the unit of length", given the relative uncertainty of 4 parts in $$10^{9}$$ of the best realizations of the old definition.

"In vacuum" matters. Light in air, glass or water is a different problem, and the 1964 paper discussed below treats it as a source of error, not as an irrelevance.

## Source or observer: what has to be tested

Article 1 left a fork: if light has speed $$c$$ in the train frame and also in the ground frame, the Galilean addition of speeds fails, and if the speed is $$c$$ only relative to the source, it does not. These are two different statements.

- **Source independence.** The speed of light after emission does not depend on how the emitting body was moving. Einstein's second postulate in 1905 says light is propagated in empty space "with a definite velocity *c* which is independent of the state of motion of the emitting body".
- **Observer independence.** Observers in different inertial frames each find the same speed. This is the stronger and stranger claim, and it is the one that needs the relation between frames to change. It is taken up when the two postulates are put together in article 4.

The experiment in this section addresses the first one only.

### Alvager, Farley, Kjellman and Wallin, 1964

The paper, *Test of the Second Postulate of Special Relativity in the GeV Region*, in *Physics Letters* 12 (1 October 1964), begins: "The second postulate of special relativity states that the velocity of electromagnetic radiation is independent of the motion of the source." To compare experiments, it parametrizes the alternative as

$$c' = c + k v,$$

where $$v$$ is the velocity of the moving source and $$k$$ is a constant to be determined. "Special relativity requires, of course, $$k = 0$$." The case $$k=1$$ is the emission idea: light moves at $$c$$ relative to its source, so a source moving at $$v$$ gives light moving at $$c+v$$ in the laboratory. The authors say the linear form has no justification beyond convenience, so comparing experiments this way is "evidently rather arbitrary". They state that astronomical arguments about close binary stars had given $$k < 10^{-6}$$, but that the empirical evidence from laboratory tests was "either of low accuracy or subject to different theoretical doubts", with the best terrestrial results then giving only $$k < 0.1$$.

Their source was the decay of neutral pions produced when protons at a momentum of 19.2 GeV/c from the CERN Proton Synchrotron struck a beryllium target. A neutral pion decays into gamma rays, which are light. The measurement used gamma rays from pions of energy above 6 GeV, selected with a lead-glass counter, and the paper gives the pion speed as $$\beta = v/c = 0.99975$$ "according to special relativity"; that is, the source speed comes from the kinematics of the theory under test, not from a separate speed measurement. The paper states the Lorentz factor as above 45; with $$\gamma = 45$$ the formula $$\beta=\sqrt{1-1/\gamma^2}$$ gives 0.99975, which this article checked. If $$k$$ were 1, light from such a source would leave at nearly twice $$c$$.

The gamma rays were timed over a known distance. The proton beam is bunched, and the accelerator's radio-frequency signal $$f = 9.5322$$ MHz provides the time reference. Two detector positions A and B were separated by $$S = 31.450$$ m, which was "chosen to be very close to $$c/f$$". The speed is found from

$$c' = \frac{S}{1/f + \Delta}, \qquad \Delta = t_B - t_A,$$

where $$t_A$$ and $$t_B$$ are the recorded times at the two positions.

![Top: a schematic showing a beryllium target emitting pi-zero particles at beta 0.99975, gamma rays travelling along a line past detector positions A and B, which are 31.450 metres apart. Bottom left: a curve of the predicted time shift Delta against k from minus 0.1 to 1.05, reaching minus 52.4 nanoseconds at k equal to 1, with a measured value of 0.005 plus or minus 0.013 nanoseconds. Bottom right: a zoom on k between minus 3 times ten to the minus four and plus 3 times ten to the minus four, where the measured band crosses the prediction near zero.]({{ '/assets/pic/relativity-post-2-alvager.png' | relative_url }})
_The geometry and the prediction of the shift for each value of k, computed from the paper's printed S, f and beta. The measured value is the paper's. The drawing is this series' own._

### Optional algebra: why that distance

Why choose $$S \approx c/f$$? Because then $$S/c \approx 1/f$$, and the shift is nearly zero if $$k=0$$. Solve the formula for $$\Delta$$ with $$c' = c(1 + k\beta)$$:

$$\Delta = \frac{S}{c\,(1 + k\beta)} - \frac{1}{f} \approx \left(\frac{S}{c} - \frac{1}{f}\right) - k\beta\,\frac{S}{c}.$$

The last step uses the first-order expansion of $$1/(1+x)$$ for small $$x$$. The first bracket is about zero by the choice of $$S$$, so $$\Delta \approx -k\beta S/c$$, about $$-105$$ ns for each unit of $$k$$. The paper says this choice makes the measurement "insensitive to errors in the calibration and linearity of the timing electronics", since the result is a tiny difference of two nearly equal times, not an absolute time.

Using the printed values, this article computed $$S/c = 104.906$$ ns and $$1/f = 104.908$$ ns, so even at $$k=0$$ the printed $$S$$ would give $$\Delta = -0.0017$$ ns. For $$k=1$$ the exact formula gives $$\Delta = -52.45$$ ns; the linear form above is only for small $$k$$ and would give about $$-105$$ ns. A check on the timing scale: the paper also shows recordings at two other positions A' and B', 4.5 m from A and B, and says the expected shift of $$\pm15$$ ns "is well verified"; $$4.5\ \mathrm{m}/c = 15.01$$ ns.

### What was measured

The paper reports a mean shift $$\Delta = 0.005 \pm 0.013$$ ns, after choosing the most stable periods and correcting for a linear drift, and a gamma-ray speed of

$$c' = (2.9977 \pm 0.0004)\times10^{10}\ \mathrm{cm/s}.$$

Interpreted with $$c = 2.9979\times10^{10}$$ cm/s, this gives $$k = (-3 \pm 13)\times10^{-5}$$. The two ends of the range of predictions are far apart: the emission hypothesis with $$k=1$$ predicts a shift of $$-52.45$$ ns, about 4000 times the quoted uncertainty away from the measured value. Recomputing $$k$$ from the printed $$S$$, $$f$$ and $$\Delta$$ by root finding gives about $$-6\times10^{-5}$$ with a half-width of about $$12\times10^{-5}$$, which agrees with the printed value within its uncertainty; the difference comes from rounding in the printed numbers and from the uncertainty in $$S$$, which this recomputation did not include.

### The authors' own caveat: the medium

The gamma rays passed through beryllium, a thin mylar window and about 60 m of air before being timed, and the authors say so. Their concern is that, in a refractive medium, "the extinction theorem implies that the original $$\gamma$$ rays from the moving source will be slowly absorbed and replaced by similar radiation re-emitted by the stationary medium", which would invalidate the experiment, since the light being timed would then be light from stationary matter. They estimate that this matters only for distances of order $$(\lambda n A)^{-1}$$, about 5 km of air for 6 GeV gamma rays, and conclude that "reradiation by stationary material is a negligible effect in this experiment." About 60 m is far inside that estimate. This is the same point as the earlier "in vacuum": a medium can replace the light one thought one was timing.

## What the measurements do and do not show

1. **Romer** shows that the delay is finite and of the order of minutes across the Earth's orbit. It does not give a precise value, and it depends on a model of Jupiter's moon.
2. **Einstein's definition** shows that a speed of light is defined through a round trip with a single clock. Using one-way travel between two clocks requires a synchronization rule.
3. **The 1983 and 2019 definitions** show that the numerical value is now a convention that fixes the metre, not a fresh measurement.
4. **Alvager and colleagues** show that for gamma rays from pions moving at 0.99975 of $$c$$, the timed speed agrees with $$c$$ and not with $$c + v$$, to within a few parts in $$10^{4}$$ in the paper's own parametrization. The paper tests a source moving at one speed, one particle type and one apparatus, and does not address observer motion.
5. **None of these** tests whether the speed is the same for observers moving relative to one another. Michelson and Morley's null result bears on that only as far as an ether wind is concerned, and the claim is built from several results later in the series.

## What this does not mean

**It does not mean that every light signal in every setting travels at that speed.** The value 299,792,458 m/s is the speed in vacuum, and the 1964 paper's concern about re-emission shows that matter can change what is being timed. The relativistic claim is about vacuum.

**It does not mean that nothing can be faster than this value.** Whether anything may exceed it is a question for later articles and depends on what "speed" and "frame" mean; nothing in the five sources read here addresses it.

**It does not mean the question is settled by the definition of the metre.** Fixing the number removes a measurement; it does not decide whether light from a moving source, or seen by a moving observer, obeys the same rule.

## What the sources support

This section is this article's own reading, one statement per source.

1. The 1677 account supports a finite light travel time established by accumulated Jupiter-moon timing shifts, with the unit of the 22 not given in the text.
2. Einstein's section 1 supports defining $$c$$ by a round trip and defining synchronism by stipulation.
3. The 1983 resolution and the SI Brochure support the metre being defined from a fixed $$c$$.
4. The 1964 paper supports a small bound on source dependence for one source, with the authors' stated caveat about media.

## Scope

All sources were read on 22 December 2026. For Romer, the whole of the four-page 1677 English account, from the *Philosophical Transactions* OCR text on a transcription site; the OCR was not compared with a scan, and the unit after "twenty two" is not in it. For Einstein, the introduction and section 1 in the English translation on Fourmilab; the formulas appear in the extraction only as image alt-text (LaTeX), and nothing after section 1 was read for this article. For the 1983 resolution, the whole English page on the BIPM site; the official version is the French text, which was not read. For the SI Brochure, the 9th edition PDF's definitions of the metre and the 2019 resolution text, not the full document. For Alvager and colleagues, the whole three-page paper, read from page images of a PDF copy hosted at paulba.no, because the text extraction was garbled, so the numbers were checked by eye against the page images; its reference list was not followed up, so the binary-star bound of $$10^{-6}$$ and the earlier terrestrial tests are reported only as the paper states them. For the astronomical unit, the text of IAU 2012 Resolution B2. The worked numbers, the check of the Alvager shifts and the Romer comparison are this article's own and were run in code, once directly and once with exact rational arithmetic and root finding.

The sources linked above are [the 1677 English account of Romer's demonstration](https://jimclifford.ca/philosophical-transactions-ocr-1665-1869/articles/jstor-101779/), [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), [Resolution 1 of the 17th CGPM (1983)](https://www.bipm.org/en/committees/cg/cgpm/17-1983/resolution-1), [the SI Brochure, 9th edition](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf/2d2b50bf-f2b4-9661-f402-5f9d66e4b507?version=1.9) and [Alvager, Farley, Kjellman and Wallin (1964)](https://paulba.no/paper/Alvager_et_al.pdf); the astronomical unit comes from [IAU 2012 Resolution B2](https://syrte.obspm.fr/IAU_resolutions/Res_IAU2012_B2.pdf).

Article 3 asks the question this one keeps running into: what it means for two events at different places to be simultaneous, and how much of "the same time" is measured and how much is chosen.
