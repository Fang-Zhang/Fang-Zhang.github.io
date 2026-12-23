---
title: "Relativity, Explained (6/20): Why Moving Objects Are Shorter"
date: 2027-04-05 05:55:01 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, length-contraction, simultaneity, proper-length, michelson-morley, series]
math: true
description: "What it means to measure the length of a moving rod, why the two principles make that length shorter along the motion and unchanged across it, a worked example in both frames showing that each side's rod measurement uses marks that the other side calls non-simultaneous, the algebra in Einstein's 1905 form, and what the 1887 Michelson-Morley paper, FitzGerald's 1889 letter and a 1959 paper on photographing the contraction report. Sixth of 20 articles."
---

**Where this sits:** Part II of IV - Special relativity. This is article 6 of 20 in *Relativity, Explained*. Article 5 used the two principles to show that the time between two ticks of one clock is longer in a frame where the clock moves, by the factor $$\gamma$$. This article asks the matching question for space: what is the length of an object that is moving past you, and how does it compare with the length it has at rest? The answer is built from the same pieces, a light pulse and the synchronization rule of article 3. Article 7 returns to clocks and asks what happens when two of them are brought together again.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 6 highlighted.]({{ '/assets/pic/relativity-post-6-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 6. The grouping is this series' own._

A rod moving along its own length is shorter, as measured in the frame where it moves, than the same rod at rest. As with time dilation, the statement is easy to misread, so most of this article is about conditions: which rod, which frame, and what procedure produces the number called "length". The derivation uses the two principles, the light-clock result of article 5 and elementary algebra. The result is then set beside four things in the sources: the Einstein texts that state it, the 1887 experiment that made it a live idea, the 1889 letter that first proposed a contraction, and a 1959 paper on why a photograph would not show it.

The sources actually read are Einstein's 1905 paper (sections 2 to 4), chapter XII of his 1916 book, the full text of Michelson and Morley's 1887 paper as transcribed on Wikisource, FitzGerald's 1889 letter in *Science*, and the abstract of a 1959 *Physical Review* paper. The Scope section states what was read from each.

## What "the length of a moving rod" means

For a rod at rest, measuring its length is easy: lay a ruler along it and read both ends at leisure. If the rod moves, the two ends must be read **at the same time**, otherwise the rod travels between the two readings and the number includes its own motion. "At the same time" needs a frame and a synchronization rule, so the length of a moving rod is a frame-dependent procedure from the start. Einstein's 1905 paper defines two operations. In operation (a) an observer moves with the rod and lays a measuring-rod along it "in just the same way as if all three were at rest". In operation (b), clocks of the stationary system, synchronized by the rule of section 1, are used to find "at what points of the stationary system the two ends of the rod to be measured are located at a definite time", and the distance between those points is measured with a rod at rest in that system. He calls the first result "the length of the rod in the moving system" and the second "the length of the (moving) rod in the stationary system". By the principle of relativity the first equals the length of the stationary rod. The second is what the two principles have to determine, and he states in advance that it "differs from" the first.

Two terms keep this clear.

- The **proper length** (or rest length) $$L_0$$ of a rod is its length in the frame where it is at rest, from operation (a). It does not depend on the frame in which anyone else describes it.
- The **length in K**, written $$L$$, is the distance between two marks made at one instant of K's synchronized time, one at each end of the rod, from operation (b).

The comparison in this article is therefore of two different procedures, not of one "true" length before and after a physical squeeze. Einstein's section 2 remarks that classical kinematics "tacitly assumes" that the two operations give precisely equal lengths. The two principles say they do not.

## A rod built from light

Article 5 used a light clock with the pulse bouncing across the clock, perpendicular to its motion. Turn the clock to lie along the motion and it becomes a probe of length. The device is again a thought experiment chosen because the principles say exactly how light behaves.

Put mirrors at the two ends of a rod of proper length $$L_0$$. In the rod's own frame, a pulse sent from the rear mirror reaches the front mirror and returns, and one tick of this clock takes

$$\Delta\tau = \frac{2L_0}{c}.$$

Both events, emission and return, are at the rear mirror, so one clock at one place times them: $$\Delta\tau$$ is a proper time, as in article 5.

Now take frame K, in which the rod moves along its length at speed $$v$$. Let $$L$$ be the distance in K between the two mirrors, measured by the procedure above. The assumptions used are these.

1. **Light moves at $$c$$ in K**, in both directions (principle 2, carried between frames by principle 1).
2. **The mirror separation in K is constant in time**, equal to $$L$$ at every K-instant. The rod moves uniformly and is at rest in its own frame, so this follows from the setup.
3. **The time between the two events in K is $$\gamma\,\Delta\tau$$**, the result of article 5, which applies because the two events happen at one place in the rod's frame.

The forward trip is a chase. During the time $$t_1$$ the pulse takes to reach the front mirror, that mirror moves a further $$v\,t_1$$, so $$c\,t_1 = L + v\,t_1$$, giving $$t_1 = L/(c - v)$$. On the way back the rear mirror runs toward the pulse, so $$c\,t_2 = L - v\,t_2$$, giving $$t_2 = L/(c + v)$$. The round trip in K is

$$\Delta t = \frac{L}{c-v} + \frac{L}{c+v} = \frac{2Lc}{c^2 - v^2} = \frac{2L}{c}\,\gamma^2.$$

Einstein uses the same two expressions, $$r_{AB}/(c-v)$$ and $$r_{AB}/(c+v)$$, in section 2 of the 1905 paper, where he argues that observers moving with a rod would find two clocks at its ends not synchronous. Set this equal to $$\gamma\,\Delta\tau = \gamma\cdot 2L_0/c$$ from assumption 3:

$$\frac{2L}{c}\,\gamma^2 = \gamma\,\frac{2L_0}{c} \quad\Longrightarrow\quad L = \frac{L_0}{\gamma} = L_0\sqrt{1 - v^2/c^2}.$$

Since $$\gamma \ge 1$$, the rod is shorter in K than at rest, by the factor $$1/\gamma$$, and only along the direction of motion in this derivation. The same factor also tells how the effect begins: for $$v \ll c$$, $$1 - 1/\gamma \approx \tfrac{1}{2}v^2/c^2$$.

A remark on what the argument does and does not use. It uses time dilation, so the two results are not independent: given the principles, one implies the other. It does not use the transformation of coordinates, which article 8 derives, and the optional section below gets the same factor from that transformation as a cross-check.

### Worked example

Take $$L_0 = 5$$ m and $$v = 0.6\,c$$, so $$\gamma = 5/4$$. In the rod's frame one tick is $$2L_0/c = 33.356$$ ns. In K the rod is $$L = L_0/\gamma = 4$$ m long. The pulse needs $$t_1 = 4\text{ m}/(0.4\,c) = 33.356$$ ns to catch the front mirror and $$t_2 = 4\text{ m}/(1.6\,c) = 8.339$$ ns to meet the returning rear mirror, in total 41.696 ns, which is $$\gamma$$ times 33.356 ns. The consistency was checked three ways: the closed form, a numerical solve of $$t_1 + t_2 = \gamma\,\Delta\tau$$ for $$L$$, and exact fractions with $$c = 1$$ at $$v = 3c/5$$, $$4c/5$$ and $$5c/13$$. In every case the round trip came out equal to $$\gamma$$ times $$2L_0/c$$.

Some values show where the effect begins to matter. Each row gives the length in K of a rod whose proper length is 1 metre.

| speed | $$1/\gamma$$ | length in K of a 1 m rod |
|---|---|---|
| $$0.1\,c$$ | 0.99499 | 0.99499 m |
| $$0.5\,c$$ | 0.86603 | 0.86603 m |
| $$0.6\,c$$ | 0.80000 | 0.80000 m |
| $$0.8\,c$$ | 0.60000 | 0.60000 m |
| $$0.9\,c$$ | 0.43589 | 0.43589 m |
| $$0.99\,c$$ | 0.14107 | 0.14107 m |

At the Earth's orbital speed, about 29.78 km/s, the fractional shortening is $$\tfrac{1}{2}v^2/c^2 = 4.93\times10^{-9}$$, so a 1 m rod is shorter by 4.93 nanometres. This is computed here from the stated speed and is the size of effect, not a measurement.

## Across the motion, nothing changes

The derivation above concerns a rod lying along the velocity. For lengths perpendicular to the motion, article 5 took the unchanged separation as an input from Einstein's section 4. Here is the argument behind that input, as the 1905 paper gives it in section 3. Take the part of the $$\eta$$ axis of the moving system k between $$\eta = 0$$ and $$\eta = l$$, a rod moving perpendicularly to its own length. Its length measured in K is $$l/\varphi(v)$$, where $$\varphi$$ is a function the derivation leaves open for the moment. By symmetry, the paper says, this length "must depend only on the velocity and not on the direction and the sense of the motion", so $$\varphi(v) = \varphi(-v)$$. Combined with the relation $$\varphi(v)\,\varphi(-v) = 1$$ obtained earlier in the paper, this gives $$\varphi(v)^2 = 1$$ and, for a positive length, $$\varphi(v) = 1$$. The result in section 4 is the sentence that "the Y and Z dimensions of the sphere (and therefore of every rigid body of no matter what form) do not appear modified by the motion". The x dimension, he continues, "appears shortened in the ratio" $$1 : \sqrt{1 - v^2/c^2}$$, and for $$v = c$$ all moving objects "shrivel up into plane figures". He then adds that for speeds beyond that of light "our deliberations become meaningless".

The argument for $$\varphi(v) = 1$$ rests on his earlier steps, which treat the transformation as linear, a property he attributes to the homogeneity of space and time, and which use the principle of relativity. It is carried here as stated, not re-derived.

## Each frame says the other's rod is shorter

Principle 1 makes the situation symmetric. If a rod at rest in K' is shorter by $$1/\gamma$$ as measured in K, then a rod at rest in K is shorter by $$1/\gamma$$ as measured in K'. Einstein's 1916 book makes this point for the metre-rod, saying that a rod at rest with respect to K, judged from K', gives a result that is "quite in accordance with the principle of relativity".

This looks like a contradiction: each rod would be shorter than the other. It is not, and a concrete case shows why. The numbers are the ones above.

![Top: frame K, a 4 m rod moving right with marks at both ends made at one instant of K, beside the K ruler reading 0 m and 4 m. Bottom: frame K', where the rod is 5 m long and at rest and the K ruler is 3.2 m long and moves left; at one time the front mark is made, and 10.007 ns later the rear mark is made.]({{ '/assets/pic/relativity-post-6-measure.png' | relative_url }})
_The same two marks in two frames, for a rod of proper length 5 m moving at 0.6 c. In K the marks are made at one instant and are 4 m apart. In K' they are made 10.007 ns apart, with the front mark first, and the K ruler between them is only 3.2 m long. The figure is this series' own._

In K, mark the two ends of the moving rod at one K-instant. The marks are 4 m apart, so K reports $$L = 4$$ m. Now describe the same two marking events in the rod's frame K', where the rod is 5 m long and at rest, and the ruler of K moves to the left at $$0.6\,c$$. The ruler's marks are 4 m apart in K, so by the same contraction rule they are $$4/\gamma = 3.2$$ m apart in K'. The front mark is made when the front end of the rod meets the ruler's front tick. At that K'-moment the ruler's rear tick is $$5 - 3.2 = 1.8$$ m from the rear end of the rod, and it approaches at $$0.6\,c$$, so it reaches the rear end $$1.8\text{ m}/(0.6\,c) = 3.0\text{ m}/c = 10.007$$ ns later. So in K' the front mark is made 10.007 ns before the rear mark.

Both descriptions are consistent with the same two events, and the arithmetic was checked in exact fractions ($$\gamma = 5/4$$, $$16/5$$ m, $$3$$ m$$/c$$) and with the Lorentz transformation of article 8, used here only as a check: with $$\Delta x = 4$$ m and $$\Delta t = 0$$ in K, it gives $$\Delta x' = 5$$ m and $$\Delta t' = -3.0$$ m$$/c$$. One further check uses the invariant combination of article 9: $$-(0)^2 + 4^2 = 16$$ in K and $$-3^2 + 5^2 = 16$$ in K'.

So the contradiction disappears for the same reason as in article 5. K compares **one rod with two marks made at one K-instant**. K' compares the same rod with two marks that it says were made at different instants. Each frame's claim about the other rod is about a measurement whose simultaneity condition the other frame does not share (article 3). There is no frame-independent answer to the question of which rod is really shorter, because the two rods are not being compared by a single procedure that both frames accept.

Bringing a rod to rest, or making two objects coincide and stay together, involves forces and the rigidity of materials. That is a different question from the kinematic one here, and the example above tracks only where marks and ends are.

### A barn-and-pole example with the same numbers

Replace the ruler marks by the ends of a barn with a rest length of 4 m, and the rod by a pole with a rest length of 5 m moving at $$0.6\,c$$ along the barn's length. In the barn's frame the pole is 4 m long, and its ends are at the barn's two ends at one barn-instant. In the pole's frame the pole is 5 m long and the barn only 3.2 m, so the pole is longer than the barn. These are consistent for the reason above: in the pole's frame the pole's front end passes the barn's far end 10.007 ns before its rear end passes the near end, so the two coincidences are not simultaneous there. The question whether the pole is "inside" the barn has the answer yes in one frame at one instant, and no frame-independent answer. The example is only about where ends are. What would happen if doors were slammed or the pole were stopped is not described by these kinematics.

## Einstein's form

Einstein obtains the same result in section 4 from the transformation equations of section 3, which article 8 obtains in turn. Take a rigid sphere of radius $$R$$ at rest in the moving system k, with its centre at the origin. Its surface is $$\xi^2 + \eta^2 + \zeta^2 = R^2$$. Using $$\xi = \beta\,(x - vt)$$, $$\eta = y$$, $$\zeta = z$$ with $$\beta = 1/\sqrt{1 - v^2/c^2}$$ (his symbol for the factor called $$\gamma$$ here) and setting $$t = 0$$ gives

$$\frac{x^2}{\left(\sqrt{1 - v^2/c^2}\right)^2} + y^2 + z^2 = R^2,$$

which is an ellipsoid of revolution with axes $$R\sqrt{1 - v^2/c^2}$$, $$R$$ and $$R$$ as seen from the stationary system. The $$t = 0$$ choice is the optional algebra's version of operation (b): both points of the surface are read at one instant of the stationary system's time. For a rod from $$\xi = 0$$ to $$\xi = L_0$$ the same substitution gives $$x = \xi/\beta$$, hence $$L = L_0/\gamma$$, the light-rod result. The 1916 book gives the same statement for a metre-rod, in text with formulas that were images and that were not read: "The rigid rod is thus shorter when in motion than when at rest, and the more quickly it is moving, the shorter is the rod". It adds that if the Galilean transformation were used instead, "we should not have obtained a contraction of the rod as a consequence of its motion".

## Where the idea came from, and what the sources show

This section describes what three documents report. It is not a history of the field.

**The 1887 experiment.** Michelson and Morley's paper describes an interferometer on a stone about 1.5 m square floating on mercury, with mirrors at its corners. A beam was split into two that followed perpendicular paths, the light path being lengthened to about 11 m by repeated reflection, and the paper had the apparatus rotate. The paper states that, for the Earth's orbital motion alone, the displacement of the fringes expected on rotating the apparatus was $$2Dv^2/V^2$$ with $$D$$ the path length, which for $$D \approx 11$$ m, about $$2\times10^7$$ wavelengths of yellow light by the paper's count, gave 0.4 fringe. It then reports: "The actual displacement was certainly less than the twentieth part of this, and probably less than the fortieth part." The authors conclude that the relative velocity of the Earth and the ether is probably less than one sixth of the Earth's orbital velocity and certainly less than one quarter of it. The full text transcribed on Wikisource contains no mention of a contraction of the apparatus.

**The 1889 proposal.** FitzGerald's short letter in *Science* refers to the experiment and suggests that "almost the only hypothesis that can reconcile this opposition is that the length of material bodies changes, according as they are moving through the ether or across it, by an amount depending on the square of the ratio of their velocity to that of light". He gives his reasoning as an analogy with electric forces: "it seems a not improbable supposition that the molecular forces are affected by the motion, and that the size of a body alters consequently". This is a hypothesis about matter moving through an ether, which differs from the later derivation from two principles with no ether in the premises. The coincidence of the proposed size of the effect with $$1/\gamma$$ is not something the letter states, and the letter does not give a formula.

**Why a contraction by $$1/\gamma$$ appears here.** The following is this article's own computation. Use a made-up apparatus with two 5 m arms, each timing a light round trip, moving at $$0.6\,c$$ relative to K, one arm along the motion and one across. The arm across the motion has path half-length from $$(c\,t/2)^2 = L_0^2 + (v\,t/2)^2$$, the same triangle as in article 5, so its round trip is $$\gamma\cdot 2L_0/c = 41.696$$ ns. The arm along the motion, if it were not shortened, would take $$\gamma^2\cdot 2L_0/c = 52.119$$ ns, which differs by 10.424 ns. If its length in K is $$L_0/\gamma$$, its round trip becomes $$\gamma^2\cdot 2(L_0/\gamma)/c = \gamma\cdot 2L_0/c = 41.696$$ ns, equal to the other arm.

![Left: the factor one over gamma against speed in units of c, from 1 at rest to near 0 close to c, with dots at 0.6 c, 0.9 c and 0.99 c. Right: three bars of light round-trip time for a made-up pair of 5 m arms moving at 0.6 c in K, 52.12 ns for the arm along the motion without contraction, 41.70 ns for the same arm contracted and 41.70 ns for the arm across the motion.]({{ '/assets/pic/relativity-post-6-scale.png' | relative_url }})
_Left: the factor $$1/\gamma$$ along the motion. Right: the series' own computation for a made-up two-arm light apparatus, not the 1887 apparatus; it shows that the factor $$1/\gamma$$ equalizes the two arms' round-trip times. The figure is this series' own._

That is a consistency result, and the direction of the logic matters. It shows that a shortening of the arm along the motion by $$1/\gamma$$ makes the two round-trip times agree in this arrangement. It does not show that the contraction was observed, and it does not say that a null result alone selects this explanation. The 1887 paper itself reports only the fringe shift and its bound. How the null result and later tests bear on relativity is the subject of article 18.

**A caution on the word "see".** The abstract of a 1959 *Physical Review* paper, "Invisibility of the Lorentz Contraction", states that observers photographing a meter stick simultaneously from the same position "will obtain precisely the same picture, except for a change in scale given by the Doppler shift ratio, irrespective of their velocity relative to the meter stick", and that "the Lorentz contraction will not be visible, although correction for the finite velocity of light will reveal it to be present". This fits the measurement-versus-sight distinction of article 5. Light from the two ends of a moving rod arrives at the camera after different travel times, so a photograph records the ends at different emission times, which is not operation (b). Only the abstract was read, so the paper's calculation and its treatment of other shapes are not described here.

## What this does not mean

**It does not mean the rod is physically squeezed.** No force acts on the rod and its atoms are not pushed closer together in its own frame. A person carrying it measures $$L_0$$ with a ruler at rest beside it, by principle 1. What differs is the length found by a particular procedure that uses K's simultaneity.

**It does not mean the shortening is what a camera or an eye records.** The 1959 abstract above addresses photographs. What is seen also depends on light-travel delay for the different parts of the object, as in article 5's discussion of seeing a clock.

**It does not mean length is a single property that merely changes.** The proper length is invariant in the sense that every frame agrees on the rest length of a given rod once it knows which frame the rod is at rest in. The length in K is a different quantity, defined with K's simultaneity, and it depends on $$v$$.

**It does not mean lengths shrink in every direction.** The factor applies along the velocity. Across it, section 3 of the 1905 paper gives the result as unchanged.

**It does not mean the effect is large for everyday objects.** The table gives the size: about 5 nm per metre at the Earth's orbital speed, and the effect grows only as $$v^2/c^2$$ for slow speeds.

**It does not mean the picture of a smoothly shrinking object is complete.** Real objects are made of matter held together by forces, and the full treatment of accelerating or stopping them is not part of this article.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 paper supports the two-operations definition of the length of a moving rod, the statement that the second operation gives a different value, the argument for $$\varphi(v) = 1$$, and the shortening ratio $$1 : \sqrt{1 - v^2/c^2}$$ along the motion. The 1916 book supports the same statement for a metre-rod and the remark about the Galilean transformation.
2. Michelson and Morley's 1887 paper supports the expected displacement of 0.4 fringe for the Earth's orbital speed, the reported bound of less than a twentieth (probably less than a fortieth) of it, and the conclusion about the relative velocity. It does not discuss a contraction.
3. FitzGerald's 1889 letter supports the statement that he suggested a length change by an amount depending on the square of the ratio of the velocity to that of light, as a hypothesis, with no formula.
4. The 1959 abstract supports the stated claim that the contraction would not be visible in a photograph and would be revealed by correction for the finite velocity of light. Nothing beyond the abstract is claimed.
5. The light-rod derivation, both worked examples, the barn-and-pole example and the two-arm computation are this series' own, from the stated formulas.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, the English translation on Fourmilab, sections 2 to 4 (the definition of length, the argument for the transverse factor and the moving-sphere passage); the German original was not read, and some formulas appear in the extracted text as LaTeX alt-text. For the 1916 book, chapter XII in the Project Gutenberg text of the authorised translation; its displayed formulas are images that were not read. For Michelson and Morley, the full text of the 1887 paper as transcribed on Wikisource, read against the quoted passages; the figures and the original journal pages were not examined. For FitzGerald, the whole letter as transcribed on Wikisource, which names the journal and volume (*Science* 13, p. 390, 1889). For the 1959 paper, only the abstract and publication details on the *Physical Review* page, since the full text requires authorization; the author's name did not appear in what was read, so none is given. Lorentz's own papers, Kennedy and Thorndike's experiment, direct tests of the length-contraction prediction and measurements with high-energy particle beams were not read for this article and are not described. The worked numbers were run in code three ways where applicable: closed form, numerical solution and exact fractions.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), [Einstein's *Relativity: The Special and General Theory*](https://www.gutenberg.org/cache/epub/30155/pg30155-images.html), [Michelson and Morley's 1887 paper](https://en.wikisource.org/wiki/On_the_Relative_Motion_of_the_Earth_and_the_Luminiferous_Ether), [FitzGerald's 1889 letter](https://en.wikisource.org/wiki/The_Ether_and_the_Earth%27s_Atmosphere) and [the 1959 paper on the visibility of the Lorentz contraction](https://doi.org/10.1103/PhysRev.116.1041).

A moving rod is shorter along its motion because its length in a frame is found by marking both ends at one instant of that frame's time, and the two principles make that instant differ from the one used in the rod's own frame. The same difference of simultaneity that made each frame call the other's clock slow makes each call the other's rod short. Article 7 puts two clocks back together: when one of them has travelled out and returned, the symmetry between the frames is broken by the path, and the question becomes how much each clock has aged.
