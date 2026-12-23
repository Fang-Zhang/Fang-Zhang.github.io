---
title: "Relativity, Explained (11/20): Gravity and Falling"
date: 2027-04-07 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, gravity, equivalence-principle, free-fall, einstein, series]
math: true
description: "Why general relativity starts from falling bodies: Newton's gravity and the coincidence that every body falls at the same rate, Newton's own pendulum test of it, Einstein's accelerated-chest argument, what a freely falling cabin can and cannot tell its occupants, why the equivalence is only local and where the leftover tidal effect comes from, and how precisely the equal-fall statement has been tested (MICROSCOPE, 2022). With exact worked examples, an independent numerical check, and a careful account of what the equivalence principle does and does not say. Eleventh of 20 articles, and the first of Part III."
---

**Where this sits:** Part III of IV - General relativity. This is article 11 of 20 in *Relativity, Explained*, and the first article of Part III. Parts I and II built the special theory: light speed and simultaneity, time dilation and length contraction, the Lorentz transformation, spacetime, and energy and momentum, all in inertial frames with no gravity. This article asks what gravity does to that picture. It starts from the oldest and plainest fact about gravity, that bodies of very different make fall together, and from Einstein's use of it: a laboratory in free fall behaves, locally, like an inertial frame of special relativity. It also marks where the argument ends, because the part of gravity that no free-fall frame removes is what article 12 turns into geometry.

