---
title: "Relativity, Explained (4/20): Einstein's Two Principles"
date: 2027-04-04 05:55:02 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, principle-of-relativity, speed-of-light, einstein, inertial-frames, series]
math: true
description: "What Einstein's principle of relativity and his light-speed principle each say, in his own words, which frames and conditions they apply to, why they look incompatible under the old rule for adding velocities, which two classical assumptions have to go, and what is evidence, what is postulate and what is left open. Fourth of 20 articles."
---

**Where this sits:** Part I of IV - The problem. This is article 4 of 20 in *Relativity, Explained*. Article 1 set out why Newtonian space and time, Galileo's relativity of motion and Maxwell's electromagnetism do not fit together, article 2 looked at what a measurement of the speed of light consists of, and article 3 showed that dating a distant event needs a synchronization rule, with different answers in different frames. This article states the two principles that those problems point to, says exactly what each one claims, shows why they appear to contradict each other, and marks which classical assumptions have to be given up for them to coexist. It closes Part I. Article 5 starts Part II with the first consequence, the behavior of moving clocks.

![The four parts of the series as a row of boxes, with Part I, The problem, highlighted, above a strip of twenty numbered cells with cell 4 highlighted.]({{ '/assets/pic/relativity-post-4-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part I, highlighted, covers articles 1 to 4; this is article 4. The grouping is this series' own._

Two sentences carry most of special relativity. One says that no inertial frame is special. The other says that light in vacuum has one speed. Each sounds modest, and each has a long record behind it. The trouble is that, combined with the rule for adding velocities that everyone had used since Galileo, they give opposite answers about the same light ray. This article follows that trouble to its source, because the resolution is not an extra assumption added to the principles: it is the discovery that the old addition rule rested on two assumptions nobody had stated.

It uses two texts that were actually read: the opening and section 2 of Einstein's 1905 paper "On the Electrodynamics of Moving Bodies", in the English translation on Fourmilab, and chapters IV to VII, XI and XIII of his 1916 book *Relativity: The Special and General Theory*, in Robert Lawson's authorised translation. The Scope section states what was read from each.

## Inertial frames: where the principles apply

Both principles are stated for a special class of reference frames, so that class comes first. Einstein's book defines it through the law of inertia: "A body removed sufficiently far from other bodies continues in a state of rest or of uniform motion in a straight line." A system of coordinates in which that law holds is what he calls a Galileian system of coordinates, and modern texts call an inertial frame. The book gives a test: a coordinate system attached rigidly to the Earth is not one, because relative to it every fixed star "describes a circle of immense radius in the course of an astronomical day", which is opposed to the law of inertia.

The book then adds that if one such system $$K$$ exists, then every system $$K'$$ in uniform translation relative to it, that is, moving at constant velocity and not rotating, is also one. A railway carriage moving at constant velocity along a straight track and an embankment are the standing example, and this series uses it. The qualifications matter because they are part of what the principles claim: uniform velocity, no rotation, and a stated measuring procedure for lengths and times, with rods at rest in the frame and clocks synchronized by the rule from article 3.

## Principle 1: the principle of relativity

In 1905 Einstein states the two principles in section 2:

> The laws by which the states of physical systems undergo change are not affected, whether these changes of state be referred to the one or the other of two systems of co-ordinates in uniform translatory motion.

The 1916 book words it more plainly: "If, relative to K, K' is a uniformly moving co-ordinate system devoid of rotation, then natural phenomena run their course with respect to K' according to exactly the same general laws as with respect to K."

Read what is claimed and what is not. The claim is about laws: the form of the laws is the same in all inertial frames. It is not a claim that every quantity has the same value in every frame. A ball's velocity is different on the track and in the carriage, as the book's example of a raven seen from the embankment and from the carriage shows: different velocity and direction, yet still uniform motion in a straight line. The laws are the same; the values of the quantities they relate depend on the frame.

For mechanics this was already established. Article 1 described Galileo's observation that motion at constant velocity cannot be detected from inside; the book points out the same: classical mechanics supplies "the actual motions of the heavenly bodies with a delicacy of detail little short of wonderful", so the principle must apply with great accuracy there. The step Einstein takes is to extend it to all natural phenomena, electromagnetism and optics included.

### Why extend it? Einstein's stated reasons

The 1905 paper opens with an asymmetry in the then-usual treatment of electrodynamics. A magnet and a conductor in relative motion: "The observable phenomenon here depends only on the relative motion of the conductor and the magnet", yet the customary description of the two cases, magnet moving or conductor moving, differs. If the magnet moves, there is an electric field with a certain energy in its neighbourhood; if the conductor moves, no such field arises, though an electromotive force appears in the conductor "to which in itself there is no corresponding energy". The currents come out the same in both cases. Together with "the unsuccessful attempts to discover any motion of the earth relatively to the 'light medium'", which article 1 described, he draws the suggestion that

> the phenomena of electrodynamics as well as of mechanics possess no properties corresponding to the idea of absolute rest.

The book gives two more arguments. First, classical mechanics is accurate, so a principle that holds so well in one domain and fails in another would be, in the book's words, "a priori not very probable". Second, if the principle were false, there would be a preferred inertial frame, and physical laws would depend on how a system moves with respect to it. The book's illustration: the note of an organ pipe "placed with its axis parallel to the direction of travel would be different from that emitted if the axis of the pipe were placed perpendicular to this direction". The Earth moves around the Sun at about 30 kilometres per second, so the direction of its velocity changes through the year, and it could not stay at rest relative to a preferred frame all year. The book's conclusion: "the most careful observations have never revealed such anisotropic properties in terrestrial physical space", which it calls a very powerful argument for the principle.

Two figures set the scale of that argument. The Earth's orbital speed of 30 km/s is $$v/c = 1.00\times10^{-4}$$, and the quantity that enters the Michelson-Morley analysis in article 1 is of order $$(v/c)^2 = 1.00\times10^{-8}$$. Both were computed here. They say how small the effect being looked for was, not how well the principle has been tested since; the book's argument is the 1916 state of the evidence, and article 18 returns to later tests.

## Principle 2: the speed of light

The 1905 paper states the second principle in the same section:

> Any ray of light moves in the "stationary" system of co-ordinates with the determined velocity c, whether the ray be emitted by a stationary or by a moving body.

In the introduction it says it more briefly: light "is always propagated in empty space with a definite velocity c which is independent of the state of motion of the emitting body". Note what is built into the sentence.

1. **Vacuum.** It is a statement about light in empty space. Light in glass or water has other speeds, and article 2 stated the same condition.
2. **A speed, measured in a frame, with a stated procedure.** It is the speed of the ray in the "stationary" system, defined by the time rule of section 1 of the paper, which is the synchronization rule from article 3. "Constant" therefore means: with clocks set by that rule, light covers distance over time at $$c$$.
3. **Independent of the source's motion.** The ray's speed does not depend on whether the emitting body moves.
4. **The statement is made for one frame, and principle 1 carries it to the others.** The 1905 wording refers to one coordinate system. The version often quoted, that every inertial observer measures $$c$$, follows by applying principle 1 to the law of light propagation, as the book does in chapter VII: the law of the transmission of light in vacuum must, "according to the principle of relativity", be the same for the railway carriage as reference-body as when the rails are the body of reference.

For the evidence behind 3, the book attributes to the astronomer De Sitter the finding from observations of double stars that the speed of light cannot depend on the motion of the emitting body, and mentions that the speed is the same for all colours. These are the book's statements; the original observational papers were not read for this article, and article 2 examined a 1964 laboratory test of source independence directly.

The two principles do different jobs. Principle 1 is a symmetry statement about all of physics. Principle 2 is a specific statement about one physical law. Einstein describes the second as "only apparently irreconcilable" with the first, and the next section shows why it looks that way.

## The apparent conflict

The book sets out the difficulty in chapters VI and VII. Chapter VI recalls the classical rule: a carriage moves at $$v$$ relative to the embankment, a man walks along it at $$w$$ relative to the carriage, so his velocity relative to the embankment is $$W = v + w$$. The book flags that "we shall see later" that this cannot be maintained, but for the time being it is assumed.

Chapter VII applies it to light. Send a ray along the embankment: its velocity relative to the embankment is $$c$$. A carriage moves in the same direction at $$v$$. The ray plays the part of the man walking: its velocity relative to the embankment is $$c$$, so relative to the carriage it should be $$w = c - v$$. That is slower than $$c$$. But principle 1 says the law of light propagation must be the same for the carriage as for the embankment. The book's summary:

> In view of this dilemma there appears to be nothing else for it than to abandon either the principle of relativity or the simple law of the propagation of light in vacuo.

### Worked example: a ray crossing a carriage

Choose numbers, flagged as illustrative: a carriage 100 m long, at rest in its own frame, moving at $$v = 0.5\,c$$ relative to the embankment, and a light pulse travelling from its rear to its front. Under the simple addition rule, the pulse moves at $$c - v = 0.5\,c$$ relative to the carriage, so it takes $$100\ \mathrm{m}/(0.5\,c) = 667.128$$ ns to cross. Under principle 2 applied in the carriage, the pulse moves at $$c$$ and takes $$100\ \mathrm{m}/c = 333.564$$ ns. These differ by a factor of two. Two clocks at the ends of the carriage, with the carriage observers' own synchronization from article 3, would record one or the other. They cannot both be right, so something in the first calculation is not true.

![Left: a light ray at speed c in the embankment frame and a carriage moving at v, below it two carriage-frame views, one with light at c minus v if velocities simply add and one with light at c as the two principles require. Right: speed in the embankment frame against carriage speed v for something moving at 0.6 c or at c in the carriage, with dashed lines for simple addition and solid lines for relativistic addition.]({{ '/assets/pic/relativity-post-4-conflict.png' | relative_url }})
_Left: the conflict as a picture. Right: the two addition rules compared, from the formulas in the optional algebra below. Both panels are this series' own._

## What has to give

Chapter XI identifies the culprit. The apparent incompatibility, it says, "has been derived by means of a consideration which borrowed two unjustifiable hypotheses from classical mechanics":

> (1) The time-interval (time) between two events is independent of the condition of motion of the body of reference.
>
> (2) The space-interval (distance) between two points of a rigid body is independent of the condition of motion of the body of reference.

and "If we drop these hypotheses, then the dilemma of Section VII disappears, because the theorem of the addition of velocities derived in Section VI becomes invalid." This is the logical hinge of the series. The principles do not contradict each other; the addition rule contradicts them, and the addition rule depended on a tacit claim that a time interval and a length have the same value in every frame.

Article 3 already contained the first cracks in the first hypothesis: with the synchronization rule fixed, two events simultaneous in one frame are not simultaneous in a frame moving relative to it. Both principles are used there as inputs.

### Where $$c - v$$ does appear, and why that is not a contradiction

The expression $$c - v$$ is not wrong in itself. It is the rate at which a light ray gains on something moving away from it, as measured in a single frame. Einstein's section 2 uses it on purpose. Take a rod of length $$r_{AB}$$, as measured in the stationary system, moving along the $$x$$ axis at speed $$v$$, with clocks at its ends A and B. A ray leaves A, is reflected at B and returns to A. In the stationary system, where principle 2 says the ray moves at $$c$$, the paper gives

$$t_B - t_A = \frac{r_{AB}}{c - v}, \qquad t'_A - t_B = \frac{r_{AB}}{c + v}.$$

The outward leg is long because B is moving away, and the return leg is short because A is moving toward the returning ray. These are times in the stationary frame's clocks, of a ray whose speed in that frame is $$c$$ both ways. It is the speed of the carriage's points relative to the ray, within one frame, that changes, not the speed of light.

With numbers: $$r_{AB} = 600$$ m and $$v = 0.6\,c$$ give an outward time of 5.0035 microseconds and a return time of 1.2509 microseconds, a difference of 3.7526 microseconds. These were computed directly, with exact fractions and with a step-by-step simulation of the moving end point, and the three agree. The legs are unequal, so observers moving with the rod, applying the synchronization rule of article 3, which needs the reflection to occur at the midpoint of the round trip as recorded by A's clock, would conclude that the clocks are not synchronous. That is the argument for the relativity of simultaneity in the previous article, now in its original form, and the conclusion is stated as the paper's own, since both principles go into it.

### Optional algebra: velocity addition that keeps $$c$$

The new rule for adding velocities comes from the Lorentz transformation, which article 8 derives. Here the result is used and then checked. If a carriage moves at $$v$$ relative to the embankment and something moves at $$w'$$ relative to the carriage, in the same direction, its speed relative to the embankment is

$$W = \frac{v + w'}{1 + v w'/c^2}.$$

The 1916 book states this in a displayed formula that was not read here (it is an image in the text used), so the formula is taken from the Lorentz transformation and verified numerically, not quoted. Two checks follow from it directly.

- **Light stays at $$c$$.** Put $$w' = c$$: then $$W = (v + c)/(1 + v/c) = c$$ for every $$v$$. A light ray, seen from the carriage at $$c$$, is seen from the embankment at $$c$$.
- **Everyday speeds reduce to simple addition.** The correction factor is $$v w'/c^2$$. For a train at 30 m/s and a walker at 1.5 m/s relative to it, the two rules differ by $$1.577\times10^{-14}$$ m/s on a total of 31.5 m/s. This is the fractional size $$5.0\times10^{-16}$$, computed with exact fractions because a floating-point difference at this size is dominated by rounding.

A case where it matters: the carriage moves at $$v = 0.6\,c$$ and someone in it moves forward at $$w' = 0.6\,c$$. Simple addition gives $$1.200\,c$$, faster than light. The relativistic rule gives $$1.2/1.36 = 0.88235\,c$$. This was checked by taking the worldline $$x' = w't'$$ in the carriage frame, transforming two of its events to the embankment frame with the Lorentz transformation and dividing the displacement by the time, which agrees to five places, and by exact fractions ($$15/17$$). Other pairs from the same check: $$0.5\,c$$ and $$0.5\,c$$ give $$0.8\,c$$, and $$0.9\,c$$ and $$0.9\,c$$ give $$0.99448\,c$$.

The same transformation also shows principle 2 holding in every frame: a ray $$x' = ct'$$ in the carriage frame maps to $$x = ct$$ in the embankment frame for any $$v$$, which was checked numerically for $$v/c = 0.1, 0.5$$ and $$0.99$$. Under the old Galilean transformation the same ray would map to $$x = (c + v)t$$.

### What experiment says about the two addition rules

Chapter XIII of the book appeals to an experiment on light in flowing liquid, by Fizeau, to discriminate between the simple rule and the relativistic one, and says the result favors the relativistic rule, with recent measurements by Zeeman agreeing with the relativistic formula "to within one per cent". This is the book's report. The formulas it uses for this are images in the text, and the original experiments were not read for this article, so the claim is attributed to the book and not checked at source. The book also notes that Lorentz had given a theory of this phenomenon before relativity, so the experiment does not by itself single out Einstein's route.

## What is postulate, what is evidence, what is derived

![A map of boxes. Two principle boxes on the left, relativity and light speed, with arrows into a box of other things needed (rods, clocks, a synchronization rule, dropping absolute time and length), then to a box of later articles, and a dashed arrow to a box of what the principles do not settle.]({{ '/assets/pic/relativity-post-4-assumptions.png' | relative_url }})
_What the two principles are and what surrounds them. The layout and wording are this series' own._

It helps to keep three statuses apart.

- **Postulates.** Principle 1 and principle 2 are the starting points. Einstein raises the first "to the status of a postulate" and introduces the second as another postulate. They are not derived in the paper.
- **Evidence for the postulates.** Principle 1 rests on the success of mechanics, the magnet-and-conductor asymmetry and the absence of detectable motion through a light medium; principle 2 on the observations the book cites and on the laboratory tests from article 2. This evidence is of different kinds: principle 1 is a broad symmetry that a failure of any single experiment could challenge, principle 2 is one law whose constant is now fixed by definition, as article 2 described.
- **Derived consequences.** Starting from the two postulates, the paper says "a simple and consistent theory of the electrodynamics of moving bodies based on Maxwell's theory for stationary bodies" can be reached, and that the theory is based "on the kinematics of the rigid body": rods, clocks and a procedure for comparing them. The consequences, moving clocks, lengths, the Lorentz transformation, spacetime structure, are the subject of articles 5 to 9. Those derivations use the synchronization rule as a definition, the rods and clocks as idealized instruments, and, tacitly, that space is the same everywhere and in every direction; that last assumption was not examined in the sources read here, and it is flagged instead of claimed.

The paper also says the ether becomes "superfluous": the theory "will not require an 'absolutely stationary space' provided with special properties". That is a statement about what the theory needs, not a proof that no ether exists, which would not be a meaningful claim without saying what an ether is supposed to do.

## What this does not mean

**It does not mean "everything is relative".** Principle 1 says the laws are the same in every inertial frame. That is a statement of what does not depend on the frame, and it is the reason the theory has any content. Which quantities are frame-independent is article 19's subject.

**It does not mean that light is a special object.** Principle 2 states a law about light in vacuum, within a specific measurement procedure. The reason that speed gets the central role is a result of later articles: it is the speed that appears in the transformation between frames, and Einstein says in section 4 of the paper that the velocity of light "plays the part, physically, of an infinitely great velocity". That is not an extra assumption added here; it is a consequence, and it is not shown in this article.

**It does not cover all frames.** The principles are stated for inertial frames, uniform translation without rotation. An accelerating or rotating frame is a different matter, and gravity changes the picture again: that is the subject of Part III, and the book itself calls this theory the special theory "to distinguish it from the extended theory".

**It does not say the two principles are the only possible starting point.** They are the 1905 axioms. Whether the structure can be derived from other assumptions was not examined in the sources read here, and this article makes no claim about it.

**It does not say experiments have proved each principle exactly.** The evidence above is the 1916 state of the case, with the 1964 test from article 2 as a later one. How well modern experiments constrain departures from each principle is for article 18; this article does not give numbers it has not read.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 introduction and section 2 support the statements of the two postulates in his own words, the motivating asymmetry and the null attempts, and the use of both principles together to show that clocks synchronous in the stationary system are not synchronous for observers moving with the rod.
2. The 1916 book, chapters IV to VII, supports the definition of inertial frames through the law of inertia, the reasons offered for the principle of relativity, and the statement of the apparent conflict with the light law.
3. The 1916 book, chapter XI, supports the identification of two classical hypotheses, about time intervals and about lengths, as the source of the conflict, and chapter XIII supports only the book's own report of the liquid-flow experiment.
4. The numbers in the worked examples are this series' own calculations from the stated formulas, run twice with independent methods.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, the introduction and section 2 as far as the derivation of the legs $$r_{AB}/(c-v)$$ and $$r_{AB}/(c+v)$$, and the passage on the velocity of light as an infinitely great velocity in section 4, in the English translation on Fourmilab, where the formulas appear in the extracted text as LaTeX alt-text; the German original and the remaining sections were not read for this article. For Einstein's book, chapters IV, V, VI, VII, XI and XIII, and the opening of chapter VIII, from the Project Gutenberg text of Lawson's authorised translation; in that text several displayed formulas, including the relativistic velocity-addition formula and the Fizeau formulas, are images that were not read, and the figure of chapter XIII was not examined. Michelson and Morley's paper, De Sitter's observations, Fizeau's and Zeeman's experiments, Lorentz's papers and any modern test of either principle were not read for this article; statements about them are attributed to the sources that were. The worked numbers were run in code, once directly and once with exact fractions, an explicit Lorentz transformation of events and a root-finding simulation of the moving rod.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/) and [Einstein's *Relativity: The Special and General Theory*](https://www.gutenberg.org/cache/epub/30155/pg30155-images.html).

Part I ends here with the problem stated in full: two principles, each well supported, and a classical rule for adding velocities that cannot survive both. Article 5 opens Part II and starts using the principles. It builds the simplest possible clock from a light pulse bouncing between two mirrors and asks what two observers in relative motion each say about how fast it runs.
