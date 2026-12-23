---
title: "Relativity, Explained (19/20): What Is Relative, What Is Invariant?"
date: 2027-04-09 05:55:02 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, general-relativity, invariants, spacetime, proper-time, interval, reference-frames, einstein, minkowski, series]
math: true
description: "Relativity sorts every statement into three bins: what depends on the frame, what does not, and what depends on the path but not the frame. One round trip is worked out in three frames: the coordinate duration of the trip comes out as 10, 12.5 and 16.67 years, while the proper times along the two paths are 10 and 8 years in all three. One particle of mass 4 has energies 5, 4, 8.5 and 13/3 in four frames and the same E^2 - p^2 = 16 in each. Muons at a Lorentz factor of 29.33 are counted once, and the count is the same in the laboratory description (64.4 microseconds) and the muon description (2.2). Sources are Einstein 1905, Minkowski 1908, Einstein 1916 and the Max Planck Institute's Einstein Online, with the limits of the 'relative means subjective' misreading and the point where a global frame stops existing."
---

**Where this sits:** Part IV of IV - Evidence, interpretation and open questions. This is article 19 of 20 in *Relativity, Explained*. Article 18 asked how claims of the theory get tested. This article goes back to the structure of the theory and sorts what it says into what depends on the frame, what does not, and what depends on the path. Article 20 will take up the theory's limits.

