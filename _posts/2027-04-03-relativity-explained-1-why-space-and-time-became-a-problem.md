---
title: "Relativity, Explained (1/20): Why Space and Time Became a Problem"
date: 2027-04-03 05:55:02 +1300
categories: [Science, Physics]
tags: [relativity, special-relativity, speed-of-light, michelson-morley, maxwell, galileo, series]
math: true
description: "Why Newton's space and time, Galileo's relativity of motion and Maxwell's electromagnetism could not all be kept: the Galilean rule for adding speeds, what Maxwell's equations say about light, what the 1887 Michelson-Morley experiment measured, and the question Einstein's 1905 paper asked. First of 20 articles."
---

**Where this sits:** Part I of IV - The problem. This is article 1 of 20 in *Relativity, Explained*. Nothing comes before it, so this article supplies the starting position: what Newtonian physics said about motion, space and time, why that picture worked so well, and exactly where it ran into trouble with light. Article 2 then takes up the speed of light itself.

![The four parts of the series as a row of boxes, with Part I, The problem, highlighted, above a strip of twenty numbered cells with cell 1 highlighted.]({{ '/assets/pic/relativity-post-1-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part I, highlighted, covers articles 1 to 4; this is article 1. The grouping is this series' own._

Relativity is often introduced through its strange results: clocks that run slow, rods that shrink, a speed limit. Those results make little sense without the problem they answer, and the problem is not strange at all. It is a clash between three ideas that each had excellent evidence behind them by the 1880s: that motion is only ever motion relative to something, that light is a wave described by Maxwell's equations with one definite speed in them, and that the ordinary rule for adding speeds is correct. This article sets the three side by side, shows with arithmetic why they conflict, reads the experiment that tested one escape route, and ends with the question that the rest of the series answers.

It rests on five primary texts: Newton's definitions of space and time in the *Principia*, Galileo's description of the ship's cabin, Maxwell's 1865 paper on the electromagnetic field, the 1887 Michelson-Morley paper and the introduction and first two sections of Einstein's 1905 paper. What was read from each is listed at the end.

## A map of the series

Titles are the planned ones. Only this article is public so far, so the others are plain text; links are added in later articles once each target exists.

### Part I - The problem

1. Why Space and Time Became a Problem (this article)
2. The Speed of Light
3. What Does It Mean for Two Events to Be Simultaneous?
4. Einstein's Two Principles

### Part II - Special relativity

5. Why Moving Clocks Run Slow
6. Why Moving Objects Are Shorter
7. The Twin Paradox
8. The Lorentz Transformation
9. Spacetime, Light Cones and Causality
10. Mass, Energy and Momentum
{: start="5" }

### Part III - General relativity

11. Gravity and Falling
12. Gravity as Geometry
13. Why Gravity Changes Time
14. Einstein's Field Equations
15. What Is a Black Hole?
16. Gravitational Waves
{: start="11" }

### Part IV - Evidence, interpretation and open questions

17. Relativity in Everyday Technology
18. How We Test Relativity
19. What Is Relative, What Is Invariant?
20. The Limits of Relativity
{: start="17" }

## Newton: absolute space and time

Newton's *Principia* (1687) does something that later turns out to matter: before using the words time, space, place and motion, it separates two meanings of each. In the Scholium after the definitions, in an English translation (1846 edition), he writes:

> Absolute, true, and mathematical time, of itself, and from its own nature flows equably without regard to anything external

and, of space:

> Absolute space, in its own nature, without regard to anything external, remains always similar and immovable.

The other meaning, "relative" time and space, is what clocks and rulers actually give: "some sensible and external" measure of duration by means of motion, such as an hour or a day. The word "absolute" is doing real work here. It says there is one time that is the same for everyone and one space that is the same for everyone, whether or not anyone can measure them.

Newton's own illustration of why this matters is a ship. The same Scholium gives a worked example, and writing east as positive makes it easy to follow. The part of the earth where the ship is moves east at 10010 parts of velocity. The ship sails west at 10. A sailor walks east on the deck at 1. Newton's answer is that the sailor moves in absolute space at 10001 parts east, and relative to the earth at 9 parts west. Both numbers follow from adding speeds: 10010 - 10 + 1 = 10001, and -10 + 1 = -9. The arithmetic here is checked by running it; the point is the structure. Every claim of speed is relative to some body, and speeds in different frames are related by simple addition and subtraction.

Newton held that real, absolute rest exists: it is rest in "immovable space". Whether anything in physics can detect that space is a separate matter, and the next section is about the part of Newtonian physics that says nothing can, at least by mechanical experiments.

## Galileo: motion cannot be detected from inside

Galileo's *Dialogue Concerning the Two Chief World Systems* (1632) contains the classic statement that uniform motion is undetectable from inside a closed room. In an English translation, as quoted in an arXiv paper on Giordano Bruno and the principle of relativity, the character Salviati asks his listener to shut himself up in the main cabin below decks of a large ship with flies, butterflies, a bowl of fish and a dripping bottle, and to watch what happens with the ship at rest. Then:

> have the ship proceed with any speed you like, so long as the motion is uniform and not fluctuating this way and that. You will discover not the least change in all the effects named, nor could you tell from any of them whether the ship was moving or standing still.

Two conditions are built into the sentence. The motion is uniform, so a ship that lurches or turns does not qualify, and the observer is below decks. The passage gives the reason for the second: "the ship's motion is common to all the things contained in it, and to the air also." On deck in open air, which does not follow the ship, Salviati says more or less noticeable differences would be seen in some of the effects. In modern terms the cabin is an **inertial frame**, a frame in which a body with no forces acting on it keeps moving uniformly in a straight line, and all frames moving uniformly relative to it are inertial too. The statement that mechanics works the same way in each of them is the **principle of relativity** in its Galilean form.

What it says is about experiments inside the cabin. It does not say that nothing in the world distinguishes the ship from the harbour. A harbour watcher sees the ship moving; the sailor in the cabin does not feel it. Both descriptions are consistent because the rule that translates between them is simple.

![Two panels. The top panel shows a train moving at 30 metres per second past the ground with a ball thrown forward at 10 metres per second relative to the train, giving 40 metres per second relative to the ground. The bottom panel applies the same addition to a light pulse of speed c in the train frame and gives c plus 30 and c minus 30 for the ground frame, ending with the question of which frame Maxwell's c belongs to.]({{ '/assets/pic/relativity-post-1-galilean.png' | relative_url }})
_The Galilean rule for adding speeds, applied to a ball and then to light. The train speed and ball speed are chosen for easy arithmetic. The light panel shows what the rule would predict, not a measured result._

## The rule for changing frames

Take two inertial frames: the ground, with position $$x$$ and time $$t$$, and a train moving along the $$x$$ direction at constant speed $$v$$ relative to the ground, with position $$x'$$ measured from the train and time $$t'$$ on the train's clocks. The Galilean transformation is

$$x' = x - vt, \qquad t' = t.$$

The second equation is the statement of absolute time: the clock on the train and the clock on the ground read the same time for the same event. The first says a train-frame position is the ground position minus the distance the train has moved. These two equations carry the whole Newtonian view of how frames relate, and they assume, without saying it, that clocks and rulers are unaffected by motion.

Suppose something moves at speed $$u'$$ in the train frame, so that $$x' = u't$$. Then in the ground frame its position is

$$x = x' + vt = (u' + v)\,t,$$

so its ground-frame speed is $$u = u' + v$$. This is the ordinary rule for adding speeds. With a train at 30 m/s and a ball thrown forward at 10 m/s relative to the train, the ground frame sees 30 + 10 = 40 m/s. Thrown backward, it is 30 - 10 = 20 m/s. Both values come from running the formula in code, and they are what anyone with a radar gun at the track would expect.

Two further facts keep this rule comfortable. First, for a constant $$v$$, differentiating twice shows that a body's acceleration is the same in both frames, so a law like force = mass x acceleration looks identical in each, which is the Galilean principle at work. Second, nothing here requires the speeds to be small, but all the everyday evidence is for speeds that are small compared with light.

## Maxwell: a wave with a built-in speed

The nineteenth century added a new kind of physics that does not obviously share the Galilean symmetry. Maxwell's 1865 paper, *A dynamical theory of the electromagnetic field*, gathers the laws of electricity and magnetism into one set of equations, and in its introduction, section 20, reports what they do for a disturbance travelling through empty space. The paper says that the velocity of propagation is the quantity found from experiments on the ratio of electrostatic to electromagnetic units, and then:

> This velocity is so nearly that of light, that it seems we have strong reason to conclude that light itself (including radiant heat, and other radiations if any) is an electromagnetic disturbance in the form of waves propagated through the electromagnetic field according to electromagnetic laws.

In modern SI units, the speed of such a wave in vacuum is fixed by two measured constants of electricity and magnetism, the vacuum permittivity and permeability:

$$c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}}.$$

This is the modern form of Maxwell's result, and it can be checked against the constants NIST lists. With the NIST values read on 22 December 2026, $$\varepsilon_0 = 8.8541878188\times10^{-12}$$ F/m and $$\mu_0 = 1.25663706127\times10^{-6}$$ N/A$$^2$$, the formula gives 299,792,457.9998 m/s, which differs from the defined value of 299,792,458 m/s by about six parts in $$10^{13}$$, well inside the rounding of the constants as written. Two numbers measured by charging capacitors and passing currents through coils produce the speed of light.

That is the unification, and it also puts the problem on the table. The constants epsilon-zero and mu-zero appear in the equations once, with no mention of any observer, train or ground. The equations produce a single number $$c$$. Under the Galilean rule, a pulse that goes at $$c$$ relative to the train goes at $$c + 30$$ m/s relative to the ground if the train moves forward at 30 m/s, and $$c - 30$$ m/s the other way. So the question in the second panel above cannot be avoided: when Maxwell's equations name a speed, relative to what is it?

Maxwell's own paper says that the phenomena of light and heat give reason to believe in a "medium filling space and permeating bodies", and the natural reading in the 1880s was that light, like sound, is a wave in a medium. The medium was called the luminiferous ether. If light moves at $$c$$ relative to the ether, and the ether defines a state of absolute rest, then the Galilean rule is right and an observer moving through the ether should measure a different speed of light in different directions. This was a testable consequence, and the best-known test is the next section.

## Michelson and Morley: looking for the ether wind

The paper is *On the Relative Motion of the Earth and the Luminiferous Ether*, by Albert Michelson and Edward Morley, in the *American Journal of Science* of 1887. Its subject is the experimental trial of one of Fresnel's two hypotheses about the ether, that the ether is at rest except inside transparent media, so that the earth moves through it in its orbit. That hypothesis belongs to an explanation of the aberration of starlight, and the paper's first paragraphs concern that explanation.

The method compares the time light takes for a round trip along two perpendicular arms of equal length. Light is split at a partly reflecting glass into two beams, each beam goes out to a mirror and comes back, and the two are recombined so that they interfere. If the round-trip times are equal, the interference pattern is steady. If they differ by a fraction of the time one wave crest takes to pass, the bright and dark bands, the fringes, shift. Turning the whole apparatus by 90 degrees swaps the roles of the two arms and so reverses the sign of any difference, which doubles the shift to be looked for.

### Optional algebra: how big a shift?

Work in the frame where the ether is at rest, and let the apparatus move through it at speed $$v$$, with both arms of length $$L$$. Take the arm along the motion. Light going out must catch a mirror that is moving away, so it moves at $$c - v$$ relative to the apparatus, and coming back at $$c + v$$. The round trip takes

$$t_{\parallel} = \frac{L}{c - v} + \frac{L}{c + v} = \frac{2L}{c}\,\frac{1}{1 - v^2/c^2}.$$

For the arm across the motion, the light must travel along a slanted path to meet a mirror that has moved sideways during the trip. If one leg takes time $$t$$, the path is the hypotenuse of a triangle with sides $$L$$ and $$vt$$, so $$(ct)^2 = L^2 + (vt)^2$$ and $$t = L/\sqrt{c^2 - v^2}$$. The round trip, two legs, takes

$$t_{\perp} = \frac{2L}{c}\,\frac{1}{\sqrt{1 - v^2/c^2}}.$$

The two differ. For $$v$$ much smaller than $$c$$ the expansion is easy: $$t_\parallel \approx (2L/c)(1 + v^2/c^2)$$ and $$t_\perp \approx (2L/c)(1 + v^2/2c^2)$$. Multiplying the time difference by $$c$$ gives a path difference of about $$L\,v^2/c^2$$. Turning the apparatus doubles the change, so the expected shift, in fringes, is

$$N \approx \frac{2L}{\lambda}\,\frac{v^2}{c^2},$$

where $$\lambda$$ is the wavelength. The paper's numbers are an effective arm length of about eleven metres (reached by reflecting the light back and forth several times), which the authors state is $$2\times10^7$$ wavelengths of yellow light, so $$\lambda$$ is $$5.5\times10^{-7}$$ m, and the earth's orbital speed gives $$v^2/c^2$$ of about $$10^{-8}$$. Then

$$N \approx 2 \times (2 \times 10^7) \times 10^{-8} = 0.4.$$

The paper states the same figure: the expected displacement is 0.4 fringe. This article recomputed it two ways. Using the exact expressions above, with $$v = 30{,}000$$ m/s, $$L = 11$$ m and $$\lambda = 5.5\times10^{-7}$$ m, the shift is 0.4006 fringe. A second calculation, independent of those formulas, solved numerically for where the light actually is at each moment in the ether frame, with no small-speed expansion, and found 0.4006 again. With the orbital speed computed from one astronomical unit per year, about 29.8 km/s, the figure is 0.395. All are close to 0.4, so the paper's rounded estimate is sound.

![Left: the two round trips in the frame where the ether is at rest, an arm along the motion with out and back legs at speeds c minus v and c plus v and an arm across the motion with two slanted legs. Right: a bar chart of the expected fringe shift of 0.4 against the reported bounds of 0.02 and 0.01.]({{ '/assets/pic/relativity-post-1-michelson.png' | relative_url }})
_Left: the two round trips, drawn in the frame in which the ether would be at rest. Right: the expected shift from the paper's own numbers against the paper's reported bounds. The values come from the paper's text; the drawing is this series' own._

### What they reported

The apparatus was a stone slab about 1.5 metres square, floating on mercury so that it could be turned slowly without distortion, with mirrors at its corners. The authors turned it, read the fringe position at sixteen marks around the circle, and averaged six turns, in observations made near noon and near six in the evening on several days in July. The paper summarizes: "if there is any displacement due to the relative motion of the earth and the luminiferous ether, this cannot be much greater than 0.01 of the distance between the fringes." And, comparing with the expectation of 0.4: "The actual displacement was certainly less than the twentieth part of this, and probably less than the fortieth part." Since the shift grows as the square of the speed, they infer that the relative speed of the earth and the ether is "probably less than one sixth the earth's orbital velocity, and certainly less than one-fourth." The check on that inference is quick: the square root of 1/20 is 0.22, under a quarter, and the square root of 1/40 is 0.16, under a sixth.

## What the null result does and does not show

The result is about a particular effect: a fringe shift of order 0.4 was expected for a stationary ether and about a tenth of that or less was the stated upper bound, in apparatus on the earth's surface, on the days observed. Four points keep the claim at its actual size.

1. **It is a measurement of round trips.** Each arm's light goes out and comes back to the same place, and it is the two round trips that are compared. It says nothing directly about the speed of light in one direction. The distinction returns in article 3, since Einstein's own definition of simultaneity is built on round trips.
2. **The authors did not stop there.** The paper itself allows that the earth's motion through the ether could be cancelled at the time of the observations by the motion of the solar system, calls that unlikely, and says the experiment would be repeated at intervals of three months. Later, more precise versions of the test are for article 18, which covers how relativity has been tested.
3. **The conclusion the authors drew was narrow.** They say that if there is any relative motion between the earth and the ether it must be small, "quite small enough entirely to refute Fresnel's explanation of aberration". That is a statement about one hypothesis for how the ether sits relative to the earth, not a statement that light needs no medium or that its speed is the same for all observers.
4. **No effect was found, which is an observation, and what it means is theory.** The experiment excludes a large ether wind relative to the apparatus. Several explanations were then possible, and they are the subject of the next section.

## Three claims that cannot all stand

Put the pieces side by side. Each is a statement with strong support, and each has a precise scope.

- **A. The Galilean rule.** Positions and times in two inertial frames are related by $$x' = x - vt$$ and $$t' = t$$, so speeds add as $$u = u' + v$$. Tested for ordinary bodies at ordinary speeds.
- **B. The principle of relativity.** The laws of physics, including those of light and electromagnetism, are the same in every inertial frame, so no experiment inside a uniformly moving laboratory reveals its motion. Galileo stated it for mechanics.
- **C. A fixed speed for light.** Light in empty space moves at the same $$c$$ whatever the motion of the source, as the Maxwell equations with their one built-in speed suggest, and so in each frame.

Taken together they contradict each other. If C holds in the train frame and in the ground frame, then a light pulse has speed $$c$$ in both, but A says its speeds in the two frames differ by $$v$$. Something has to go, and each way out has a different cost:

- Drop B for electromagnetism and say light's speed is $$c$$ only in the frame of the ether. A and C survive, and the ether frame is a special frame. Michelson and Morley tried to find that frame's effect on light and reported that, for the earth's orbital motion, it was far smaller than expected.
- Drop the assumption that the speed of light is the same for all sources. Light would then travel at $$c$$ relative to its source, and A and B survive. Michelson and Morley's opening paragraph notes that the emission-theory explanation of aberration fails to account for the aberration seen with a water-filled telescope; article 2 covers what has been measured about light from moving sources.
- Drop A. Keep B and C, and ask what changes in the relations between frames. This is the path the series follows, and the rest of Part I builds up to it.

## Einstein's diagnosis

Einstein's 1905 paper, *On the Electrodynamics of Moving Bodies*, dated 30 June 1905, begins with a different complaint. Maxwell's electrodynamics, he writes, "as usually understood at the present time", when applied to moving bodies "leads to asymmetries which do not appear to be inherent in the phenomena." His example is a magnet and a conductor. What is observed depends only on their relative motion. Yet the customary description treats the case in which the magnet moves, where there is an electric field near the magnet, as different from the case in which the conductor moves, where there is only an electromotive force, even though the current produced is the same.

He then draws two conclusions. First, "unsuccessful attempts to discover any motion of the earth relatively to the 'light medium'" together with examples of this sort "suggest that the phenomena of electrodynamics as well as of mechanics possess no properties corresponding to the idea of absolute rest." The passage as read refers to the attempts in general and does not name Michelson and Morley. Second, he raises the principle of relativity to a postulate, adds the postulate that "light is always propagated in empty space with a definite velocity c which is independent of the state of motion of the emitting body", and observes that the two are "only apparently irreconcilable." Claims B and C, in other words, are adopted, and claim A is what has to be re-examined. The ether, he says, "will prove to be superfluous".

The route there does not start with fast motion. It starts with the word "time". In section 1, Einstein says a description of motion "has no physical meaning unless we are quite clear as to what we understand by 'time.'" Every judgment involving time is a judgment of simultaneous events, such as the hand of a watch pointing to 7 and a train arriving. That works for one place. For events at different places it requires a definition, and the point of section 2 is the result he reaches: "we cannot attach any absolute signification to the concept of simultaneity". Claim A had quietly assumed such an absolute time in $$t' = t$$. Articles 3 and 4 take this step by step.

## What this does not mean

**It does not mean that everything is relative.** Claim B says that the laws are the same in every inertial frame. The point of relativity theory is that some things are the same for all observers, such as the speed $$c$$ and, as later articles show, quantities built from space and time together, while things once thought the same for everyone, such as the time between two events, are not. The word "relativity" can suggest a philosophy of relativism; the theory is closer to the opposite, a search for what does not depend on the observer.

**The ether picture was not foolish.** Waves that need a medium were the natural model, and the analogy to sound is useful for seeing why the question "speed relative to what?" arises. It fails where it was tested: the predicted effect of moving through the medium was not found, within the limits of the apparatus, and the later parts of the series show what replaced the medium.

**The three claims are not equally well established.** Claim A is verified at everyday speeds and is an excellent approximation there. Whether it continues to hold at speeds close to $$c$$ is exactly what is in question, and the observations that answer it come in later articles.

## What the sources support

This section is this article's own reading, one statement per source.

1. Newton defines absolute time and space as the same for everyone and uses speed addition in his ship example, so the Galilean rule is part of his framework from the start.
2. Galileo's passage gives uniform motion and a shared medium of air as the conditions under which motion cannot be detected, which is the origin of the inertial-frame idea.
3. Maxwell's paper reports light as an electromagnetic wave whose speed is fixed by electromagnetic constants. It does not by itself say whether that speed is relative to a medium.
4. Michelson and Morley report a fringe shift far smaller than the 0.4 expected for a stationary ether. This is an observation about round-trip light travel in one apparatus.
5. Einstein's 1905 introduction turns the situation into two postulates and defers the revision of time to section 1 and 2.

## Scope

All sources were read on 22 December 2026. For Newton, the Scholium's definitions of time, space and motion, in the Wikisource transcription of an English translation (1846 edition), the part containing definitions I to IV and the ship example. For Galileo, the ship passage as quoted in the cited arXiv paper, not the whole *Dialogue*; the translator is not named in the extracted text, so none is named here. For Maxwell, the opening pages of the 1865 paper from the Royal Society's PDF, which include the introduction and its section 20; the derivation was not read. For Michelson and Morley, the whole paper including the tables and the supplement as transcribed on Wikisource, whose text was not compared with a scan of the journal. For Einstein, the introduction, sections 1 and 2, section 3 and the beginning of section 4 in the English translation on Fourmilab; the extraction did not render the formulae, so no equation in that paper was checked, and nothing after the start of section 4 was read. The constants come from [NIST's listing of fundamental constants](https://physics.nist.gov/cgi-bin/cuu/Value?ep0). The worked numbers, the exact and the independent calculation of the fringe shift, and the check of Newton's example are this article's own and were run in code.

The sources linked above are [Newton's Scholium](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Definitions), [Galileo's ship as quoted in an arXiv paper on Giordano Bruno and the principle of relativity](https://arxiv.org/html/1504.01604), [Maxwell's 1865 paper](https://royalsocietypublishing.org/doi/pdf/10.1098/rstl.1865.0008), [Michelson and Morley's 1887 paper](https://en.wikisource.org/wiki/On_the_Relative_Motion_of_the_Earth_and_the_Luminiferous_Ether), [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), and NIST's pages for [the vacuum permeability](https://physics.nist.gov/cgi-bin/cuu/Value?mu0) and [the speed of light](https://physics.nist.gov/cgi-bin/cuu/Value?c).

Article 2 asks the first of the questions this one leaves open: what the speed of light is, how it has been measured, and what a statement like "299,792,458 metres per second" means when the measurer and the source may be moving.
