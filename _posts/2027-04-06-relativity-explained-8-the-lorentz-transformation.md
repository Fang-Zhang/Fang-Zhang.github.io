---
title: "Relativity, Explained (8/20): The Lorentz Transformation"
date: 2027-04-06 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, lorentz-transformation, simultaneity, velocity-addition, einstein-1905, series]
math: true
description: "How the coordinates of one event in two inertial frames are related, derived from linearity, the principle of relativity and the constancy of light speed in a few steps, then used on concrete events: a table of exact worked examples, the recovery of time dilation, length contraction and the loss of simultaneity from one pair of equations, the invariant interval, velocity addition, and the exact sense in which Galilean physics is the low-speed limit. Eighth of 20 articles."
---

**Where this sits:** Part II of IV - Special relativity. This is article 8 of 20 in *Relativity, Explained*. Article 5 gave the slowing of a moving clock, article 6 the shortening of a moving rod, and article 7 put two clocks back together and compared the elapsed time along different paths. Each of those was obtained from its own thought experiment, and article 7 used a transformation between frames as a cross-check without deriving it. This article derives it: one pair of equations that turns the place and time of any event in one inertial frame into its place and time in another. The three earlier results then fall out of it as special cases, and the pair has a few consequences of its own, the invariant interval and the way velocities combine. Article 9 builds on the interval to describe light cones and causal order.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 8 highlighted.]({{ '/assets/pic/relativity-post-8-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 8. The grouping is this series' own._

Suppose two observers, each with a lattice of rods and synchronised clocks, want to compare notes. Both record the same event: a flash, a collision, a clock reading. Each gives it a place and a time. Before relativity the answer to how the two records are related was a one-line rule: positions differ by the distance the frames have drifted apart, and times are identical. That rule is the **Galilean transformation**, and it is what the first four articles showed to be incompatible with a light speed that is the same for both observers. The replacement is the **Lorentz transformation**. This article derives it from three ingredients, checks it on events with exact numbers, and says what it does and does not describe.

The source actually read is Einstein's 1905 paper in an English translation, sections 3 to 5 (the transformation, its physical meaning, and the composition of velocities) together with the passages of sections 6 and 7 that use the result. The Scope section gives the details. The derivation below is shorter than Einstein's and is this series' own; it relies on the same assumptions, which are listed explicitly.

## The setting and its conditions

Everything below holds under these conditions, called the standard configuration.

- Two **inertial frames**, S and S', each realised as a lattice of identical rods and clocks. Einstein's wording in section 3 is that each system is "provided with a rigid measuring-rod and a number of clocks", with the rods and clocks of the two systems "in all respects alike". The clocks within each frame are synchronised by the light-signal procedure of article 3.
- S' moves at constant velocity $$v$$ in the direction of increasing $$x$$ of S, with the $$x$$ axes along one line and the $$y$$ and $$z$$ axes parallel.
- The origins coincide at $$t = t' = 0$$.
- Light travels at $$c$$ in both frames (article 4), and the frames are related by the principle of relativity (article 4).
- Space and time are homogeneous: no place and no moment is special, which is why the relation between the two sets of coordinates is linear. Einstein's phrase: "the equations must be linear on account of the properties of homogeneity which we attribute to space and time".
- Gravity is ignored. The transformation describes flat spacetime, the setting of special relativity.

An **event** is a place and a time: one flash, one tick. Event coordinates are what the lattice of rods and clocks records, not what an eye or a camera sees. Light-travel delay is a separate matter, which article 3 separated out.

In this article, times are in years and distances in light-years, so $$c = 1$$ and light moves along $$x = t$$. The factor is $$\gamma = 1/\sqrt{1 - v^2/c^2}$$, as in article 5. The example speed is $$v = 0.6\,c$$, for which $$\gamma = 5/4$$ exactly. S' is therefore the frame of article 7's outbound traveller there called K1.

## Deriving the transformation

The derivation has five steps. The algebra is optional; the logic is that each step uses one of the assumptions above and nothing else.

**Step 1: the transformation is linear, and the moving origin fixes its form.** In the $$(t, x)$$ plane, a linear relation takes straight lines to straight lines, so a body that moves uniformly in S moves uniformly in S'. The origin of S' is the line $$x = vt$$ in S, and it is also the place where $$x' = 0$$. A linear function of $$x$$ and $$t$$ that vanishes exactly when $$x = vt$$ must be a multiple of $$x - vt$$:

$$x' = k\,(x - vt),$$

where $$k$$ is a number that can depend on $$v$$ and is not yet known. This is the Galilean shift $$x - vt$$ multiplied by an unknown stretching factor.

**Step 2: the reverse relation has the same form.** Seen from S', the origin of S moves at $$-v$$. The principle of relativity says the same derivation applies with the roles swapped, giving $$x = k'\,(x' + vt')$$. For the factor $$k'$$ to equal $$k$$, one more assumption is needed: turning the $$x$$ axes around, which swaps the sign of $$v$$, changes nothing about the factor. This is an isotropy assumption, and it is the same kind of symmetry argument Einstein makes in section 3 when he concludes that a rod's length measured across the motion "must depend only on the velocity and not on the direction and the sense of the motion". With it, $$k' = k$$ and

$$x = k\,(x' + vt').$$

**Step 3: one light flash fixes $$k$$.** Let a flash leave the common origin at $$t = t' = 0$$. In S it travels along $$x = ct$$ and in S' along $$x' = ct'$$, by the second principle. Put the first into the first relation of step 1:

$$ct' = x' = k\,(c - v)\,t \quad\Rightarrow\quad t' = k\left(1 - \tfrac{v}{c}\right)t.$$

Put the same flash into the relation of step 2:

$$ct = x = k\,(c + v)\,t' \quad\Rightarrow\quad t' = \frac{t}{k\,(1 + v/c)}.$$

Both expressions are $$t'$$ for the same flash, so they are equal. Cancelling $$t$$ leaves $$k^2\,(1 - v^2/c^2) = 1$$, so

$$k = \frac{1}{\sqrt{1 - v^2/c^2}} = \gamma,$$

taking the positive root so that $$x'$$ increases with $$x$$.

**Step 4: the time coordinate follows.** The relation of step 2 with $$k = \gamma$$ gives $$v\,t' = x/\gamma - x'$$. Substitute $$x' = \gamma\,(x - vt)$$ and use $$1/\gamma = \gamma\,(1 - v^2/c^2)$$:

$$v\,t' = \gamma\,(1 - v^2/c^2)\,x - \gamma\,x + \gamma\,v\,t = \gamma\,v\,\left(t - \frac{v\,x}{c^2}\right).$$

**Step 5: nothing happens across the motion.** Write $$y' = \varphi(v)\,y$$ for the transverse coordinate. Applying the same relation backwards, with velocity $$-v$$, gives $$y = \varphi(-v)\,y'$$, so $$\varphi(v)\,\varphi(-v) = 1$$. By the isotropy assumption of step 2, a rod across the motion cannot be longer for rightward motion than for leftward motion, so $$\varphi(v) = \varphi(-v)$$. Then $$\varphi^2 = 1$$, and $$\varphi = +1$$ because $$\varphi$$ must go to 1 as $$v$$ goes to 0. Einstein reaches the same conclusion in section 3 through the pair of relations $$\phi(v)\phi(-v) = 1$$ and $$\phi(v) = \phi(-v)$$.

The result is the Lorentz transformation for the standard configuration:

$$t' = \gamma\left(t - \frac{v\,x}{c^2}\right),\qquad x' = \gamma\,(x - v\,t),\qquad y' = y,\qquad z' = z .$$

The inverse is the same with $$v \to -v$$: $$t = \gamma\,(t' + v x'/c^2)$$ and $$x = \gamma\,(x' + v t')$$. These are Einstein's equations of section 3, with his $$\tau, \xi, \eta, \zeta$$ in the roles of $$t', x', y', z'$$ and his $$\beta$$ for $$\gamma$$.

**A check that the second principle is kept.** Step 3 only used a flash going to the right. A flash going to the left, $$x = -ct$$, gives $$x' = -\gamma\,(c + v)\,t$$ and $$t' = \gamma\,(1 + v/c)\,t$$, so $$x'/t' = -c$$: light also moves at $$c$$ to the left in S'. Einstein checks the full three-dimensional statement: a spherical wave $$x^2 + y^2 + z^2 = c^2 t^2$$ becomes $$\xi^2 + \eta^2 + \zeta^2 = c^2 \tau^2$$, and he concludes "This shows that our two fundamental principles are compatible." Einstein notes at this point that he has not yet shown the two principles to be compatible, so the check is part of the argument. It shows that they are, and the derivation shows that together with homogeneity and isotropy they leave no freedom in the transformation.

**What was assumed, again.** Linearity (homogeneity), the principle of relativity, light speed $$c$$ in both frames, and an isotropy assumption about reversing the sense of motion. The derivation is for frames whose axes are aligned and whose relative velocity is along $$x$$. It says nothing about accelerated frames or gravity.

## Reading the equations

Each equation has a familiar part and a new part.

- $$x' = \gamma\,(x - vt)$$ is the Galilean shift $$x - vt$$ times $$\gamma$$. The shift is the distance between the event and the moving origin as S computes it at time $$t$$. The factor $$\gamma$$ rescales that distance, because S' measures with rods that S finds shortened (article 6).
- $$t' = \gamma\,(t - vx/c^2)$$ has the new term. For an event far along the $$x$$ axis, the S' time differs from $$\gamma t$$ by an amount proportional to $$x$$. That term is the relativity of simultaneity of article 3 in formula form: two events with the same $$t$$ and different $$x$$ get different $$t'$$.
- The coordinates mix. $$t'$$ depends on $$x$$, and $$x'$$ on $$t$$, so neither frame's time is a separate, shared quantity.

The diagram below shows the same idea in a picture. The S coordinates are the ordinary horizontal and vertical grid. The S' coordinates are two other families of lines: the lines of constant $$t'$$ slope upward, and the lines of constant $$x'$$ lean toward the light line. The S' time axis ($$x' = 0$$) is the worldline of the moving origin, $$x = vt$$, and the S' space axis ($$t' = 0$$) is the line $$t = vx$$. Light lines at 45 degrees are the same in both pictures, which is the geometric content of the second principle.

![A spacetime diagram in frame S with position in light-years on the horizontal axis and time in years on the vertical axis. The S' coordinate grid is drawn as two families of slanted lines, orange lines of constant t' that rise gently to the right and blue lines of constant x' that lean toward the 45-degree light line. Three events are marked with their coordinates in both frames: S (t=5, x=3), S' (t'=4, x'=0); S (t=5, x=5), S' (t'=2.5, x'=2.5), which is on the light line; and S (t=1, x=3), S' (t'=-1, x'=3).]({{ '/assets/pic/relativity-post-8-frames.png' | relative_url }})
_Frame S's grid is horizontal and vertical; frame S', moving at 0.6 c, has slanted grid lines. The same three events carry different numbers in the two grids. Computed with exact fractions; the diagram is this series' own._

## Worked events

The transformation is a table lookup once $$v$$ is fixed. For $$v = 0.6\,c$$ and $$\gamma = 5/4$$, with times in years and positions in light-years:

| Event | S: (t, x) | S': (t', x') | t^2 - x^2 in S | t'^2 - x'^2 in S' |
|---|---|---|---|---|
| Common origin | (0, 0) | (0, 0) | 0 | 0 |
| Star turnaround of article 7 | (5, 3) | (4, 0) | 16 | 16 |
| Flash, light from the origin | (5, 5) | (2.5, 2.5) | 0 | 0 |
| Event at x = 0 when t = 5 | (5, 0) | (6.25, -3.75) | 25 | 25 |
| Reunion event of article 7 | (10, 0) | (12.5, -7.5) | 100 | 100 |
| Event too far away for light from the origin to reach | (1, 3) | (-1, 3) | -8 | -8 |
| End of a rod at rest in S', seen at t = 0 | (0, 4) | (-3, 5) | -16 | -16 |

Take the second row. In S, the event is the star at 3 light-years when 5 years have passed. In S', $$t' = \tfrac{5}{4}\,(5 - 0.6 \times 3) = \tfrac{5}{4} \times 3.2 = 4$$ and $$x' = \tfrac{5}{4}\,(3 - 0.6 \times 5) = 0$$. The event is at the S' origin, at S' time 4. That is the 4 years of the traveller's clock on the outbound leg in article 7.

The last two columns agree row by row. That equality is not an accident, and the section on the interval below explains it.

Three features of the table are worth reading off.

**The reunion row is an S' coordinate, not a reading of B's clock.** The event $$(10, 0)$$ has $$t' = 12.5$$ in S'. B's clock at the reunion reads 8 years (article 7), not 12.5, because B stopped being at rest in S' at the turnaround and returned in the opposite direction. The transformation labels every event by S' coordinates, including events that never happen at rest in S'. It becomes a statement about a particular clock only when that clock is at rest in the frame.

**The flash row has equal $$t'$$ and $$x'$$.** The flash from the common origin is at $$x' = ct'$$ in S' as well, because the transformation was built to keep light at $$c$$.

**The (1, 3) row reverses a time order.** The event is later than the origin in S ($$t = 1 > 0$$) and earlier in S' ($$t' = -1 < 0$$). The events are 3 light-years apart in space and 1 year apart in time, so no light signal could connect them. Reversal of order happens only for pairs like this, and article 9 states why.

## Recovering articles 5, 6 and 7

The transformation reproduces each earlier result. These are consistency checks, not independent derivations, because the transformation was built from the same principles.

**Time dilation.** A clock at rest at $$x' = 0$$ in S' has two ticks at $$t' = 0$$ and $$t' = 4$$ years. Using the inverse transformation with $$x' = 0$$, the S coordinates are $$t = \gamma\,t'$$ and $$x = \gamma\,v\,t'$$. The ticks are at $$(t, x) = (0, 0)$$ and $$(5, 3)$$. The S time between them is $$5 = \tfrac{5}{4} \times 4$$ years, so the moving clock ticks slow by $$1/\gamma$$ as judged in S. Einstein's section 4 derives the same result from $$\tau = \gamma\,(t - vx/c^2)$$ with $$x = vt$$.

**Length contraction.** A rod at rest in S' has ends at $$x' = 0$$ and $$x' = 5$$ light-years, so its length in S' is 5. S measures its length by recording both ends at the same S time, $$t = 0$$. The end at $$x' = 5$$ is at $$x = x'/\gamma = 4$$ when $$t = 0$$, from $$x' = \gamma\,(x - vt)$$, and the end at $$x' = 0$$ is at $$x = 0$$. The length in S is 4, equal to $$5/\gamma$$. The last row of the table is this event: S coordinates $$(0, 4)$$, S' coordinates $$(-3, 5)$$. The two S-simultaneous end events occur at different S' times, 0 and $$-3$$, which is why S' does not agree that S measured the rod at one moment (article 6).

**Simultaneity.** Take two events with the same S time: $$(5, 0)$$ and $$(5, 3)$$. The S' times are 6.25 and 4. They differ by 2.25 years, equal to $$\gamma\,v\,\Delta x/c^2 = \tfrac{5}{4} \times 0.6 \times 3$$. The same $$v\,x/c^2$$ term, evaluated for the turnaround star at 3 light-years, gives $$0.6 \times 3 = 1.8$$ years for each frame; the change from the outbound frame to the inbound one shifts the simultaneous reading of A's clock by twice that, the 3.6-year jump in article 7's bookkeeping.

## The interval is the same in both frames

The last two columns of the table agree. For any two events, the combination $$t^2 - x^2$$ (with $$c = 1$$) has the same value in S and in S'. The algebra is short if it is done in light-cone coordinates, $$u = t - x$$ and $$w = t + x$$. Applying the transformation:

$$t' - x' = \gamma\,(1 + v)\,(t - x), \qquad t' + x' = \gamma\,(1 - v)\,(t + x).$$

Since $$\gamma\,(1 + v) = \sqrt{(1+v)/(1-v)}$$ and $$\gamma\,(1 - v) = \sqrt{(1-v)/(1+v)}$$, define the Doppler-type factor $$e^{\phi} = \sqrt{(1+v)/(1-v)}$$. Then

$$t' - x' = e^{\phi}\,(t - x), \qquad t' + x' = e^{-\phi}\,(t + x),$$

and multiplying the two,

$$t'^2 - x'^2 = t^2 - x^2 .$$

For $$v = 0.6$$ the factor is $$e^{\phi} = 2$$, the same number as the signal rate in article 7: for the turnaround event, $$t - x = 2$$ and $$t' - x' = 4$$, and $$t + x = 8$$ and $$t' + x' = 4$$. The parameter $$\phi$$ is called the **rapidity**. Along the S' time axis the quantity $$\sqrt{t^2 - x^2}$$ is the elapsed time on a clock at rest in S', so this invariant is the proper time of article 7 written for a straight path. Article 9 develops it for all pairs of events, including those with $$t^2 - x^2 < 0$$ like the (1, 3) row.

## Combining velocities

If a body moves at $$u'$$ in S', what is its velocity in S? Take two nearby events on its path and use the inverse transformation on the differences: $$dx = \gamma\,(dx' + v\,dt')$$ and $$dt = \gamma\,(dt' + v\,dx'/c^2)$$. Dividing gives

$$u = \frac{u' + v}{1 + v\,u'/c^2}.$$

This is Einstein's equation $$V = (v + w)/(1 + vw/c^2)$$ of section 5. He remarks that "the law of the parallelogram of velocities is valid according to our theory only to a first approximation". Three consequences, with numbers:

- Two speeds of 0.6 c in the same direction combine to $$1.2/1.36 = 15/17 = 0.882\,c$$, not 1.2 c. Two speeds of 0.9 c combine to 0.9945 c.
- A speed below $$c$$ combined with another below $$c$$ stays below $$c$$. Einstein writes $$v = c - \kappa$$ and $$w = c - \lambda$$ and shows that the result is below $$c$$.
- Light combined with any speed gives light: for $$u' = c$$, $$u = (c + v)/(1 + v/c) = c$$. In Einstein's words, "the velocity of light c cannot be altered by composition with a velocity less than that of light".

The same result comes from rapidity. Two boosts in a row multiply the light-cone factor: $$e^{\phi_1}\,e^{\phi_2} = e^{\phi_1 + \phi_2}$$, so rapidities add, and $$v = \tanh\phi$$. For two boosts of 0.6 c, $$\phi = \tanh^{-1} 0.6 = \ln 2$$, twice that is $$\ln 4$$, and $$\tanh(\ln 4) = 15/17$$. The composition of two parallel boosts is again a boost of the same form, which Einstein states as the property that "parallel transformations" form a group.

When the body's velocity in S' is across the motion, the components behave differently. For a point moving at $$0.5\,c$$ along $$y'$$ in S' (and not at all along $$x'$$), Einstein's section 5 formulas give velocity components in S of $$v = 0.6\,c$$ along $$x$$ and $$0.5 \times \sqrt{1 - 0.36} = 0.4\,c$$ along $$y$$. The speed is $$\sqrt{0.36 + 0.16}\,c = 0.721\,c$$, below $$c$$, and its direction differs from the one S' sees, the kind of change that aberration of light describes (Einstein's section 7 derives aberration and the Doppler formula from the same transformation; this article does not go through them).

## The low-speed limit

Galilean physics is not a rival theory with a different outcome in ordinary life. It is what the Lorentz transformation reduces to when two conditions hold, and the second is easy to overlook.

1. The speed is small, $$v \ll c$$, so that $$\gamma \approx 1 + v^2/2c^2$$ is very close to 1 and $$x' = \gamma\,(x - vt)$$ is the Galilean $$x - vt$$.
2. The time term is negligible: $$v\,x/c^2$$ is much smaller than the time resolution one cares about. This is the light-travel time across the region, $$x/c$$, scaled by $$v/c$$. Then $$t' \approx t$$.

Two examples with the numbers computed in code. At $$v = 0.001\,c$$, about 300 kilometres per second, $$\gamma - 1 = 5 \times 10^{-7}$$ and the correction to $$x'$$ is five parts in ten million. The time term is a different story: for an event 1 light-year away at $$t = 0$$, it makes $$t'$$ differ from $$t$$ by $$\gamma v x/c^2 = 0.001$$ years, about 8.8 hours, a first-order effect in $$v$$ against the second-order $$\gamma - 1$$. The condition is about how big $$x$$ is compared with the time one cares about. For an aircraft at 250 metres per second and events 1000 kilometres apart, $$v\,x/c^2$$ is 2.8 nanoseconds. That is far below the resolution of a wall clock and within reach of atomic clocks, such as those in article 7.

![Two panels. Left: the factor gamma plotted against v/c from 0 to 0.95, together with the approximation 1 + v^2/2c^2; the curves coincide at low speed and separate above about 0.4, with gamma reaching 3.2 at 0.95. Right: a log-log plot against v/c from 0.0001 to 0.9 of the time offset between t' and t for an event 1 light-year away, which grows in proportion to v, and gamma minus 1, which grows as v squared; at v = 0.001 the offset is 0.001 years (8.8 hours) and gamma minus 1 is 5 times 10^-7.]({{ '/assets/pic/relativity-post-8-limit.png' | relative_url }})
_Left: gamma and its low-speed approximation. Right: for an event 1 light-year from the origin, the clock-offset term grows in proportion to v, and the length and time-dilation corrections grow as v squared, so the Galilean statement that times agree fails first. c = 1; computed from the transformation._

## Checking the numbers

All examples were computed three independent ways, and the derivation was tested separately.

1. **Exact fractions.** The table was computed with exact rational arithmetic for $$v = 3/5$$, $$\gamma = 5/4$$. Each event was transformed forward and back and returned exactly to its starting coordinates, and $$t^2 - x^2$$ was compared in both frames.
2. **A different derivation.** A script built the transformation from the light-cone requirements alone (light rays map to light rays, the origin of S' maps to $$x' = 0$$, and the reverse of the map is the same map with $$-v$$) with no use of $$\gamma$$. It reproduced $$\gamma\,(t - vx)$$ and $$\gamma\,(x - vt)$$ for $$v = 0.1, 0.3, 0.6, 0.9$$ and $$-0.6$$.
3. **Matrices and rapidity.** The matrix for $$v = 0.6$$ multiplied by itself equals the matrix for $$v = 15/17$$; the product of the matrix for $$v$$ and for $$-v$$ is the identity; and the determinant is 1.

The invariance of $$t^2 - x^2$$ was also tested on 100,000 random events and speeds, with a largest relative mismatch of about $$2 \times 10^{-13}$$, which is rounding error. The low-speed numbers (5e-7, 8.8 hours, 2.8 ns) were computed in floating point.

## What this does not mean

**It does not mean the coordinates are what an observer sees.** $$t'$$ and $$x'$$ are the records of a lattice of local clocks and rods in S'. An eye or a camera also has light-travel delay, which gives the Doppler factor of article 7 and not the contraction factor of article 6.

**It does not mean one frame is correct.** The inverse transformation has exactly the same form with $$v$$ replaced by $$-v$$. Each frame uses its own coordinates, and the two lists agree on what is frame-independent: which events coincide, light speed, and the interval.

**It does not mean the transformation holds for any pair of frames.** The equations are for the standard configuration. General boosts and rotations, and frames in relative acceleration, need more, and this article does not cover them. In particular, a clock that changes velocity is not at rest in a single S', as the reunion row showed.

**It does not mean the formula is proved by the derivation alone.** The derivation shows what follows from the principles and the assumptions. Whether the world obeys them is an experimental question. The sections read here are derivations, not reports of measurements; the evidence discussed in article 7 (the Hafele and Keating clocks and the muon storage ring) tests consequences of this transformation, and this article does not review experiments aimed at the transformation's structure itself.

**It does not apply in gravity or curved spacetime.** Part III covers what replaces it.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 paper, section 3, supports the setting (two systems with rods and clocks, the standard configuration), the use of linearity from homogeneity, the use of light-signal synchronisation, the final form of the equations, the check that a spherical wave stays spherical, and the argument for the transverse function $$\phi(v) = 1$$. The derivation in this article takes a shorter route to the same equations and is the author's own.
2. Section 4 supports the statements about rods and clocks that this article recovers from the equations.
3. Section 5 supports the velocity-addition formula, the remark about the parallelogram law, the statement that light is not altered by composition with a lesser speed, the group property for parallel transformations and the transverse-motion example.
4. The worked table, the interval algebra in light-cone coordinates, the rapidity statement, the low-speed estimates and the checks are this series' own, from the stated formulas.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, the English translation on Fourmilab: sections 3, 4 and 5 in full (the transformation, its physical meaning for rods and clocks including the closing passage on a moved clock, and the composition of velocities), and the opening of sections 6 and 7, enough to confirm that the transformation is used there for the Maxwell equations, the Doppler formula and aberration; the electrodynamic sections were not worked through, and sections 1, 2 and 8 to 10 were not read for this article beyond what earlier articles in the series used. Mathematical expressions in the translation were extracted from the page's markup, and every quotation above was checked against the extracted text. The history of the transformation before and after 1905, including earlier forms by other authors and the first use of its name, was not examined and is not described. Experiments aimed directly at the transformation's structure were not read for this article. The calculations were run in code in the ways listed above.

The source linked above is [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), in an English translation.

A change of frame is a linear map on events that keeps light at the same speed, and once light speed is fixed the map has no free parameter left except the relative velocity. Its two lines contain the slowing of clocks, the shortening of rods, the loss of simultaneity and the combination of velocities, and its invariant $$t^2 - x^2$$ is the part that every frame agrees on. Article 9 takes that invariant as the starting point and sorts all pairs of events into three kinds, timelike, spacelike and light-like, which fixes which events can influence which and where the light cone sits.