![The four parts of the series as a row of boxes, with Part III, General relativity, highlighted, above a strip of twenty numbered cells with cell 11 highlighted.]({{ '/assets/pic/relativity-post-11-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part III, highlighted, covers articles 11 to 16; this is article 11. The grouping is this series' own._

Drop a lead ball and a wooden ball of the same size from the same height, in a vacuum, and they land together. In Newton's theory this is a consequence of a numerical coincidence: the factor that measures how strongly gravity pulls on a body and the factor that measures how strongly the body resists being accelerated turn out to be the same, for lead and wood and everything else tried. The coincidence cancels out of every falling-body calculation, and Newton's theory has no explanation of it. Einstein took it as a clue. If everything falls the same way, a person falling with a cabin around them has no way to tell, from what happens inside the cabin, that gravity is present. This article follows that thread, measures how far it goes, and finds where it stops.

## The setting and its conditions

Everything below holds under these conditions.

- Gravity is weak and slowly varying, and speeds are far below $$c$$. The calculations use Newtonian gravity, $$a = G M / r^2$$, as a working model. The equivalence argument is about what gravity looks like, not yet about its relativistic theory, which begins in article 12.
- Earth is treated as a non-rotating sphere of mass $$M$$ and radius $$R = 6.371 \times 10^{6}$$ m, with $$GM = 3.986004418 \times 10^{14}$$ m$$^3$$/s$$^2$$. These are standard values that this article did not re-source; they are used for illustrative arithmetic, and the resulting surface value $$g = GM/R^2 = 9.82$$ m/s$$^2$$ differs slightly from measured local values, which are not used. Air resistance is ignored.
- A **cabin** is a closed room, small compared with the distance to the mass that attracts it, equipped with ordinary instruments: a ball, a scale, a clock, a light beam. "Free fall" means the cabin moves under gravity alone, with no thrust and no drag. Orbiting is free fall.
- **Mass** here has two roles that the theory must keep apart. The **inertial mass** $$m_i$$ is the factor in Newton's second law, $$F = m_i a$$. The **gravitational mass** $$m_g$$ is the factor that sets the pull of gravity on the body, $$F = m_g\,GM/r^2$$. For a body, the invariant mass of article 10 plays the role of $$m_i$$.
- "Same acceleration" always means the same acceleration of bodies at the same place, from the same gravitational source, ignoring other forces.

## Newton's account, and the coincidence in it

In Newton's theory, a body of gravitational mass $$m_g$$ at distance $$r$$ from the centre of a much larger body of mass $$M$$ feels the force $$F = m_g\,G M / r^2$$ toward it. Newton's second law then gives

$$m_i\,a = m_g\,\frac{G M}{r^2}, \qquad a = \frac{m_g}{m_i}\,\frac{G M}{r^2}.$$

If the ratio $$m_g/m_i$$ were different for different materials, a lead ball and a wooden ball would fall with different accelerations. If it is the same for all bodies, it can be absorbed into the constant $$G$$ and $$a = GM/r^2$$ is the acceleration of everything. For a ball of any mass at the surface of the sphere above, the code gave $$a = 9.820250$$ m/s$$^2$$ for masses of 0.001 kg, 1 kg and 1000 kg alike; the force scales with the mass and the mass cancels.

Newton tested the ratio. In Book III of the *Principia*, Proposition VI, in the Motte translation read here, he writes that it "has been, now of a long time, observed by others" that all sorts of heavy bodies "descend to the Earth from equal heights in equal times," allowing for air resistance, and that this equality can be seen "to a great accuracy, by the help of pendulums." He tried "gold, silver, lead, glass, sand, common salt, wood, water, and wheat," hung equal weights of different materials in two identical wooden boxes on threads of 11 feet, and watched them swing together "for a long time, with equal vibrations." His own estimate of the sensitivity: "I could manifestly have discovered a difference of matter less than the thousandth part of the whole, had any such been." In the terms of this article, a difference in $$m_g/m_i$$ between materials of one part in a thousand would have shown. It did not.

The same proposition adds an astronomical argument: the regular motions of Jupiter's satellites show that they and Jupiter are attracted toward the Sun in proportion to their quantities of matter, since otherwise "the motions of the satellites would be disturbed." And a corollary draws a contrast that matters here: "The power of gravity is of a different nature from the power of magnetism." Magnetic attraction is not proportional to the quantity of matter: "Some bodies are attracted more by the magnet, others less; most bodies not at all." Equal fall is a special property of gravity, not of forces in general. A charged ball and a neutral ball in an electric field accelerate differently, and the equivalence argument below fails for them.

**What Newton's theory does not supply** is a reason. In that theory $$m_g = m_i$$ is an extra fact, one entry in a table of measured numbers. A theory in which it was a consequence would be preferable, and that is the opening Einstein used.

## Falling means weightless

Start with what the equal-fall fact does to the experience of a falling cabin. Cut the cable of a closed cabin near Earth's surface. Cabin, occupant and any loose ball all accelerate downward at $$g$$. A ball released inside stays where it was let go, relative to the cabin, because the ball and the cabin fall the same way. A scale under the ball reads zero. The floor no longer pushes up on the occupant, and weight, as the push of the floor, vanishes.

This works for orbits too, because an orbit is free fall sideways. At an assumed altitude of 400 km, chosen here for illustration, the distance from Earth's centre is $$r = 6.771 \times 10^{6}$$ m and the Newtonian gravitational acceleration is $$GM/r^2 = 8.694$$ m/s$$^2$$, which is 88.5% of the surface value. A circular orbit at that radius has speed $$\sqrt{GM/r} = 7672.6$$ m/s and a period of 92.4 minutes, and $$v^2/r$$ equals $$8.694$$ m/s$$^2$$ again, as it must. The occupants of such a cabin float not because gravity is absent, since it is nearly as strong as on the ground, but because everything in the cabin falls together.

## Einstein's chest

Einstein's popular book *Relativity: The Special and General Theory*, in the English translation on Project Gutenberg, section 20, gives the argument in a few paragraphs. Imagine "a large portion of empty space, so far removed from stars and other appreciable masses" that a Galilean frame, the inertial frame of article 4, is available. In it sits "a spacious chest resembling a room," with an observer for whom "gravitation naturally does not exist." Someone starts pulling the chest "upwards" with a constant force, so the chest accelerates uniformly.

The observer inside feels the floor press against their feet. Einstein's description: "He is then standing in the chest in exactly the same way as anyone stands in a room of a home on our earth." If the observer lets go of a body, the body is no longer accelerated with the chest and the floor rises to meet it. Einstein adds that "the acceleration of the body towards the floor of the chest is always of the same magnitude, whatever kind of body he may happen to use for the experiment." The observer can then conclude that the chest is at rest in a constant gravitational field, held up by a rope. Einstein asks: "Ought we to smile at the man and say that he errs in his conclusion?" and answers: "I do not believe we ought to if we wish to remain consistent; we must rather admit that his mode of grasping the situation violates neither reason nor known mechanical laws."

![Four closed cabins in two rows. A: a rocket far from any mass accelerating upward at g, with a released ball approaching the floor and a scale showing the ball's weight. B: a cabin at rest on the ground with the same readings. C: a cabin in free fall near Earth, with the ball floating and the scale reading zero. D: a cabin coasting far from any mass, with the same readings as C. Orange double arrows mark A as equivalent to B, and C as equivalent to D.]({{ '/assets/pic/relativity-post-11-cabins.png' | relative_url }})
_Two local equivalences. Cabin A, uniformly accelerated far from any mass, gives the same readings as cabin B at rest on the ground; cabin C, in free fall, gives the same readings as cabin D, coasting in empty space. The panels are this series' sketches, in the situations described by Einstein's chest, extended by one pair._

The cabins figure shows both directions of the argument. The first pair is Einstein's: acceleration is indistinguishable from a gravitational field. The second pair runs it backward: free fall in a gravitational field is indistinguishable from the absence of one. Einstein's text then states what the argument rests on: "the possibility of this mode of interpretation rests on the fundamental property of the gravitational field of giving all bodies the same acceleration, or, what comes to the same thing, on the law of the equality of inertial and gravitational mass." If that law failed, the observer would see lead and wood behave differently and could tell the rocket from the ground. He also shows how the same fact looks from two sides. A rope holding a body in the chest is under tension that, in the observer's interpretation, is set by the body's gravitational mass, and in the outside observer's, by its inertial mass. The two are the same number only because $$m_g = m_i$$.

An example with numbers shows how small a first-order effect is. In cabin A, let the cabin be 3 m wide and accelerate upward at $$g$$, and let a light beam cross it horizontally. The crossing takes $$3/c = 1.001 \times 10^{-8}$$ s, during which the cabin rises $$\tfrac12 g t^2 = 4.917 \times 10^{-16}$$ m, so the beam, which travels straight in the inertial frame, reaches the far wall that much lower, measured in the cabin. A numerical integration of the cabin's motion gave the same figure. By the equivalence just described, a light beam in cabin B bends by the same amount at the same place, to first order. That is a consequence of the argument, not a result read from an experiment, and the number is far too small to observe in a cabin that size. The full bending of light past the Sun requires the curvature of article 12, and is not derived here.

## The equivalence principle, stated with its conditions

The weak form, what Newton tested, is the statement quoted from the abstract of the MICROSCOPE paper (below): "two bodies of different compositions and/or masses fall at the same rate in the same gravitational field." The statement of the form used by Einstein's argument is stronger. In this series' wording:

> In a small enough cabin, freely falling, over a short enough time, and to the precision of the instruments, all non-gravitational experiments give the same results as in an inertial frame of special relativity far from any mass.

Each clause is a condition, and the examples below show why:

- **Freely falling.** Thrust, a floor, a tether or drag break it. Cabin B is not in free fall and does feel gravity as weight.
- **Small enough.** The size has to be small compared with how fast the field changes. The next section computes this.
- **Short enough.** Small differences accumulate with time.
- **To the precision of the instruments.** The principle is a claim about experiments, and each experiment has a limit. A better instrument can detect a difference that a worse one misses.
- **Non-gravitational experiments.** The principle covers mechanics, light, clocks and the rest, but a test that measures gravity itself, such as the gravity of a nearby mass, is not covered.

The weak form is about falling bodies and can be tested by dropping them. The stronger form quoted above also covers light, clocks and other physics, and its tests were not examined for this article; the one that article 13 takes up is how gravity changes the rate of clocks.

## Why the equivalence is only local

The cabin argument has a limit, and Einstein states it in the same section. After the chest argument he warns "against a misconception." One might think that a gravitational field is always only apparent and can always be removed by a choice of reference body. His reply: "This is by no means true for all gravitational fields, but only for those of quite special form. It is, for instance, impossible to choose a body of reference such that, as judged from it, the gravitational field of the earth (in its entirety) vanishes."

Earth's field is not uniform, and the next calculation shows what is left when free fall removes the uniform part. Consider two balls released at rest side by side, near the surface, and compare their accelerations in Newton's theory. A falling cabin is a good frame to describe this in, since in it the common acceleration $$GM/R^2$$ vanishes, and only the differences between neighbouring free-fall paths remain.

- **Vertically separated balls.** The field $$-GM/r^2$$ is stronger at lower altitude. Two balls a height $$h$$ apart differ in acceleration by $$2GM\,h/R^3$$, so the lower falls a little faster and the gap stretches.
- **Horizontally separated balls.** Both fall toward Earth's centre, along lines that converge. Balls a distance $$L$$ apart accelerate toward each other with relative acceleration $$GM\,L/R^3$$.

![Left: two sketches. A vertical pair of balls above Earth, where the lower is pulled harder and the gap stretches, and a side-by-side pair that falls along converging directions so the gap shrinks. Right: a log-log plot of relative acceleration in metres per second squared against the size of the region in metres, with a red line for vertical stretch at the surface, a blue dashed line for horizontal squeeze at the surface, and a green dash-dotted line for vertical stretch at 400 km altitude. Marked points: 6.2e-6 at 2 m and 3.1e-4 at 100 m.]({{ '/assets/pic/relativity-post-11-tides.png' | relative_url }})
_What a falling cabin cannot remove. The relative acceleration between two free-falling points grows in proportion to their separation. The plot uses the Newtonian field of a spherical Earth with the values given above; the sketches are not to scale. The figures are this series' own._

For a cabin 2 m tall at the surface the vertical difference is $$6.166 \times 10^{-6}$$ m/s$$^2$$, about $$6.3 \times 10^{-7}$$ of $$g$$. For a region 100 m across it is $$3.083 \times 10^{-4}$$ m/s$$^2$$, $$3.1 \times 10^{-5}$$ of $$g$$. In the 400 km orbit, over 10 m, the stretch is $$2.568 \times 10^{-5}$$ m/s$$^2$$, $$2.6 \times 10^{-6}$$ of the surface value of $$g$$. These numbers were also computed from the exact Newtonian field difference between the two points, without the linear formula, and the two agreed to the printed precision.

Time matters as well. Two balls released at rest 100 m apart side by side, and followed for 10 s of fall (491 m, from a numerical integration of the exact field), end up 99.99229 m apart: they have drawn 7.71 mm closer, equal to the estimate $$L\,g\,t^2/(2R) = 7.71$$ mm from the formula above. Over a second the change would be a hundred times smaller. Whether that counts as "no difference" depends on the precision of the instrument and the duration of the test.

This leftover, a relative acceleration between neighbouring free-fall paths that depends on the field's variation in space, is called the **tidal** effect, since it is the same effect that raises ocean tides. It is the part of gravity that is real in every frame: one cannot choose a cabin in which it vanishes, only make it small by making the cabin small or the time short. It is also the gap between a uniform field, which acceleration can imitate exactly, and a real one. Article 12 shows how this leftover is described by the curvature of spacetime.

## Optional algebra

Newton's field of a point mass is $$\mathbf{a}(\mathbf{x}) = -GM\,\mathbf{x}/|\mathbf{x}|^3$$. Take a reference point at distance $$R$$ and a second point displaced from it by a small vector $$\boldsymbol{\delta}$$. Subtracting the field at the reference point, which is what moving into the cabin's own free-fall frame does, leaves the first-order term of the Taylor expansion:

$$\Delta a_{\text{radial}} = +\frac{2GM}{R^3}\,\delta_{\text{radial}}, \qquad \Delta a_{\text{horizontal}} = -\frac{GM}{R^3}\,\delta_{\text{horizontal}}.$$

The first follows from $$\frac{d}{dr}\!\left(-\frac{GM}{r^2}\right) = +\frac{2GM}{r^3}$$: the field points inward and gets weaker with height, so a point above falls less than the reference, an outward relative acceleration. The second comes from the field's direction, which tilts toward the centre by an angle $$\delta_{\text{horizontal}}/R$$ when one moves sideways by $$\delta_{\text{horizontal}}$$; the inward pull $$GM/R^2$$ times that small angle gives $$GM\,\delta_{\text{horizontal}}/R^3$$. The three numbers $$+2$$, $$-1$$, $$-1$$ for the radial and two transverse directions add to zero, a property of Newton's gravity in empty space that article 14 returns to. The uniform term $$-GM/R^2$$ is the part that the cabin removes, and these first-order terms are what remains. The check in the code compared these formulas with the exact field difference and found agreement at 2 m and 100 m.

Light-crossing example: the drop in the cabin is $$\tfrac12 g (w/c)^2$$ for a cabin of width $$w$$. For $$w = 3$$ m this is $$4.9 \times 10^{-16}$$ m. The velocity the cabin gains in that time is $$g\,w/c = 9.8 \times 10^{-8}$$ m/s, so the Newtonian description of the cabin's motion is accurate.

## How well is equal fall tested?

The best direct tests compare the accelerations of two different materials in the same field and ask how big the difference can be. The quantity reported is the **Eotvos parameter**, written $$\eta$$ and, in the CQG paper abstract, defined as $$\eta(A,B) = 2\,\dfrac{a_A - a_B}{a_A + a_B}$$ for two test bodies A and B. A value of zero means equal fall.

The MICROSCOPE satellite compared two collocated test masses of titanium and platinum alloys as they orbited Earth, measuring "the electrostatic forces required to keep them in equilibrium." According to the abstract of the *Physical Review Letters* paper, the mission lasted two and a half years and gathered five months' worth of free-fall science data, and: "We found no violation of the WEP," with the Eotvos parameter of the titanium and platinum pair constrained to $$\eta(\text{Ti, Pt}) = [-1.5 \pm 2.3\,\text{(stat)} \pm 1.5\,\text{(syst)}] \times 10^{-15}$$ at 1 sigma in statistical errors. The abstract of the companion *Classical and Quantum Gravity* paper puts the same result as "no EP violation at the level of $$2.7 \times 10^{-15}$$ if we combine stochastic and systematic errors quadratically," and calls it "an improvement of almost two orders of magnitude" over the previous best such test, by the Eot-Wash group. It also reports a control in which two test masses of the same composition were compared. The quadrature sum is $$\sqrt{2.3^2 + 1.5^2} = 2.746$$, which rounds to the reported $$2.7$$.

In terms of the earlier numbers: an Eotvos parameter of $$2.7 \times 10^{-15}$$ at the orbital acceleration of 8.694 m/s$$^2$$ corresponds to a limit on a difference in acceleration of about $$2.3 \times 10^{-14}$$ m/s$$^2$$. Newton's pendulum sensitivity of one part in a thousand is larger than this limit by a factor of $$3.7 \times 10^{11}$$. Those are this article's own conversions of the reported numbers, not statements from the papers.

The result is a limit, not a measurement of exact equality: it says that no difference was found at the stated level for titanium and platinum alloys, under the conditions of that experiment. Other pairs of materials, other accelerations and other types of experiment were not examined for this article. The CQG paper's introduction says the weak equivalence principle has been tested with higher and higher precision "since its use by Einstein in 1907 as a starting point of GR"; that sentence is the paper's, and this article did not read Einstein's 1907 paper.

## Where the analogies stop

**"Gravity is just acceleration" is wrong as a general statement.** The chest argument works for a uniform field in a small region, and Einstein's own warning is that Earth's field "in its entirety" cannot be made to vanish. A rocket accelerating in empty space and a stationary cabin on Earth differ in the tidal terms: over a large enough region or long enough time, the balls near the Earth's surface converge and the balls in the rocket do not.

**"Free fall is weightlessness because gravity switches off" is also wrong.** In the 400 km orbit the pull is 88.5% of the surface value. What vanishes is weight in the sense of a floor pushing back, not the force of gravity on the body in Newton's description, and the relative difference between neighbouring points does not vanish.

**The cabin is not a perfect inertial frame.** It is one to the precision of the experiment inside it. The table of conditions above is part of the statement, not decoration.

**The equivalence is a statement about local experiments, not about what happens far away.** A person in a cabin in free fall near Earth and a person in a cabin in free fall near the Moon each find locally the same physics. The two cabins are not in one common inertial frame, and a comparison between them across the large distance is outside the equivalence principle.

## What this does not mean

**It does not mean that Newton's account is simply wrong at its own level.** For weak fields and slow speeds Newton's gravity predicts the falling-body numbers used above, and article 14 returns to how it emerges as a limit of Einstein's theory.

**It does not by itself give the field equations or the geometry.** The equivalence principle says which local frames look like special relativity. It does not say how matter produces the leftover tidal terms or how those terms are encoded; that is articles 12 and 14.

**It does not mean everything falls identically in every circumstance.** Air resistance, electric charge, magnetic forces and thrust all change motion, and Newton already noted that magnetism does not scale with the quantity of matter.

**It does not rest on a single experiment.** The weak statement has a long record of tests, and this article read one primary modern one, at abstract depth, plus Newton's own report.

## Checking the numbers

Every number was computed in code and checked a second way.

1. **Mass cancels.** For 0.001 kg, 1 kg and 1000 kg, $$F/m_i$$ with $$F = G M m / R^2$$ gave $$9.820250$$ m/s$$^2$$ each time. $$GM/R^2 = 9.8203$$.
2. **Drop from 20 m.** Analytic: $$t = \sqrt{2h/g} = 2.0182$$ s and $$v = 19.819$$ m/s. A numerical integration with 1 microsecond steps gave the same values.
3. **Mass ratio sensitivity.** If $$m_g/m_i = 1 + \varepsilon$$, the acceleration changes by $$\varepsilon g$$: $$9.82 \times 10^{-3}$$ m/s$$^2$$ for $$\varepsilon = 10^{-3}$$ and $$2.65 \times 10^{-14}$$ m/s$$^2$$ at $$\varepsilon = 2.7 \times 10^{-15}$$.
4. **Orbit at 400 km.** $$GM/r^2 = 8.694$$ m/s$$^2$$ (88.5% of 9.8203), speed 7672.6 m/s, period 92.4 min, and $$v^2/r = 8.694$$ m/s$$^2$$.
5. **Light crossing.** $$3/c = 1.001 \times 10^{-8}$$ s, drop $$4.917 \times 10^{-16}$$ m both analytically and by numerical stepping of the cabin's motion.
6. **Tidal formulas.** For $$L = 2$$ m the exact vertical difference is $$6.1656 \times 10^{-6}$$ m/s$$^2$$ and the formula $$2GML/R^3$$ gives $$6.1656 \times 10^{-6}$$; at $$L = 100$$ m, $$3.0827 \times 10^{-4}$$ against $$3.0828 \times 10^{-4}$$. For the horizontal case, a point $$L/2$$ to the side has sideways acceleration $$-1.5414 \times 10^{-6}$$ ($$L = 2$$) and $$-7.7070 \times 10^{-5}$$ ($$L = 100$$), matching $$-GM(L/2)/R^3$$.
7. **Two balls 100 m apart for 10 s.** Exact-field numerical integration: separation 99.99229 m, change $$-0.00771$$ m, fall 491.07 m; linear estimate $$-0.00771$$ m.
8. **Orbit tidal.** $$2GM \cdot 10/r^3 = 2.568 \times 10^{-5}$$ m/s$$^2$$, $$2.62 \times 10^{-6}$$ of the surface $$g$$. Surface: $$6.166 \times 10^{-6}$$ m/s$$^2$$ at 2 m ($$6.28 \times 10^{-7}$$ of $$g$$) and $$3.083 \times 10^{-4}$$ at 100 m ($$3.14 \times 10^{-5}$$).
9. **MICROSCOPE arithmetic.** $$\sqrt{2.3^2 + 1.5^2} = 2.746$$; $$10^{-3}/(2.7 \times 10^{-15}) = 3.70 \times 10^{11}$$; $$2.7 \times 10^{-15} \times 8.694 = 2.35 \times 10^{-14}$$ m/s$$^2$$; and $$\eta = 2(a_A - a_B)/(a_A + a_B)$$ for $$a_A = 1 + 10^{-15}$$, $$a_B = 1$$ equals $$1.0000 \times 10^{-15}$$ in exact fractions.

## What the sources support

This is this article's own reading, one statement per source.

1. Newton's *Principia*, Book III, Proposition VI, in the Motte translation (1729 edition on Wikisource), read as extracted text, the proposition and its corollaries through the fifth, supports the account of his pendulum comparison, the sensitivity he claims, the argument from Jupiter's satellites and the contrast with magnetism. The text is an OCR-style transcription with some archaic letter forms, and the quotations above were matched against it with that in mind. Newton's own formula for gravity in the form used above, with the constant $$G$$, was not read there; the $$G$$ notation is modern and the force law is used here as a working model.
2. Einstein's *Relativity: The Special and General Theory*, section 20, in the translation on Project Gutenberg, read in full, supports the chest argument, the quotations, the dependence on the equality of inertial and gravitational mass, the interpretation of the rope tension from two viewpoints, and the warning that Earth's field cannot be made to vanish in its entirety. It is a popular exposition, not Einstein's research paper; his 1907 and 1911 papers and his 1916 foundation paper were not read for this article.
3. The abstract of Touboul and colleagues, MICROSCOPE mission: final results, *Physical Review Letters* 129, 121102 (2022), read on arXiv and Europe PMC, supports the description of the experiment and the reported value. The abstract and opening paragraphs of Visser's companion paper in *Classical and Quantum Gravity* 39, 204009 (2022), read through arXiv, support the definition of the Eotvos parameter, the combined limit, the control with same-composition masses, the comparison with the Eot-Wash result and the statement of the weak equivalence principle. Beyond the abstracts and the opening of the second paper, neither paper was read; the method, the systematic-error analysis and the instrument are not described here.
4. The tidal terms, the orbit numbers, the light-crossing example and every check are this series' own and are labelled so above.

## Scope

All sources were read on 22 December 2026. Newton and Einstein were read in English translation. Every quotation from a source was checked against the extracted text; terms in scare quotes are not quotations. Not examined: the original Eotvos torsion-balance experiments, the Eot-Wash result, lunar laser ranging, free-fall tests with atoms, the history of how and when Einstein arrived at the equivalence principle, the definitions of the strong equivalence principle, and any test of the stronger form that covers light and clocks. The standard Earth values were not re-sourced. The calculations were run in code in the ways listed above.

The sources linked above are [Newton's Principia, Book III, Proposition VI](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1729)/Proposition_6:_Gravitation_towards_every_Planet), [Einstein's Relativity: The Special and General Theory, section 20](https://www.gutenberg.org/files/5001/old/5001-h/files/ch20.htm), [the MICROSCOPE final results in Physical Review Letters](https://arxiv.org/abs/2209.15487) and [the MICROSCOPE companion paper in Classical and Quantum Gravity](https://arxiv.org/abs/2209.15488).

Gravity pulls on every body in proportion to its inertia, so a falling cabin and everything in it move together, and inside it, locally, physics looks like special relativity with the gravity removed. What the cabin cannot remove is the tidal difference between neighbouring falling paths, which grows with the cabin's size and with time. Article 12 takes that leftover seriously: it is the starting point for treating gravity as the geometry of spacetime.
