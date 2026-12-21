---
title: "Relativity, Explained (5/20): Why Moving Clocks Run Slow"
date: 2027-05-26 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, time-dilation, proper-time, light-clock, muon, atomic-clocks, series]
math: true
description: "How the two principles force a moving clock to tick slower: a light clock worked through in two frames, what proper time and the factor gamma mean, why each frame says the other's clock is slow without contradiction, the algebra in Einstein's 1905 form, and what a 1977 muon experiment and a 2010 optical-clock experiment report. Fifth of 20 articles."
---

**Where this sits:** Part II of IV - Special relativity. This is article 5 of 20 in *Relativity, Explained*. Part I ended with two principles, the same laws in every inertial frame and one speed of light in vacuum, and with the finding that the classical rule for adding velocities cannot survive both. Article 3 showed that dating distant events needs a synchronization rule, and article 4 identified the classical assumption of a frame-independent time interval as the one to drop. This article is the first to use the principles: it builds the simplest clock the principles allow, follows it through two frames, and derives how much the time between its ticks differs. Article 6 turns to lengths.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 5 highlighted.]({{ '/assets/pic/relativity-post-5-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 5. The grouping is this series' own._

A moving clock ticks more slowly than an identical clock at rest, as judged from the frame in which the first one moves. The statement is short and it is easy to misread, so most of this article is about its conditions: which clock, which frame, and which measurements are being compared. The derivation uses nothing beyond the two principles, the synchronization rule of article 3 and Pythagoras' theorem. The result is then compared with what two experiments report.

The sources actually read are the 1905 paper "On the Electrodynamics of Moving Bodies" (section 4), Einstein's 1916 book chapter XII, the full text of a 2010 optical-clock paper in *Science*, and the abstract of a 1977 muon experiment in *Nature*. The Scope section states what was read from each.

## What is being compared

Everything below depends on one definition, so it comes first. A clock that sits at one place in a frame, call it the clock's own frame, marks the time between two of its ticks. That time is the clock's **proper time** between those two events, written $$\Delta\tau$$. The two events happen at the same place in the clock's own frame, and one clock is enough to time them.

Now look at the same two events from another inertial frame $$K$$, in which the clock moves at speed $$v$$. The clock is at one place at the first tick and at another place at the second, so a single clock of $$K$$ cannot time both. The time $$\Delta t$$ between them in $$K$$ is the difference between the readings of two clocks of $$K$$, one at each location, set by the synchronization rule of article 3. So every comparison in this article has the same shape: **one moving clock against two stationary clocks**. That asymmetry in the procedure is what keeps the result from being contradictory, as the reciprocity section shows.

## A clock built from light

A light clock has two parallel mirrors a distance $$L$$ apart, facing each other, and a pulse of light bouncing between them. One tick is one round trip. The device is a thought experiment chosen because the principles say exactly how light behaves. It is not a claim that real clocks are built this way.

**In the clock's own frame.** The mirrors are at rest, the pulse travels $$L$$ up and $$L$$ down at speed $$c$$ (principle 2), and one tick takes

$$\Delta\tau = \frac{2L}{c}.$$

**In a frame where the clock moves.** Orient the clock so that its axis is perpendicular to its velocity, and let it move at speed $$v$$ along $$x$$. During one tick the mirrors slide sideways. The pulse leaves the bottom mirror, reaches the top mirror at a point further along, and returns to the bottom mirror further along again, so its path is two slanted segments instead of one vertical round trip. The assumptions that enter here are listed because each one carries weight.

1. **Light moves at $$c$$ in this frame too.** This is principle 2, with principle 1 carrying it from the clock's frame to this one. The path is longer and the speed is the same, so the tick takes longer.
2. **The mirror separation is still $$L$$ in this frame.** The separation is perpendicular to the motion. Einstein's section 4 states, for his rigid sphere, that the dimensions perpendicular to the motion "do not appear modified by the motion". Here this is an input taken from his result for the Lorentz transformation, which article 8 derives. It is not proved in this article.
3. **The same device in both frames.** Principle 1 says a clock built to the same specification, with the same $$L$$, behaves the same way in its own frame, whichever frame that is.
4. **$$\Delta t$$ is read off two synchronized clocks of $$K$$**, one where the pulse leaves the bottom mirror and one where it returns.

Let $$\Delta t$$ be the tick time in $$K$$. The pulse travels at $$c$$ for $$\Delta t$$, so each half of its path has length $$c\,\Delta t/2$$. In that time the mirrors move $$v\,\Delta t/2$$ along $$x$$ between emission and the top mirror. The half-path is the hypotenuse of a right triangle with sides $$L$$ and $$v\,\Delta t/2$$:

$$\left(\frac{c\,\Delta t}{2}\right)^2 = L^2 + \left(\frac{v\,\Delta t}{2}\right)^2.$$

Collect the $$\Delta t$$ terms: $$\frac{\Delta t^2}{4}\,(c^2 - v^2) = L^2$$, so

$$\Delta t = \frac{2L/c}{\sqrt{1 - v^2/c^2}} = \gamma\,\Delta\tau, \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}.$$

Since $$\gamma \ge 1$$, the moving clock's tick takes longer as judged from $$K$$: it runs slow by the factor $$\gamma$$. For $$v \ll c$$, $$\gamma \approx 1 + \tfrac{1}{2}v^2/c^2$$, so the effect is of second order in $$v/c$$.

![Left: a light clock at rest, a pulse going up and back between two mirrors a distance L apart, with tick time 2L over c. Right: the same clock moving to the right at 0.8 c, drawn at emission, reflection and return, with the light path as two slanted segments forming a 3-4-5 right triangle with the mirror separation and the sideways travel.]({{ '/assets/pic/relativity-post-5-lightclock.png' | relative_url }})
_The light clock in its own frame (left) and in a frame where it moves at 0.8 c (right). The right panel uses the example numbers below; the picture is this series' own and is not to scale in time._

### Worked example

Take $$L = 3.000$$ m and $$v = 0.8\,c$$. In its own frame the clock ticks every $$2L/c = 20.014$$ ns. In frame $$K$$ the half-path is the hypotenuse of a triangle with sides $$L = 3$$ m and $$v\,\Delta t/2$$. Here $$\gamma = 5/3$$, so $$\Delta t = 33.356$$ ns, the clock advances $$v\,\Delta t = 8.000$$ m during the tick, each half-path is 5.000 m, and the pulse covers 10.000 m instead of 6 m. The triangle is the 3-4-5 triangle, which is why $$0.8\,c$$ is a convenient example. These numbers were computed in three ways: from the formula, by solving $$c\,\Delta t = 2\sqrt{L^2 + (v\,\Delta t/2)^2}$$ numerically, and with exact fractions in units where $$c = 1$$. All three agree.

Some values of $$\gamma$$ show where the effect begins to matter. Each row is the time $$K$$ assigns to a proper time of 1 microsecond.

| speed | $$\gamma$$ | 1 microsecond of proper time is, in $$K$$ |
|---|---|---|
| $$0.1\,c$$ | 1.00504 | 1.00504 microseconds |
| $$0.5\,c$$ | 1.15470 | 1.15470 microseconds |
| $$0.6\,c$$ | 1.25000 | 1.25000 microseconds |
| $$0.8\,c$$ | 1.66667 | 1.66667 microseconds |
| $$0.9\,c$$ | 2.29416 | 2.29416 microseconds |
| $$0.99\,c$$ | 7.08881 | 7.08881 microseconds |

## Why this is about all clocks, not only light clocks

The light clock is one device. The step from "this clock" to "every clock" is an argument, and it is the series' own, not a quotation. Put a light clock and a second kind of clock, any other physical process that repeats, side by side in the same moving frame, and suppose that the second clock did not slow by the same factor. Then the ratio of their rates would depend on the frame's speed relative to $$K$$, and anyone inside could measure that ratio without looking outside to find their velocity. That would single out a frame, which principle 1 denies. So, given the principles, the slowing applies to every clock and every process in the moving frame, and what changes is the rate of time itself as assigned by $$K$$, not a defect of light clocks.

The same argument shows what is claimed and what is not. It does not say that any particular real clock is exact. It says that, whatever the clock's construction, ideal clocks at rest in a frame keep the same time as one another there, so they define that frame's proper time. Experiments check the conclusion with real systems, below.

## The same result in Einstein's form

Einstein derives the effect in section 4 of the 1905 paper from the Lorentz transformation, which article 8 obtains. He places a clock at the origin of the moving system, so that $$x = vt$$ for the clock in the stationary system, and uses

$$\tau = \frac{1}{\sqrt{1 - v^2/c^2}}\,(t - vx/c^2).$$

Substituting $$x = vt$$ gives $$\tau = \gamma\,t\,(1 - v^2/c^2) = t/\gamma$$, which is $$t\sqrt{1 - v^2/c^2}$$, his result. In his words, the time marked by the clock, viewed in the stationary system, "is slow by" $$1 - \sqrt{1 - v^2/c^2}$$ seconds per second, or, neglecting "magnitudes of fourth and higher order", by $$\tfrac{1}{2}v^2/c^2$$. The light-clock result, $$\Delta t = \gamma\,\Delta\tau$$, is the same statement with $$t$$ the time in $$K$$ and $$\tau$$ the proper time. The 1916 book puts it for a seconds-clock at the origin of the moving system: "As judged from K, the clock is moving with the velocity v; as judged from this reference-body, the time which elapses between two strokes of the clock is not one second", but a somewhat larger time. The identity $$\tau = t/\gamma$$ was checked here with exact fractions for $$v/c = 3/5$$ and $$4/5$$.

Another check uses the invariant combination that article 9 develops: for the two ticks, $$(c\,\Delta t)^2 - (v\,\Delta t)^2 = (c\,\Delta\tau)^2$$. This is exactly the light-clock relation above rearranged, and it held in exact fractions for the speeds $$3c/5$$, $$4c/5$$ and $$5c/13$$.

### Optional: low-speed form and a size check

For slow speeds the fractional slowing is $$1 - 1/\gamma \approx \tfrac{1}{2}v^2/c^2$$. Take the equatorial speed of the Earth's rotation, about 465 m/s. Then $$\tfrac{1}{2}v^2/c^2 = 1.20\times10^{-12}$$, which is 104 nanoseconds over 86,400 seconds, computed here. Einstein draws this kind of conclusion in his own paper: "a balance-clock at the equator must go more slowly, by a very small amount, than a precisely similar clock situated at one of the poles under otherwise identical conditions". The figure above counts only the velocity effect in a non-rotating frame, and Einstein's sentence predates the general theory. Gravity also changes clock rates, and article 13 treats it, so the 104 nanoseconds is not a prediction of what clocks on the ground show.

## Each frame says the other's clock is slow

Principle 1 gives a symmetry. If a clock at rest in $$K'$$ is slow as judged from $$K$$, then a clock at rest in $$K$$ is slow as judged from $$K'$$, by the same factor. The book makes this point for lengths in chapter XII, saying that the result for a rod at rest in $$K$$ judged from $$K'$$ is in accordance with the principle of relativity. For clocks the same reasoning applies.

Does that contradict itself? A concrete case, with $$v = 0.6\,c$$ and $$\gamma = 1.25$$:

- A clock at rest in $$K'$$ ticks at proper-time intervals of 1.000 microsecond. In $$K$$ the two events are 1.250 microseconds apart and 224.84 m apart (the clock moved). $$K$$ assigns the 1.250 microseconds from two of its synchronized clocks.
- A clock at rest in $$K$$ ticks at proper-time intervals of 1.000 microsecond. In $$K'$$ the two events are 1.250 microseconds apart and 224.84 m apart in the other direction. $$K'$$ assigns the 1.250 microseconds from two of its own synchronized clocks.

Both statements hold at once because each compares one clock with two clocks of the other frame, and the two sets of clocks do not agree on which events are simultaneous (article 3). A contradiction would need a single, frame-independent answer to "which clock has ticked more", and there is none for clocks that are only passing each other. Where such a single answer exists, the two clocks must meet again, which needs acceleration and a closed path. That is the twin paradox, and it is the subject of article 7. The present result does not say what happens on a round trip.

## What experiments report

This section describes what two papers report, not a general proof.

**Muons in a ring, 1977.** The abstract of Bailey and colleagues, from the CERN Muon Storage Ring, reports lifetimes for relativistic muons with $$\gamma = 29.33$$: $$\tau^+ = 64.419\ (58)$$ microseconds and $$\tau^- = 64.368\ (29)$$ microseconds. It states that the value for positive muons "is in accordance with special relativity and the measured lifetime at rest", and that "the Einstein time dilation factor agrees with experiment with a fractional error of" $$2\times10^{-3}$$ at 95% confidence. The muon's decay is the clock, and the lab frame is the frame $$K$$. The abstract's proper lifetime for negative muons, below, is about 2.19 microseconds, so a lab-frame lifetime of about 64 microseconds is a ratio near 29, which is the quoted $$\gamma$$. A caution on the numbers: that proper lifetime, $$\tau_0^- = 2.1948(10)$$ microseconds, is stated "assuming special relativity", so dividing $$\tau^-$$ by $$\gamma$$ (which gives 2.1946, computed here) recovers it by construction and is not an independent test. The independent comparison in the abstract is the positive-muon lifetime against its separately measured rest value, which the abstract does not give. The muons move in a circular orbit, so their own frame is not inertial; the abstract reports agreement with the $$\gamma$$ factor at the stated precision, and this article does not claim more than that.

**Two optical clocks, 2010.** Chou and colleagues compared two atomic clocks, each based on a single trapped aluminium ion, connected by a 75-metre optical fibre. They write that they "observed time dilation from relative speeds of less than 10 meters per second". To get a moving clock they applied a small static electric field that shifts the ion away from the centre of the trap's confining field, where it then undergoes harmonic motion; in the paper's words, "the moving Al+ ion is the traveling twin, and its harmonic motion amounts to many round trips". Their equation 1 gives the fractional frequency shift, and for $$v \ll c$$ it reduces to $$\mathrm{d}f/f_0 \approx -\langle v^2\rangle/2c^2$$, the same $$\tfrac{1}{2}v^2/c^2$$ as above. Their Figure 2 plots the measured shift against the ion's rms speed with the theoretical curve, and the text says the results "confirm the prediction of Eq. 1". The formula gives $$-5.6\times10^{-16}$$ at an rms speed of 10 m/s, computed here, which is the size of effect the clocks had to resolve; the paper quotes reported systematic frequency uncertainties of $$8.6\times10^{-18}$$ and $$2.3\times10^{-17}$$ for the two clocks. At that rate a clock moving at 10 m/s falls one nanosecond behind in about 21 days, computed here. The paper separately reports a gravitational shift for a 33 cm change in height; that belongs to article 13 and is not used here.

![Left: the factor gamma against speed in units of c, on a logarithmic vertical axis, with dots at 0.6 c, 0.8 c and the muon ring. Right: the fractional slowing, one minus one over gamma, against speed in metres per second on logarithmic axes, with dots for a 10 m/s ion, the 465 m/s equatorial rotation speed and the muon ring.]({{ '/assets/pic/relativity-post-5-scale.png' | relative_url }})
_Left: how $$\gamma$$ grows with speed. Right: the same effect as a fractional slowing across twelve orders of magnitude in speed. The curves come from the formula; the dots are values computed here at speeds named in the sources, not measured offsets. The figure is this series' own._

Together these two reports span an unusual range, from a speed of order $$10^{-8}\,c$$ to $$0.9994\,c$$, with different kinds of clock. They are reports of what two experiments measured under their stated conditions. They are not all the evidence, and this article does not rank them or draw conclusions beyond the stated agreement. How relativity has been tested more broadly is the subject of article 18.

## What this does not mean

**It does not mean the moving clock is damaged or that time "slows down" in an absolute sense.** The statement is about a comparison between a clock and the readings of two clocks of another frame, with a stated synchronization rule. Nothing happens to the clock itself, and a person carrying it notices nothing unusual in its ticking, by principle 1.

**It does not mean that we see the clock tick slow.** What an observer sees also depends on light-travel delay and the Doppler effect, which change the apparent rate as the clock approaches or recedes. The time dilation factor is what remains after delay is accounted for with the two-clock procedure. Chou and colleagues' equation 1 has the Doppler term $$(1 - v_\parallel/c)$$ in it, and they handle it by averaging probe beams in opposite directions, so that the dilation is isolated.

**It does not mean the effect is symmetric in every setting.** The reciprocity above holds for inertial frames and the one-against-two comparison. Once the clocks are brought back together, the answer is frame-independent and the path matters (article 7).

**It does not mean $$\gamma$$ is observed only near $$c$$.** The factor is always there; it is just small at everyday speeds, as the figure shows. A ratio of $$10^{-16}$$ is within reach of modern optical clocks, as reported above, and not in a wristwatch.

**It does not make the light clock a model of real clocks.** The device is chosen because the two principles tell us what it does. Real clocks are checked against the result experimentally, and the argument that all clocks must agree rests on principle 1, not on how they are built.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 section 4 supports the statement $$\tau = t\sqrt{1 - v^2/c^2}$$ for a clock at rest in the moving system and the statement of the low-speed form $$\tfrac{1}{2}v^2/c^2$$. The 1916 chapter XII supports the same result for a seconds-clock and the statement that the speed $$c$$ plays the part of an unattainable limiting velocity.
2. The 1977 abstract supports the reported lifetimes, the $$\gamma$$ value, the stated agreement with the time dilation factor and the stated fractional error; the proper lifetime of negative muons is derived assuming the theory.
3. The 2010 paper supports the experimental configuration, the formula it uses, the statement that the measured shifts confirm it, and the 75 m and under 10 m/s figures. Its quoted uncertainties are the paper's own.
4. The light-clock derivation, the reciprocity example and every number labeled "computed here" are this series' own, from the stated formulas.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, the English translation on Fourmilab, section 4 (the moving-sphere and moving-clock passages through the equator remark), with some of the formulas appearing as LaTeX alt-text in the extracted text; the German original was not read. For the 1916 book, chapter XII in the Project Gutenberg text of Lawson's authorised translation; its displayed formulas are images that were not read, so the factor in the book is taken from the text around them and the formulas from the paper. For Chou and colleagues, the full text of the paper from the copy hosted by NIST, and not the supplementary material. For Bailey and colleagues, only the abstract and the publication details on the *Nature* page, since the full text is behind a subscription; the muon storage ring's design, the detectors and the analysis were not read, and no statement here depends on them. Rossi and Hall's 1941 cosmic-ray muon measurement, the Hafele-Keating flights and the Ives-Stilwell experiment were not read for this article and are not described. The worked numbers were run in code three ways: directly, by numerical solution of the light-path equation, and with exact fractions.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), [Einstein's *Relativity: The Special and General Theory*](https://www.gutenberg.org/cache/epub/30155/pg30155-images.html), [Bailey and colleagues' 1977 muon paper](https://doi.org/10.1038/268301a0) and [Chou and colleagues' 2010 optical-clock paper](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=905055), whose [PubMed record](https://pubmed.ncbi.nlm.nih.gov/20929843/) carries the abstract.

A moving clock ticks slow because light must cover a longer path in the frame where the clock moves while still moving at the same speed, and a time interval is therefore not the same in every frame. The same two principles have a matching consequence for rods. Article 6 asks what it means to measure the length of a moving object, and finds that the answer again depends on which events are called simultaneous.