![The four parts of the series as a row of boxes, with Part IV, Evidence, interpretation and open questions, highlighted, above a strip of twenty numbered cells with cell 19 highlighted.]({{ '/assets/pic/relativity-post-19-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part IV, highlighted, covers articles 17 to 20; this is article 19. The grouping is this series' own._

The word "relativity" invites a misreading: that everything is relative, that every observer is equally right about everything, that nothing is fixed. The theory says something close to the opposite. It separates statements that depend on a choice of frame from statements that do not, and the second group turns out to be where the physics lives. Four questions organise what follows. What does "relative" mean in the theory, as opposed to in everyday speech? Which quantities are invariant, and how can that be shown with numbers? Which invariants are properties of a pair of events and which of a whole path? And where is the claim "all descriptions are equally valid" true, and where is it false?

## The setting and its conditions

- **Inertial frames and special relativity, first.** A frame here means a system of coordinates plus a measuring protocol: rods, synchronised clocks, and light signals, as set up in articles 4 and 5. All calculations in the main sections are in flat spacetime with $$c = 1$$, times in years and distances in light-years, and each frame moves uniformly along $$x$$.
- **One worked example is reused.** It is the round trip of article 7: a twin A stays at rest in a frame K, a twin B leaves at time 0, travels at $$0.6\,c$$ to a star 3 light-years away, turns round at once and returns at the same speed. Three events are used: departure $$O = (0, 0)$$, turnaround $$T = (5, 3)$$ and return $$R = (10, 0)$$, written as (time, position) in K.
- **General relativity comes last.** The last sections take the statement into curved spacetime, where a global inertial frame no longer exists, and say only what the sources read support.
- **Sources read.** [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/) in the English translation on the Fourmilab site: the introduction and the statement of the two principles. [Minkowski's "Space and Time"](https://en.wikisource.org/wiki/Translation:Space_and_Time) (1908), in the English translation on Wikisource: the opening, the passages on the group of transformations, the cones, and the definition of proper time; the electrodynamic part was not read. [Einstein's 1916 paper](https://en.wikisource.org/wiki/The_Foundation_of_the_Generalised_Theory_of_Relativity) in an English translation on Wikisource: the postulate of relativity and its limits, the argument from space-time coincidences, and the statement about the line element. [Einstein Online's page on spacetime](https://www.einstein-online.info/en/spacetime/) (Max Planck Institute for Gravitational Physics): the whole page. The abstract of [Bailey et al. (1977)](https://www.nature.com/articles/268301a0) on muon lifetimes, as in article 18.
- **Not read.** The German originals. Any treatment of general covariance beyond Einstein's own statement of it, and the later literature on what general covariance does and does not mean.
- **Own calculations.** Every number labelled as computed here came from code and was checked a second way, as listed in the section on checking. The grouping of statements into three bins is this article's own organisation and not a quotation of any source.

## Two senses of "relative"

Einstein's 1905 paper opens with an asymmetry, and the asymmetry is exactly about description. A magnet and a conductor interact, and "the observable phenomenon here depends only on the relative motion of the conductor and the magnet". The customary account, he writes, nevertheless "draws a sharp distinction between the two cases": if the magnet moves, "there arises in the neighbourhood of the magnet an electric field", and if the conductor moves, "no electric field arises in the neighbourhood of the magnet", but an electromotive force acts in the conductor. The two descriptions differ in which fields exist and where. The measured current is the same.

That is the first sense of "relative": a quantity, or a split of one thing into parts, that depends on the frame used to describe it. The electric field is not an opinion. In each frame it has a definite value that any observer in that frame can measure, and the values in two frames are related by a rule. Relative here means "has a value that depends on the frame, by a lawful rule", not "depends on who is asked".

The second sense is the principle of relativity: the laws take the same form in every inertial frame. Einstein's 1905 formulation says "the same laws of electrodynamics and optics will be valid for all frames of reference for which the equations of mechanics hold good". Einstein's 1916 paper states the same principle for general use: if physical laws hold in their simplest form in one system of coordinates, "these laws would be also valid when referred to another system of co-ordinates K′ which is subjected to an uniform translational motion relative to K".

Put together, the two senses give the theory its shape. Descriptions of one situation differ between frames. The laws that connect those descriptions do not. Whatever can be computed from a description in a way that comes out the same in every frame is a statement about the situation, and not about the frame. That is the meaning of invariant used below. It is a statement about numbers that can be computed in any frame and compared; it does not depend on a choice of philosophy.

## What changes: one trip, three descriptions

Table 1 gives the same three events and the same two worldlines as coordinates in three inertial frames: K, a frame moving at $$0.6\,c$$ along the direction of B's outward leg, and a frame moving at $$0.8\,c$$ in the same direction. Coordinates in the moving frames come from the Lorentz transformation of article 8, $$t' = \gamma(t - ux)$$ and $$x' = \gamma(x - ut)$$, with $$\gamma = 1/\sqrt{1 - u^2}$$. All values are exact fractions.

| Frame | $$\gamma$$ | O (t', x') | T (t', x') | R (t', x') | Coordinate duration O to R | Speed of A | Speed of B outbound |
|---|---|---|---|---|---|---|---|
| K | 1 | (0, 0) | (5, 3) | (10, 0) | 10 | 0 | 3/5 |
| moving at 0.6 c | 5/4 | (0, 0) | (4, 0) | (25/2, -15/2) | 12.5 | -3/5 | 0 |
| moving at 0.8 c | 5/3 | (0, 0) | (13/3, -5/3) | (50/3, -40/3) | 16.67 | -4/5 | -5/13 |

Every coordinate, duration and speed in the table is frame-dependent, and the frames do not agree on any of them. The trip lasts 10 years in K, 12.5 in the second frame and 16.67 in the third. A is at rest in K, moves at $$-0.6\,c$$ in the second frame and at $$-0.8\,c$$ in the third. B's outbound leg is at rest in the second frame, and the same leg is moving backwards in the third. The position of the turnaround is 3 light-years from A in K, at the same place as A's start in the second frame, and so on. None of these values is wrong. Each is the answer to a question that was posed with a frame attached.

![Two spacetime diagrams of the same trip. Left, frame K: A's worldline is vertical from time 0 to 10, B's goes out to position 3 at time 5 and back. Right, the frame moving at 0.8 c: both worldlines slant to the left and are stretched upward, with the three events at times 0, 13/3 and 50/3. Proper-time labels of 10 for A and 4 and 4 for B's legs appear in both panels.]({{ '/assets/pic/relativity-post-19-worldlines.png' | relative_url }})
_Figure 1. The same three events and two worldlines in two frames. Positions and times differ between the panels; the proper-time labels on the worldlines do not. Own calculation._

## What does not change: the interval and the proper time

Article 9 introduced the interval between two events, $$s^2 = \Delta t^2 - \Delta x^2$$ with $$c = 1$$. Its value is the same in every inertial frame. A short derivation shows why, and can be skipped.

**Optional algebra.** Under the transformation with relative speed $$u$$,

$$\Delta t'^2 - \Delta x'^2 = \gamma^2\big[(\Delta t - u\,\Delta x)^2 - (\Delta x - u\,\Delta t)^2\big] = \gamma^2 (1 - u^2)(\Delta t^2 - \Delta x^2) = \Delta t^2 - \Delta x^2,$$

because $$\gamma^2 (1 - u^2) = 1$$. The cross terms $$\mp 2u\,\Delta t\,\Delta x$$ cancel. In plain words, $$\Delta t$$ and $$\Delta x$$ trade off against one another in exactly the way that keeps the difference of their squares fixed. For the ordinary $$x$$-$$y$$ plane the same job is done by the sum of squares and a rotation, and the analogy is useful and limited, as the section on analogies explains.

Minkowski's 1908 lecture is the source of this way of looking at it. Its famous opening says that "space for itself, and time for itself shall completely reduce to a mere shadow, and only some sort of union of the two shall preserve independence". What is preserved is the interval, and the structure built from it.

Table 2 applies the interval to the five events of article 9, measured from O, in K and in two other frames. The two other frames move at $$0.6\,c$$ and $$-0.8\,c$$ along $$x$$. Table 2 lists the interval in each and the sign of the time coordinate, which says whether the event is later than O (+), simultaneous with it (0), or earlier (-).

| Event | (t, x) in K | Interval in K, 0.6 c, -0.8 c | Kind | Sign of time in K, 0.6 c, -0.8 c |
|---|---|---|---|---|
| A | (5, 3) | 16, 16, 16 | timelike | +, +, + |
| B | (1, 3) | -8, -8, -8 | spacelike | +, -, + |
| C | (5, 5) | 0, 0, 0 | lightlike | +, +, + |
| D | (-5, -3) | 16, 16, 16 | timelike | -, -, - |
| E | (3, 5) | -16, -16, -16 | spacelike | +, 0, + |

Reading across the rows: the interval is the same in all three frames for every event. The kind of separation follows from the interval's sign and therefore also does not change. The order in time of O and each event changes for the two spacelike events, B and E: B is later than O in K, earlier in the second frame and later again in the third, and E is simultaneous with O in the second frame. It does not change for any timelike or lightlike pair. That is the content of the causal ordering of article 9, and Einstein Online states the same thing in its own words: observers in different frames "agree only about what events there are, not about where or when these events take place", and spacetime "does retain what physicists call a causal structure". The page sums it up with the line "Spacetime is absolute, space and time are not."

Sentences such as "O comes before B" and "B and O are simultaneous" are therefore frame-dependent when the separation is spacelike, and sentences such as "A comes after O" and "A is within O's future light cone" are invariant.

## Invariant, but about a path: proper time

Proper time is the interval applied along a worldline. For a path made of straight segments it is the sum, over segments, of $$\sqrt{\Delta t^2 - \Delta x^2}$$, and it is what a clock carried along the path records. Minkowski defines it in his lecture, building on a substance at a world point that "can always be conceived to be at rest, if time and space are interpreted suitably". Article 7 computed it for the trip: 10 years for A and 8 years for B.

Table 3 recomputes it in the three frames of Table 1 from the transformed coordinates, segment by segment, using only that frame's coordinate differences.

| Frame | Coordinate duration O to R | Proper time of A, O to R | B outbound, O to T | B return, T to R | Proper time of B |
|---|---|---|---|---|---|
| K | 10 | 10 | 4 | 4 | 8 |
| moving at 0.6 c | 12.5 | 10 | 4 | 4 | 8 |
| moving at 0.8 c | 16.67 | 10 | 4 | 4 | 8 |

The coordinate durations in the second column move around, and the proper times do not. The proper time is not a property of the two events O and R alone: A's path and B's path connect the same two events and give 10 and 8. It is a property of the path, and every frame agrees on its value for each path. This is the precise form of the answer to the twin paradox in article 7. The "paradox" comes from treating each twin's coordinate time as the twin's age. It is not: each twin's age is the proper time along their own worldline, and the two worldlines are not equivalent, because one of them has a corner in every frame.

**Why the shorter path is the longer interval.** With the minus sign in the interval, a straight segment between two events has the largest proper time of all paths between them, and any detour has less. In the ordinary plane the straight line is the shortest. In spacetime the straight line is the longest. Table 3 shows one case: A's straight path gives 10 and B's two-segment path gives 8.

![A three-column chart. Frame-dependent: coordinate time between events, distance between events, simultaneity, time order of a spacelike pair, velocity, energy and momentum, length of a moving rod. Invariant: interval, kind of pair, time order of a timelike pair, speed of light, rest mass, that two things met, the form of the laws. Path-dependent invariant: proper time along one worldline, with A at 10 years and B at 8 years as the example.]({{ '/assets/pic/relativity-post-19-sorting.png' | relative_url }})
_Figure 2. Three bins for statements of the theory in inertial frames. The grouping is this article's own._

Figure 2 collects what the examples show. One entry deserves a note: "the speed of light in vacuum" is in the invariant bin because it is one of the two principles of 1905. In Einstein's statement of them, light "is always propagated in empty space with a definite velocity c which is independent of the state of motion of the emitting body". Article 4 treats the principle and its limits. Another entry, "the form of the laws", is the principle of relativity of the previous section.

## Mass, energy and momentum

Energy and momentum are frame-dependent, and the combination from article 10, $$E^2 - p^2$$ with $$c = 1$$, is not. Take a particle of mass 4 (in arbitrary units) with energy 5 and momentum 3 in K. The pair $$(E, p)$$ transforms like $$(t, x)$$, so a frame moving at $$u$$ along $$x$$ sees $$E' = \gamma(E - u p)$$ and $$p' = \gamma(p - u E)$$. Table 4 gives four frames.

| Frame | Energy E | Momentum p | Velocity p/E | $$E^2 - p^2$$ |
|---|---|---|---|---|
| K | 5 | 3 | 3/5 | 16 |
| moving at 0.6 c | 4 | 0 | 0 | 16 |
| moving at -0.6 c | 17/2 | 15/2 | 15/17 | 16 |
| moving at 0.8 c | 13/3 | -5/3 | -5/13 | 16 |

The particle's energy is 5, 4, 8.5 or 13/3 depending on the frame, and its velocity is 3/5, 0, 15/17 or -5/13 of $$c$$. Its mass, the square root of the invariant 16, is 4 in all of them. In the second row the frame is the particle's own rest frame, where the momentum vanishes and the energy equals the mass. The relation is the same one as the interval, with energy in the role of time and momentum in the role of position, which is why Figure 3 puts all four frames on a single curve.

![A graph of energy against momentum with a hyperbola E squared minus p squared equals 16 and four labelled points on it, one for each frame in Table 4, and dashed lines E equals plus and minus p for comparison.]({{ '/assets/pic/relativity-post-19-massshell.png' | relative_url }})
_Figure 3. One particle of mass 4 seen from four frames. Each frame sets a different point on the same hyperbola. Own illustration._

## Two descriptions of one count: the muon storage ring

Article 18 described muons circling a storage ring at $$\gamma = 29.33$$, with a measured lifetime in the laboratory of 64.4 microseconds and a proper lifetime of 2.1948 microseconds, as the abstract of Bailey et al. gives them. The numbers are an example of the three bins at work, using the abstract's values.

After 64.4 microseconds in the laboratory, the muon's own clock, the proper time along its worldline, has advanced by $$64.4 / 29.33 = 2.196$$ microseconds. The laboratory says: 64.4 microseconds of laboratory time have passed, and the lifetime in this frame is $$29.33 \times 2.1948 = 64.37$$ microseconds, so the fraction left is $$e^{-64.4/64.37} = 0.368$$. The description from the muon's side says: 2.196 microseconds of proper time have passed, and the proper lifetime is 2.1948, so the fraction left is $$e^{-2.196/2.1948} = 0.368$$. The elapsed times differ by a factor of 29.33. The fraction does not. It is the same number because it is a statement about a count of decays, and a count is something a detector records at a place, not something that depends on a frame. The muon in this comparison goes round a circle, so its own frame is not inertial. The calculation uses the proper time along its path, which is the assumption that the 2 parts in 1000 agreement reported in the abstract tests, at that precision and no further.

## Coincidences: why a count is invariant

The reason a count is frame-independent is stated most sharply in Einstein's 1916 paper, in the argument about space-time coincidences. "All our well-substantiated space-time propositions amount to the determination of space-time coincidences": that two things met, that a pointer reached a mark, that a signal arrived as a clock read a given value. Coordinates are a means of describing those coincidences, and the paper says that "the introduction of a system of co-ordinates serves no other purpose than an easy description of totality of such coincidences". If a coincidence happens in one description it happens in every other. The click of the detector is among the invariants of Figure 2 for that reason, and the same holds for the pair of events at the start and end of a clock's tick count.

The 1916 paper draws a strong consequence for general relativity: the laws "must be so constituted that they should remain valid for any system of co-ordinates moving in any manner". That is general covariance, which Einstein says takes away "the last remnants of physical objectivity from space and time". The sentence is easy to misread. It does not say that nothing is objective. It says that coordinates and the space and time they label are no longer, by themselves, the objective part, and that the coincidences, and quantities built from them, are. In the same paper, the line element $$ds^2$$ of two neighbouring point-events is "a definite magnitude" that "can be got by measurements with rods and clocks", which is the general-relativistic version of the interval of the previous sections.

## What changes in curved spacetime

The sorting survives, with two changes that matter. First, the interval and proper time remain well-defined for events near each other and for paths through spacetime, in each local patch. The proper time along a worldline is still what a clock on it records. Second, the frames of the earlier sections are inertial frames extending over all of spacetime, and in a curved spacetime they do not exist in general. Einstein's 1916 paper says plainly that the equivalence of K and K′ "does not extend to the case of non-uniform motion of K′ relative to K", and the general theory is the extension that handles it. Statements such as "the speed of that distant galaxy relative to the Earth", which depend on comparing a velocity at one place with a velocity at another, therefore lose the unambiguous meaning they had in flat spacetime. This article does not develop that point from a source, and article 20 returns to the limits of what is established.

## Not all descriptions are equally valid

The proposal that every observer is equally right is true in one sense and false in three others.

1. **True: every inertial frame is an equally good place to state the laws.** The principle of relativity says so, and Einstein's 1905 and 1916 statements are quoted above. No inertial frame is the rest frame of the universe. In the 1905 introduction's wording, phenomena "possess no properties corresponding to the idea of absolute rest".
2. **False: a statement without its frame is incomplete.** "B's clock runs slow" has no truth value until the frame, the clocks and the protocol are named. "B's clock runs slow in K, as read by K's synchronised clocks" does. Article 5 showed that A can say the same of B's clock in B's frame without contradiction, because the two statements concern different frames and different pairs of events.
3. **False: statements about invariants have one right answer.** Table 3 gives each twin's proper time on return, 10 years for A and 8 for B, and the answer does not depend on whom you ask. A claim that the trip is symmetric between A and B is a claim about the two worldlines, and it is false in every frame, because one worldline has a corner and the other does not.
4. **False: non-inertial frames are not equally good for stating laws.** Einstein's 1916 paper marks the limit: the equivalence of K and K′ holds when K′ moves uniformly and "does not extend to the case of non-uniform motion". Laws take their simplest form in an inertial frame, and in an accelerated frame extra terms appear. Which descriptions are acceptable in general relativity, and in what sense, is what the covariance principle of the previous sections is about.

So "relative" does not mean "subjective" or "equally valid for any claim". It means "has a value that depends on the frame, by a lawful rule". The frame-dependent quantities are real in the sense that every observer in a given frame measures the same value. They are not what the theory treats as the facts of the situation.

## Where the analogies stop

Two analogies carry the idea, and both fail in the same few places.

- **Rotation of axes.** A rod of length 5 at an angle has an $$x$$-length and a $$y$$-length that change when the axes turn, and its length, $$\sqrt{x^2 + y^2}$$, does not. This is the same story as the interval. The analogy breaks at the minus sign. In the plane the length is zero only for a point, and all lengths are positive. In spacetime the interval is zero for two different events joined by a light ray, and it is negative for spacelike pairs. Spacetime also has a sharp split into timelike, lightlike and spacelike, and rotation in the plane has none. A change of frame never turns a timelike separation into a spacelike one, so no choice of frame makes the order of A and O reverse.
- **Shadows.** Minkowski's "shadow" fits: a three-dimensional object casts different two-dimensional shadows on different walls, and the object is what stays fixed. The analogy fails if taken as an argument that the shadows are false or that the object is more real. A frame's coordinates are measured values, not artefacts of a projection, and the object here, a worldline in spacetime, is accessible only through such measurements.

## How the numbers were checked

- **Tables 1 to 3.** An exact-fraction script transformed the three events with the Lorentz transformation at $$u = 0$$, $$3/5$$ and $$4/5$$ and took the interval of each segment with an exact square root, which asserts that every result is a perfect square. It gave the coordinates, the durations of 10, 25/2 and 50/3 years, and proper times of 10, and 4 plus 4, in every frame. A second script used a different route, rapidity with 40-digit arithmetic, over those frames and two more, $$u = -0.5$$ and $$0.9$$. Its coordinate durations were 10, 12.5, 16.667, 11.547 and 22.942, and its proper times were 10 for A and 8 for B in all five.
- **Table 2.** The same exact-fraction script, run on the five events of article 9, gave the intervals 16, -8, 0, 16 and -16 in each of three frames and the signs of the time coordinate shown. It also matches the table in article 9 for K and for the frame at $$0.6\,c$$.
- **Table 4.** The exact-fraction script transformed $$(E, p) = (5, 3)$$ at $$u = 3/5$$, $$-3/5$$ and $$4/5$$ and checked $$E^2 - p^2 = 16$$ each time. The 40-digit script confirmed the mass 4.0 at those three speeds and at 0.99, where the energy is 14.39.
- **Muons.** The 40-digit script gave $$\gamma \tau_0 = 64.373$$ microseconds, a laboratory survival fraction of 0.36773 after 64.4 microseconds, a proper elapsed time of 2.1957 microseconds and the same survival fraction in the muon description.
- **Figures.** Figures 1 to 3 and the stage diagram were drawn from those numbers, and each was inspected for overlapping text and for labels sitting on the lines they describe.
- **Quotations.** Every quotation was checked as a string against the text of its source, after normalising whitespace, hyphenation and typographic quotes.

The scripts and their output are kept with the series working files.

## What the sources support

- **Einstein 1905.** Supports the magnet and conductor asymmetry, the two principles in the words quoted, and the statement about absolute rest. It does not itself use the word invariant for the interval.
- **Minkowski 1908.** Supports the "shadow" and "union" sentence and the proper-time definition quoted. The statement that the interval is preserved under the transformations is the content of the lecture's group of transformations and is also derived from the Lorentz transformation in the optional algebra above.
- **Einstein 1916.** Supports the statement of the special relativity postulate, the limit to uniform motion, the coincidence argument, the covariance requirement, the "last remnants" sentence and the line-element statement.
- **Einstein Online.** Supports the description of agreement on events and disagreement on place and time, the causal structure, and the sentence that spacetime is absolute.
- **Bailey et al. abstract.** Supports $$\gamma = 29.33$$, the measured lifetimes and the proper lifetime.
- **Not supported by these sources.** The three-bin grouping, the choice of the example numbers, the reading of the muon count as a statement about coincidences, the remark that velocity comparison at a distance loses meaning in curved spacetime, and the four ways in which the claim of equal validity is true or false are this article's own reasoning and are marked where they appear.

## Scope

This article covers the sorting of statements in special relativity into frame-dependent, invariant and path-dependent, with one worked trip and one particle, and a short account of how the same sorting is stated in general relativity in Einstein's 1916 paper. It does not treat electromagnetic field invariants, tensors, the different formulations of general covariance, the debate over whether coordinates have physical meaning, or interpretations of what is "real" in spacetime. It does not claim that any one statement of the theory settles those questions, and it does not rank frames or descriptions beyond the cases stated.

## Sources

- Einstein, A. (1905). [On the Electrodynamics of Moving Bodies](https://www.fourmilab.ch/etexts/einstein/specrel/www/), Annalen der Physik 17, 891, English translation (Fourmilab edition).
- Minkowski, H. (1908). [Space and Time](https://en.wikisource.org/wiki/Translation:Space_and_Time), lecture delivered at Cologne, 21 September 1908; English translation on Wikisource.
- Einstein, A. (1916). [The Foundation of the Generalised Theory of Relativity](https://en.wikisource.org/wiki/The_Foundation_of_the_Generalised_Theory_of_Relativity), Annalen der Physik 49, 769, English translation on Wikisource ([original](https://doi.org/10.1002/andp.19163540702)).
- Max Planck Institute for Gravitational Physics. [Spacetime](https://www.einstein-online.info/en/spacetime/), Einstein Online.
- Bailey, J. et al. (1977). [Measurements of relativistic time dilation for positive and negative muons in a circular orbit](https://www.nature.com/articles/268301a0), Nature 268, 301 (abstract read).
