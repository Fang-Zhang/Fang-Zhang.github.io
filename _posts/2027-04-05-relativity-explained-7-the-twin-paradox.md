---
title: "Relativity, Explained (7/20): The Twin Paradox"
date: 2027-04-05 05:55:02 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, twin-paradox, proper-time, time-dilation, hafele-keating, series]
math: true
description: "Why a twin who travels out and returns is younger than the twin who stays, and why the symmetry argument against it fails: a worked example with exact numbers computed three ways, the light signals each twin receives, the jump in the traveller's bookkeeping at the turnaround, a version with no acceleration at all, and what Einstein's 1905 paper and 1918 dialogue, the 1971 Hafele-Keating clocks and a 1977 muon storage ring report. Seventh of 20 articles."
---

**Where this sits:** Part II of IV - Special relativity. This is article 7 of 20 in *Relativity, Explained*. Article 5 showed that a clock moving uniformly ticks more slowly as judged in a frame where it moves, and article 6 showed the matching statement for lengths. Both statements are symmetric: each of two inertial frames says the other's clocks run slow. This article puts two clocks back together, which turns that symmetric statement into a concrete asymmetric one: when one clock goes out and comes back, it has recorded less time than the clock that stayed. The usual objection, that the situation looks symmetric, is the twin paradox, and answering it means being precise about what is being compared. Article 8 derives the Lorentz transformation that this article uses only as a cross-check.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 7 highlighted.]({{ '/assets/pic/relativity-post-7-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 7. The grouping is this series' own._

Two clocks side by side agree. One of them makes a round trip at high speed and the two are again side by side. Special relativity says the travelling clock shows less elapsed time. Applied to two twins, the one who travelled is younger. The objection runs as follows: in the traveller's frame, it is the stay-at-home twin who moves away and returns, so by the same principle the stay-at-home twin should be younger, and two twins cannot each be younger than the other.

The objection is correct that two inertial frames are symmetric. It is wrong that the two twins are in symmetric situations. This article takes the situation apart with one set of numbers, computed in three independent ways, and then asks what the sources say: Einstein's own statements of the clock result in 1905 and 1918, and two experiments, the 1971 flights of caesium clocks and the 1977 muon storage ring at CERN.

The sources actually read are Einstein's 1905 paper (the closing part of section 4), the English translation of his 1918 dialogue on objections to relativity, both Hafele and Keating papers of 1972 in a scanned copy, and the abstract of the 1977 muon paper. The Scope section states what was read from each.

## The setup, with numbers

Everything here is an idealisation, chosen so that each step has an exact answer.

- Twin **A** stays at rest in an inertial frame K, which is Earth's frame with Earth's motion and gravity ignored.
- Twin **B** leaves A at time 0 and travels at $$v = 0.6\,c$$ to a star that is at rest in K at distance $$d = 3$$ light-years. B reverses at once, at the star, and returns at the same speed.
- Both carry identical clocks, and each twin's age is what that twin's own clock records.

At $$v = 0.6\,c$$ the factor from article 5 is $$\gamma = 1/\sqrt{1 - 0.36} = 5/4$$. In K the outward leg takes $$3\text{ ly}/(0.6\,c) = 5$$ years, so the whole trip takes 10 years of K-time, and A's clock reads 10 years at the reunion. This is possible to say without any relativity: A is at rest in an inertial frame and her clock reads K-time.

## The calculation in A's frame

B's clock is moving at a constant speed in K on each leg, and article 5 applies on each leg: a clock moving uniformly ticks slower by $$1/\gamma$$ in the frame where it moves. In K each leg lasts 5 years, so B's clock advances $$5 \times 4/5 = 4$$ years on each leg. B's total is

$$\tau_B = \frac{10\text{ yr}}{\gamma} = 8\text{ yr},$$

so B is 2 years younger than A at the reunion.

The same number comes from a formula that does not mention legs at all. If the worldline of a clock is cut into short pieces on which it moves at speed $$v(t)$$ in K, each piece has elapsed clock time $$\sqrt{1 - v^2/c^2}\,dt$$, and the total is

$$\tau = \int \sqrt{1 - \frac{v(t)^2}{c^2}}\;dt .$$

This is the **proper time** along the path: the time recorded by a clock that follows that path, as article 5 defined it for one place and now generalised to a path. For B's path with $$c = 1$$ and each leg a segment of length $$d$$ over time $$t$$, it is also $$\sqrt{t^2 - d^2}$$ per leg, which gives $$\sqrt{25 - 9} = 4$$ years on each leg, the same 8 years. For A, $$v = 0$$ throughout and the integral is just 10 years.

Einstein's 1905 paper contains this result. In section 4 he works out that a clock moved from A to B with velocity $$v$$ lags behind a clock that stayed at B by $$\tfrac{1}{2}\,t\,v^2/c^2$$ "up to magnitudes of fourth and higher order", with $$t$$ the time taken for the journey, and then writes that "it is at once apparent that this result still holds good if the clock moves from A to B in any polygonal line, and also when the points A and B coincide". He then says that if the result for a polygonal line is also valid for a continuously curved line, "we arrive at this result", which is that a clock moved on a closed curve with constant speed returns lagging by the same amount. The lag $$\tfrac{1}{2}tv^2/c^2$$ is the first term of the exact expression $$t\,(1 - \sqrt{1 - v^2/c^2})$$ for small speeds. For this article's trip the exact lag is 2.000 years against 1.8 years from the approximation, because 0.6 c is not small; for $$v = 0.1\,c$$ the two agree to about 0.25 percent (0.05013 and 0.05 years over ten years). Einstein states the curved-line case as an assumption ("if we assume"), for a clock moved "in a closed curve with constant velocity". The idealised turnaround used here has a sharp corner, so it corresponds to his polygonal-line case.

## Why the symmetry argument fails

In 1918 Einstein wrote a short dialogue, between a critic and a relativist, that states the objection in the form above. The critic says that "according to the principle of relativity" the whole affair should proceed the same way in the frame K' that moves with the travelling clock, where the other clock does the going and returning, and adds that "surely even the most devoted followers of the theory will not assert that in the case of two clocks that have been positioned side by side, each one is running behind the other". The relativist replies that the two frames are not equivalent here. The theory, he says, "asserts only the equivalence of all Galilean (unaccelerated) coordinate systems", and K is such a system "but not the system K', that is accelerated from time to time".

Put in this article's terms, there are two distinct reasons the symmetric argument does not apply.

1. **The principle in article 4 refers to inertial frames.** B is not at rest in any single inertial frame during the trip. Its velocity in K is $$+0.6\,c$$ on the way out and $$-0.6\,c$$ on the way back. There is no one frame in which B stays at rest and A goes away and comes back.
2. **The two worldlines are different shapes between the same two events.** Between departure and reunion, A's worldline is straight in any inertial frame and B's has a corner at the turnaround. Time dilation in article 5 was a statement about a clock moving uniformly, and the proper-time integral above was for any path. Applied to those two paths in the same frame it gives different totals. The symmetry of each frame calls the other's clock slow holds for two clocks that move uniformly past each other and meet once; it is not a statement about two clocks that meet twice.

This answers the objection without any claim that acceleration makes B's clock run slow. The numbers above were obtained with no acceleration term at all: B's clock was treated as ticking at the dilated rate on each leg, and the turnaround was a point.

## What each twin sees

Proper time is an elapsed time on one clock, which differs from what the twins observe. A concrete way to check the numbers without any simultaneity convention is to let each twin send a light pulse every year of her own time and count what the other receives. Arrival of a light pulse at a clock is an event at that clock, so every twin's count is unambiguous.

Take A's pulses first. A sends one at K-times 0, 1, 2, ..., 10. A pulse sent at time $$t_e$$ travels along $$x = t - t_e$$ (with $$c = 1$$, in light-years and years). On the outward leg B is at $$x = 0.6\,t$$, so the pulse meets B at $$t = t_e/(1 - 0.6) = 2.5\,t_e$$, and consecutive pulses reach B 2.5 K-years apart. B's clock runs at $$4/5$$ of K, so those arrivals are 2 years apart in B's time:

$$\frac{1}{1 - \beta}\cdot\frac{1}{\gamma} = \frac{\sqrt{1 - \beta^2}}{1 - \beta} = \sqrt{\frac{1+\beta}{1-\beta}} = 2 \quad\text{for}\quad \beta = 0.6 .$$

On the return leg B runs toward the pulses, and the same calculation gives $$\sqrt{(1-\beta)/(1+\beta)} = 1/2$$: pulses arrive every half year of B's time. The turnaround is at B-time 4, so B receives pulses at B-times 0, 2 and 4 (the pulse sent at K-time 2 reaches the star at K-time 5, the instant B turns), and then at 4.5, 5, 5.5, 6, 6.5, 7, 7.5 and 8. The last one arrives at the reunion. From A's pulse 0 to pulse 10, B receives ten intervals: two on the outward leg and eight on the return. B concludes that A's clock ticked through 10 years, matching A's own count.

Now B's pulses. B sends one at B-times 1, 2, ..., 8, which are K-times 1.25, 2.5, ..., 10. The outward ones travel back to A against the motion of B and reach A at K-times 2, 4, 6 and 8, which is every 2 years. The one sent at the turnaround arrives at K-time $$5 + 3 = 8$$. The pulses sent after it reach A at K-times 8.5, 9, 9.5 and 10. So A receives 8 pulses over a 10-year wait, four in the first 8 years and four in the last 2, and concludes that B's clock ticked through 8 years.

![Two spacetime diagrams in the Earth frame, with position in light-years on the horizontal axis and Earth-frame time in years on the vertical axis. Left: A's world line is vertical, B goes out to 3 light-years and back, and eleven blue light rays leave A at yearly intervals and reach B; the note says B receives a pulse every 2 years of its time on the way out and every 0.5 years on the way back. Right: eight orange light rays from B reach A, at Earth times 2, 4, 6, 8, 8.5, 9, 9.5 and 10.]({{ '/assets/pic/relativity-post-7-signals.png' | relative_url }})
_The two yearly pulse trains. Left: A's pulses reach B at B-times 0, 2, 4 and then every half year until 8. Right: B's pulses reach A at Earth times 2, 4, 6, 8 and then every half year until 10. Idealised instant turnaround, computed with exact fractions; the diagram is this series' own._

Two points stand out. First, the pulse counts are facts about light signals that the two twins must agree on, since each count is a set of events at one clock. They give 10 intervals for A and 8 for B. Second, the symmetry is visible in the way the counts are distributed and also where it breaks. Out and back, each twin sees the other's clock running at a different rate, by the same Doppler factor 2 outward and 1/2 on the return, and the asymmetry is in how long each twin spends in each regime. B sees the slow, redshifted rate for half of its own time and the fast, blueshifted rate for the other half. A sees the slow rate for 8 of her 10 years, because the news that B has turned around takes 3 years to reach her. The turnaround is the one event that both have to agree on, and the delay in A's knowing about it is what makes the counts come out unequal.

These counts are what each twin observes. They agree with the proper-time totals, 10 years for A and 8 for B, but they are not the same thing as the frame-assigned times of article 3, which the next section turns to.

## B's own bookkeeping

A careful traveller can also account for A's age using her own rest frame, as in article 5, where each frame calls the other's clock slow. Here is how that goes, with an important change in the middle.

On the outward leg B is at rest in a frame K1. Using K1's simultaneity, B calls A's clock slow: in the 4 years of B-time, A's clock advances 3.2 years. This matches article 6's contraction statement: in K1 the star is $$3 \times 4/5 = 2.4$$ light-years away and the trip takes $$2.4/0.6 = 4$$ years. On the return leg B is at rest in a different frame K2, and again B calls A's clock slow, 3.2 years in 4. Adding, $$3.2 + 3.2 = 6.4$$ years, which is not 10. The missing 3.6 years is exactly where B changes from K1 to K2. At the turnaround B's "now" switches from K1's simultaneity to K2's, and the reading of A's clock that is simultaneous with B's now jumps.

The jump is a relativity-of-simultaneity effect of the kind in article 3. This is optional algebra and uses the Lorentz transformation of article 8. In a frame moving at velocity $$v$$ along $$x$$, with $$c = 1$$, an event at $$(t, x)$$ has time $$t' = \gamma\,(t - v x)$$, and an event on A's worldline at $$x = 0$$ and K-time $$t_A$$ has $$t' = \gamma\,t_A$$. The two events are simultaneous in that frame when

$$t_A = t - v\,x .$$

At the turnaround $$(t, x) = (5, 3)$$, so in K1 ($$v = +0.6$$) the simultaneous reading of A's clock is $$5 - 0.6 \times 3 = 3.2$$ years. In K2 the velocity is $$-0.6$$, and the reading is $$5 + 0.6 \times 3 = 6.8$$ years. The jump is $$2\,v\,d/c^2 = 3.6$$ years, and the ledger is

$$\underbrace{3.2}_{\text{out}} + \underbrace{3.6}_{\text{jump}} + \underbrace{3.2}_{\text{back}} = 10 \text{ years}.$$

![Left: three journeys with the same departure and return events and a turnaround at 1.5, 3 and 4.5 light-years, at 0.3 c, 0.6 c and 0.9 c, with elapsed times 9.54, 8.00 and 4.36 years, against 10.00 years for staying at rest. Right: a plot of A's clock reading, as judged simultaneous with B's present by B's current rest frame, against B's own elapsed time, rising with slope 0.8 from 0 to 3.2 years, jumping by 3.6 years at B's 4 years to 6.8, and rising with slope 0.8 to 10 years at B's 8 years.]({{ '/assets/pic/relativity-post-7-paths.png' | relative_url }})
_Left: the same two events joined by paths with different turnaround points; the straight path (staying at rest) has the largest elapsed time. Right: B's bookkeeping of A's age, in which the reading jumps by 3.6 years at the turnaround. Both panels are this series' own computation._

The jump is not a physical event at A's location. A's clock does not skip. It is the change in which of A's clock readings B's rest frame calls "now". B, using a single frame all the way through, would find no jump and no contradiction; the jump appears only because B's rest frame changes, which is why her bookkeeping and A's are not interchangeable.

## A version with no acceleration

It is tempting to read the dialogue above as saying that acceleration is the cause, because acceleration is what marks B's frame as non-inertial. The difference in ages comes from the path, and a version with no accelerating person shows it.

Three people travel in K, and all three are inertial throughout. A stays at x = 0. C passes A at K-time 0 moving at $$+0.6\,c$$, setting her clock to zero as she passes. D moves at $$-0.6\,c$$ and is timed to pass the star at the same moment C does, at K-time 5. As C and D pass at the star, D sets her clock to C's reading, which is 4 years. D then passes A at K-time 10, and her clock reads $$4 + 4 = 8$$ years. A reads 10.

Nobody changed velocity and nobody was accelerated, yet the elapsed time along the route A-to-star-to-A, carried by two people, is 2 years less than along the stay-at-home route. What differs is the chain of events: the total is the sum of two clocks' readings, one handed over where the paths cross, and no single inertial clock follows that route. The route through the star has less elapsed time than the straight route, and that is a fact about worldlines: the quantity compared is the sum of two proper times along a bent path, not the age of anyone who felt a force.

That also settles which statements about acceleration are safe. B's acceleration at the turnaround is what makes B's own description change frame, and it is why B cannot claim the symmetric argument. It is not an input to the age difference. The age difference is the integral of $$\sqrt{1 - v^2/c^2}$$ along the path, and acceleration enters only through the path it produces. Three checks show this in numbers:

- **A smooth turnaround.** Replace the instant reversal by one in which the velocity changes linearly from $$+0.6\,c$$ to $$-0.6\,c$$ over $$w$$ years of K-time centred on K-time 5, so that B still returns to $$x = 0$$ at 10 years. Numerical integration of the proper-time formula (200,000 steps) gives B ages of 8.00002 years for $$w = 0.0001$$, 8.136 for $$w = 1$$ and 8.545 for $$w = 4$$. The age depends on the whole shape of the path. It is larger when B spends part of the time moving slowly, and the sharp corner is the extreme case in this family.
- **Different cruising speeds.** With the same departure and reunion events and turnarounds at 1.5, 3 and 4.5 light-years (0.3 c, 0.6 c, 0.9 c), B's elapsed times are 9.539, 8.000 and 4.359 years. No acceleration figure appears; the speed on the legs sets the result.
- **The straight path is the longest.** Among 20,000 random draws of piecewise-inertial paths with the same endpoints, 2,782 were valid timelike paths, and none exceeded 10 years (the maximum was 9.99999997). This is a check of a property that follows from the formula, that among all timelike paths between two events the straight one has the most elapsed time. It is why the stay-at-home twin is the older one here, and not because staying home is special.

So there is no universal formula that gives the age difference from the acceleration alone. Paths that differ in cruising speed or duration give different ages, and since the proper-time integral can be evaluated for any two paths, a comparison between two accelerated paths can come out either way. The statement that the traveller is younger is guaranteed only against a clock that follows the straight inertial path between the same two events.

## The same trip, three ways

The example numbers were checked three ways:

1. **Closed form and segments.** $$T/\gamma = 8$$ with exact fractions ($$\gamma = 5/4$$), and the sum of two segment intervals $$\sqrt{5^2 - 3^2} = 4$$ gives 8.
2. **Light-signal simulation.** Each pulse's arrival was solved as the intersection of its line with the other twin's worldline in exact fractions, reproducing the counts above (A's pulses reach B at B-times 0, 2, 4, 4.5, 5, ..., 8; B's reach A at K-times 2, 4, 6, 8, 8.5, 9, 9.5, 10).
3. **Rapidity and boosts.** A separate script computed the Doppler factor from the rapidity, $$e^{\phi} = 2$$ with $$\tanh\phi = 0.6$$, boosted the event coordinates into K1 and K2 with the Lorentz transformation, and checked that B's proper time is 8 in K and in both boosted frames. In K1 the turnaround event has time coordinate 4, matching B's clock, and the simultaneous readings of A's clock are 3.2 and 6.8.

The 20,000-path check and the smooth-turnaround integral were run in code as the post's own calculations.

## What experiments report

**Einstein's own use of the clock result.** The 1905 paper draws a consequence for clocks on Earth: a clock at the equator should go more slowly than a similar clock at a pole "by a very small amount", a statement the paper derives from the closed-curve assumption above. The 1918 dialogue goes further and treats the traveller's frame K' with the general theory. There, in his account, gravitational fields appear while the clock is accelerated, and a gravitational speeding-up during the turnaround phase "constitutes exactly twice as much as the lagging behind during the partial processes 2 and 4". He presents this as a second way to see why the clock U2 is "running a certain amount behind" at the end; the special-theory argument from the inertial frame K already gives the result. This article uses only the inertial-frame argument; the accelerated-frame account belongs to Part III.

**Hafele and Keating, October 1971.** Two papers in *Science* in 1972 report an experiment in which four caesium-beam atomic clocks were flown around the world twice, once eastward and once westward, on regularly scheduled commercial jet flights and compared with reference clocks at the US Naval Observatory. The first paper gives the prediction from the flight paths: the flying clocks should lose 40 +/- 23 nanoseconds on the eastward trip and gain 275 +/- 21 nanoseconds on the westward trip, relative to the Naval Observatory clocks. It splits the prediction into a gravitational term and a kinematic term, 144 and -184 ns eastward and 179 and 96 ns westward, so the effect is not purely the one in this article: the aircraft are higher than the reference clocks, and the Earth rotates, so a clock on the ground is itself moving in the inertial frame the paper uses as reference. The second paper reports, from the four clocks, a mean of $$-59 \pm 10$$ ns eastward and $$273 \pm 7$$ ns westward, which it describes as "in good agreement with predictions of conventional relativity theory". The four clocks' individual values are -57, -74, -55 and -51 ns eastward and 277, 284, 266 and 266 ns westward. The paper says that the number of measured values is too small for a good statistical analysis, and estimates a possible final error of less than 30 ns from the rate corrections, which it says probably overestimates the error. The observed values come from a correlated rate-change analysis of the clock comparison data, so they are not raw readings. This experiment is a close cousin of the twin comparison, since clocks leave a reference, travel and are brought back to it, but it is not the idealised inertial trip above: gravity and rotation enter, and the paths are not straight legs.

**The muon storage ring, 1977.** The abstract of the *Nature* paper from the CERN Muon Storage Ring reports that muons with $$\gamma = 29.33$$ circulating in the ring had lifetimes of $$\tau^+ = 64.419\,(58)$$ microseconds and $$\tau^- = 64.368\,(29)$$ microseconds, that the positive-muon value "is in accordance with special relativity and the measured lifetime at rest", and that the time-dilation factor agrees with experiment with a fractional error of $$2 \times 10^{-3}$$ at 95 percent confidence. The mean proper lifetime found for the negative muon, assuming special relativity, is 2.1948 (10) microseconds. As a check on the abstract's own numbers, $$29.33 \times 2.1948 = 64.37$$ microseconds, which agrees with the quoted 64.368. Each muon is in circular motion, so it is continuously accelerated toward the centre of the ring, yet the reported agreement is with the same factor $$\gamma$$ that was derived for uniform motion. This is evidence of the same kind as the proper-time integral, not a twin experiment: the muons do not come back to a twin that stayed. Only the abstract was read, so the experiment's method, systematic checks and acceleration values are not described here.

## What this does not mean

**It does not mean acceleration ages or de-ages anyone.** The calculation above assumes, as ordinary special relativity does, that a clock's rate depends on its speed in the frame and not on its acceleration. The acceleration matters because it changes the path.

**It does not mean B's frame is wrong or the situation is secretly absolute.** Both twins can use any inertial frame. A uses K, B uses K1 and then K2, and all three agree on the reunion events and on the readings 10 and 8. What no frame can do is make B's path straight. B can detect locally that her path is bent, with an accelerometer, but that is a difference between two worldlines and does not single out a preferred frame of space.

**It does not mean what the twins see tracks their ages.** The Doppler counts above give each twin a very different picture during the journey. Only the totals are fixed by proper time.

**It does not mean the example describes a real trip.** An instant reversal and a perfectly uniform speed are idealisations. Real travel includes acceleration phases, gravity, and a reference frame that is itself rotating or orbiting.

**It does not mean the traveller must be the younger of two arbitrary twins.** The comparison is with a clock that moves inertially between the same events. If both twins make bent trips, their ages depend on the two paths.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 paper supports the first-order lag $$\tfrac{1}{2}tv^2/c^2$$ for a clock moved from A to B, the statement that it holds for a polygonal path and when A and B coincide, and the extension to a closed curve under an explicit assumption.
2. Einstein's 1918 dialogue supports the statement of the symmetry objection, the reply that K is a Galilean system and K' is accelerated from time to time, and the general-relativity description in which a gravitational field appears in K'. The translation was read; the German original was not.
3. The two Hafele and Keating papers support the predicted and observed time differences, the split into gravitational and kinematic terms, and the authors' error discussion, as quoted above. A statement about agreement is theirs.
4. The 1977 muon abstract supports the stated lifetimes, $$\gamma$$ and the stated agreement with the time-dilation factor. Nothing beyond the abstract is claimed.
5. The worked example, the signal counts, the ledger, the relay version, the smooth-turnaround and random-path checks are this series' own, from the stated formulas.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, the English translation on Fourmilab, the closing part of section 4 with the passages on a clock moved from A to B and on the closed curve; the transformation equations of section 3 were not rederived here. For Einstein's 1918 dialogue, the English translation on Wikisource (original: *Die Naturwissenschaften*, 29 November 1918, as the page states), read in full from the page's wikitext (the rendered extract was cut off, so the remainder was fetched separately), with the German original not read. For Hafele and Keating, the whole of both 1972 papers in a scanned copy (*Science* 177, pp. 166 to 170) as extracted by text recognition, with some figures, characters and tables read from garbled text; the published pages were not examined and the figures were not examined. For the muon experiment, only the abstract and bibliographic details on the *Nature* page, since the full text requires a subscription. Langevin's 1911 account, which popularised the twin story, was not read for this article and is not described; neither are later experiments with clocks on aircraft, satellites or in storage rings other than the one above, nor the accelerated-frame calculation of the traveller's clock rate. The worked numbers were run in code three ways where applicable: closed form with exact fractions, a light-signal simulation, and boosts by rapidity.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), [Einstein's 1918 dialogue on objections against the theory of relativity](https://en.wikisource.org/wiki/Translation:Dialog_about_Objections_against_the_Theory_of_Relativity), [Hafele and Keating's predicted time gains](https://doi.org/10.1126/science.177.4044.166), [their observed time gains](https://doi.org/10.1126/science.177.4044.168) and [the 1977 muon storage ring paper](https://www.nature.com/articles/268301a0).

Two clocks that separate and meet again need not agree, because elapsed time is a property of the path between two events, and in flat spacetime the straight path has the most of it. The turnaround does not add or subtract time; it bends the path and changes which frame the traveller calls her own. The calculations above used the transformation between frames only as a cross-check, and the simultaneity jump was stated rather than derived. Article 8 supplies the derivation: it derives the Lorentz transformation from the two principles and uses it to compute where and when events happen in each frame.
