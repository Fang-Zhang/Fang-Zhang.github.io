---
title: "Relativity, Explained (9/20): Spacetime, Light Cones and Causality"
date: 2027-04-06 05:55:01 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, spacetime, light-cone, causality, minkowski, interval, series]
math: true
description: "How the quantity that every inertial frame agrees on, the spacetime interval, sorts every pair of events into three kinds (timelike, spacelike and lightlike), draws the light cone that divides a given event's future, past and elsewhere, and fixes which events can be causally ordered. With exact worked examples, the two special frames of the timelike and spacelike cases, a numerical loop showing why faster-than-light signals would break cause and effect, and a careful account of what the spacetime picture does and does not claim. Ninth of 20 articles."
---

**Where this sits:** Part II of IV - Special relativity. This is article 9 of 20 in *Relativity, Explained*. Article 8 derived the Lorentz transformation and found that one combination of time and distance, $$t^2 - x^2$$, comes out the same in every inertial frame. This article asks what that invariant sorts out. Every pair of events falls into one of three kinds according to its sign, the kinds divide the world around any event into a future, a past and an *elsewhere*, and that division decides which events can be ordered in time by everyone and which cannot. Article 10 uses the same minus sign for energy and momentum.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 9 highlighted.]({{ '/assets/pic/relativity-post-9-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 9. The grouping is this series' own._

Two events happen, and two observers in relative motion describe them with different times and different distances. Article 3 showed that the time order of two events can differ between observers, and article 8 produced a table in which one pair of events swapped order between frames while others did not. That table raises the question this article answers: when can the order change, when can it not, and what makes the difference? The answer is a single frame-independent number for each pair of events, and the geometry it creates is called spacetime.

## The setting and its conditions

Everything below holds under these conditions.

- Inertial frames in the standard configuration of article 8: frame S', moving at velocity $$v$$ along the $$x$$ axis of frame S, with parallel axes and coinciding origins at $$t = t' = 0$$. Each frame is a lattice of rods and synchronised clocks, as in article 3.
- Flat spacetime, meaning no gravity. In general relativity, which Part III covers, the picture below holds only locally.
- An **event** is a place and a time, recorded by that lattice. Event coordinates are not what an eye or a camera sees; seeing adds light-travel delay.
- Units with $$c = 1$$: times in years, distances in light-years, light moving along $$x = \pm t$$. The factor $$\gamma = 1/\sqrt{1 - v^2}$$ is as in article 5.
- The diagrams show one space dimension. The statements hold in three, because the transverse coordinates are unchanged, $$y' = y$$ and $$z' = z$$, so the combination for three dimensions is $$t^2 - x^2 - y^2 - z^2$$ and its invariance follows from the one-dimensional case.

## The interval

For two events with time difference $$\Delta t$$ and distance difference $$\Delta x$$, the **interval** is

$$s^2 = c^2\,\Delta t^2 - \Delta x^2 \quad(\text{with } c = 1:\ \Delta t^2 - \Delta x^2).$$

This is the sign convention of Minkowski's 1908 lecture, which writes the form as $$c^2 t^2 - x^2 - y^2 - z^2$$; many modern texts use the opposite overall sign, which changes nothing physical but reverses which sign means which. Here a positive $$s^2$$ is called timelike.

Article 8 showed that this number is the same in S and S'. The algebra, repeated briefly: in the light-cone combinations $$u = t - x$$ and $$w = t + x$$, a boost multiplies $$u$$ by $$e^{\phi}$$ and $$w$$ by $$e^{-\phi}$$ with $$e^{\phi} = \sqrt{(1+v)/(1-v)}$$, and the product $$u\,w = t^2 - x^2$$ is unchanged. The result is the heart of this article, so one consequence is worth stating plainly: the interval between two events is a property of the pair, not of the frame used to describe it. Each frame assigns its own $$\Delta t$$ and $$\Delta x$$, and all of them agree on $$s^2$$.

The sign of $$s^2$$ therefore sorts pairs of events into three frame-independent kinds.

| Event, relative to O at (0, 0) | S: (t, x) | S' at v = 0.6: (t', x') | Interval t^2 - x^2 | Kind |
|---|---|---|---|---|
| A | (5, 3) | (4, 0) | 16 | timelike |
| B | (1, 3) | (-1, 3) | -8 | spacelike |
| C | (5, 5) | (2.5, 2.5) | 0 | lightlike |
| D | (-5, -3) | (-4, 0) | 16 | timelike |
| E | (3, 5) | (0, 4) | -16 | spacelike |

Times are in years and positions in light-years; $$v = 0.6\,c$$ and $$\gamma = 5/4$$ as in article 8. The numbers were computed with exact fractions. The interval column is the same in S and in S' for every row, which is what the invariance claims.

**Timelike** ($$s^2 > 0$$): the time separation is larger than light needs to cross the distance. A signal slower than light can connect the events. For A, the distance is 3 light-years and the time is 5 years; a traveller at $$0.6\,c$$ covers exactly that.

**Spacelike** ($$s^2 < 0$$): the distance is larger than light covers in the time. No signal, not even light, can connect the events. For B, the distance is 3 light-years in a time of only 1 year.

**Lightlike** or **null** ($$s^2 = 0$$): the separation is exactly what light covers. Only a light signal connects the events. C is the flash that leaves O and arrives at the point 5 light-years away 5 years later. A lightlike interval of zero does not mean the events are the same event; it means that they are on the same light ray.

Two points about the sign deserve emphasis, because the Euclidean habit misleads here. Distances in ordinary geometry are a sum of squares and vanish only for identical points. The interval has a minus sign, so it can be zero for two different events, and it can be negative. Its square root is a time for a timelike pair and a distance for a spacelike pair.

## Two special frames

The classification is more than a sign. It tells which frames exist.

**For a timelike pair, there is a frame in which the two events happen at the same place.** Take A. Choose the frame moving at $$v = \Delta x/\Delta t = 3/5$$, which is below $$c$$ because the pair is timelike. Then $$\Delta x' = 0$$, and the time between the events is

$$\Delta t' = \gamma\,(\Delta t - v\,\Delta x) = \gamma\,\Delta t\,\bigl(1 - v^2\bigr) = \Delta t\sqrt{1 - v^2} = \sqrt{\Delta t^2 - \Delta x^2} = 4 \text{ years.}$$

That is the S' column of the table: A is at $$x' = 0$$, $$t' = 4$$. The frame is one in which a single clock, at rest, could be present at both events, so the square root of the interval is the time that clock records. This is the proper time of article 7. Event D works the same way with the time reversed: its separation from O is also 4 years, and S' at $$0.6\,c$$ puts D at $$x' = 0$$, $$t' = -4$$.

**For a spacelike pair, there is a frame in which the two events are simultaneous.** Take B, with $$\Delta t = 1$$ and $$\Delta x = 3$$. Choose the frame moving at $$v = \Delta t/\Delta x = 1/3$$, again below $$c$$ because the pair is spacelike. Then $$\Delta t' = \gamma\,(\Delta t - v\,\Delta x) = 0$$, and the distance in that frame is $$\Delta x' = \sqrt{\Delta x^2 - \Delta t^2} = \sqrt 8 = 2.83$$ light-years. The square root of the negative of the interval is therefore the **proper distance**, the distance a frame in which the events are simultaneous would measure. Event E, at interval $$-16$$, is already simultaneous with O in S' at $$0.6\,c$$: its S' coordinates are $$(0, 4)$$, so its proper distance is 4 light-years.

The two special frames cannot be found for a lightlike pair. Zero time separation would need $$v = \Delta t/\Delta x = 1$$, and zero distance would need the same speed, and no frame moves at $$c$$ (the second principle of article 4 and the transformation of article 8 do not allow it). Light is related to every frame by the same speed, and none of the frames is one in which the flash is at rest.

## The light cone

Now fix one event O and ask where every other event lies relative to it. The lightlike events form two lines through O in one space dimension, and a double cone in two (a circle spreading and a circle converging) or three space dimensions (a sphere). The cone divides everything else into three regions.

![A spacetime diagram of frame S with position in light-years on the horizontal axis and time in years on the vertical axis. Two green lines at 45 degrees cross at the origin O. The region above O between them is shaded green and labelled future, the region below is shaded red and labelled past, and the regions to the left and right are shaded grey and labelled elsewhere. Orange dashed hyperbolas in the future and past regions mark events at interval 16 from O and blue dashed hyperbolas in the elsewhere regions mark events at interval minus 16. Event A at t=5, x=3 and event D at t=-5, x=-3 are marked as timelike, event B at t=1, x=3 as spacelike and event C at t=5, x=5 on the future light line as lightlike.]({{ '/assets/pic/relativity-post-9-cone.png' | relative_url }})
_The light cone of O in frame S with the five events of the table. The same cone and the same regions are drawn in every frame, because light lines and the sign of the interval are frame-independent. The diagram is this series' own._

- **Future cone, the inside above O:** events at positive time separation and timelike (or lightlike, on the edge) separation. Something at O could influence them, by a signal at or below the speed of light.
- **Past cone, the inside below O:** the same for events that could influence O.
- **Elsewhere, the outside:** spacelike separation. No signal from O can reach these events, and no signal from them can reach O.

Minkowski described the same structure in his 1908 lecture. He calls the point O a "Space-time-null-point" and writes the cone as $$c^2 t^2 - x^2 - y^2 - z^2 = 0$$. The part with $$t < 0$$, his "fore-cone", "consists of all those points which send light towards O", and the part with $$t > 0$$, the "aft-cone", "consists of all those points which receive their light from O". In modern usage these are the past and future light cones. Two further statements in the lecture say what the regions mean for time order: "Every world-point on the fore-side of O is necessarily always earlier, every point on the aft side of O, later than O", while "Any world-point between the fore and aft cones of O, may by means of the system of reference be regarded either as synchronous with O, as well as later or earlier than O."

The first of those statements is the claim that the order of a timelike or lightlike pair is not up to the observer, and the second is the table's B row in words. Both follow from the Lorentz transformation, as the next section shows.

The dashed curves in the figure are hyperbolas, and they are the geometric content of the invariant. All events at $$t^2 - x^2 = 16$$ lie on one curve (orange), and a boost slides an event along its own hyperbola. The point A is the point (4, 0) of the hyperbola carried to (5, 3) by a boost at $$0.6\,c$$; boosting at $$5/13$$ carries it to $$(13/3,\, 5/3)$$ and at $$15/17$$ to $$(8.5,\, 7.5)$$. All four have interval 16. This replaces rotation: in Euclidean geometry a rotation slides a point along a circle of constant $$x^2 + y^2$$, and a boost slides an event along a hyperbola of constant $$t^2 - x^2$$.

### What the cone means for what is seen

An observer at O does not see present events; the light reaching O comes from the past cone. A flare at 3 light-years away at $$t = -3$$ years has $$t^2 - x^2 = 9 - 9 = 0$$ and lies on O's past cone: its light arrives at O at $$t = 0$$. This is the same light-travel delay that article 3 separated from event time. The flare has the same place on the cone in every frame, so all observers agree that it is what O sees at that moment.

The region outside the cone has no frame-independent "now". At the position of the flare, $$x = 3$$, every event with $$-3 < t < 3$$ is spacelike separated from O; for $$t = 2$$ the interval is $$4 - 9 = -5$$. One frame calls the event at $$(t, x) = (0, 3)$$ simultaneous with O, another calls the one at $$(2, 3)$$ simultaneous. The window *elsewhere* at distance $$D$$ light-years is $$2D$$ years wide, so the idea of the star's present state, which feels solid at small distances, has no invariant meaning at large ones. Knowing about an elsewhere event is a matter of waiting for its light to arrive, not of looking at the cone.

## Which orderings are fixed

The transformation of article 8 gives time in S' as $$t' = \gamma\,(t - v\,x)$$. The sign of $$t'$$ decides whether an event is before or after O in S'.

**Timelike and lightlike pairs keep their order.** If $$|x| \le |t|$$ and $$|v| < 1$$, then $$|v\,x| < |t|$$ whenever $$t \ne 0$$ (when $$x = 0$$, $$v x = 0$$; otherwise $$|v x| \le |v||t| < |t|$$). So $$t - v\,x$$ has the same sign as $$t$$, and so does $$t'$$, since $$\gamma > 0$$. The same holds for any boost with $$|v| < c$$, and for all frames. The left panel of the figure below shows it for A: $$t'$$ is 4 at its smallest, at $$v = 0.6$$, and larger in every other frame.

**Spacelike pairs do not.** For B, $$t' = \gamma\,(1 - 3v)$$ is positive for $$v < 1/3$$, zero at $$v = 1/3$$, and negative above. The B row of the table has $$t' = -1$$ at $$v = 0.6$$; exact values at other speeds are $$-1/6$$ at $$v = 5/13$$, $$-7/3$$ at $$4/5$$ and $$-23/5$$ at $$12/13$$. In general for a spacelike pair with $$x > 0$$ and $$t > 0$$, the order is reversed in every frame with $$t/x < v < 1$$, and every spacelike pair has such frames because $$t/x < 1$$.

![Two panels. Left: the time t' in frame S' of events A (timelike, t=5, x=3, red) and B (spacelike, t=1, x=3, blue) as a function of the velocity of S' from -0.95 to 0.95. A stays above 4 for all velocities, with a minimum at v=0.6. B falls from positive to negative values and crosses zero at v=1/3. Right: a spacetime diagram of frame S with the light lines, the world-line x=0 of observer A, a first faster-than-light signal at speed 2 from O at t=0 to event B at t=1, x=2, and a second signal back from B that arrives at A's world-line at t=-3/8, before O.]({{ '/assets/pic/relativity-post-9-order.png' | relative_url }})
_Left: the time of two events relative to O in frames moving at various speeds; the exact formula $$t' = \gamma\,(t - v x)$$ is plotted. Right: the signal loop described in the next section. Both panels are this series' own._

So the cone is not an arbitrary choice of region. It is the boundary between the pairs whose time order is the same for everyone and the pairs for which it is not.

## Causality and the speed limit

The word **causal** has a specific meaning here: an event P can influence an event Q only if something can travel from P to Q. If the fastest anything can travel is $$c$$, then the possible causes of an event are exactly the events on or inside its past cone, and the possible effects are on or inside its future cone. The previous section shows why this is consistent: any pair that could be cause and effect (timelike or lightlike) has the same time order in every frame, so the statement *P before Q* cannot be reversed by changing frames. Spacelike pairs have no frame-independent order, but they also cannot be cause and effect.

The speed limit used here is a feature of the theory, not a consequence of the interval alone. Minkowski states it as part of the world-postulate: "c shall therefore be the upper limit for all substantial velocities". Einstein reaches it in 1905 from the transformation itself. At the end of the section on moving rigid bodies and clocks he says that for velocities greater than that of light "our deliberations become meaningless", and at the end of the section on the dynamics of the slowly accelerated electron, where the kinetic energy becomes infinite at $$v = c$$, he writes that velocities greater than that of light have "... no possibility of existence." This article reports these as statements of what the theory says. It does not review experimental tests of the speed limit, which belong to a later article in the series, and it makes no claim here about what has or has not been observed.

### What goes wrong with faster-than-light signals

A consistency argument shows why a limit and the principle of relativity go together. This is the series' own calculation, not a report of an experiment.

Suppose, hypothetically, that observer A at $$x = 0$$ can send signals at speed 2 (twice the speed of light) in the frame in which A is at rest, S. At $$t = 0$$ A sends a signal from O; it arrives at B, the event $$(t, x) = (1, 2)$$. The pair O and B is spacelike, with interval $$1 - 4 = -3$$.

Now use the frame S' moving at $$v = 4/5$$, with $$\gamma = 5/3$$. In S', B has coordinates $$t' = \tfrac{5}{3}\,(1 - 0.8 \times 2) = -1$$ and $$x' = \tfrac{5}{3}\,(2 - 0.8 \times 1) = 2$$. The arrival comes before the sending in S', as the order-reversal rule says it can for a spacelike pair.

The principle of relativity says all inertial frames are equivalent, so a device that sends at twice the speed of light in S should be possible in S' too. Suppose a reply is sent from B at speed 4 in S', aimed back toward A. A recedes at 0.8 in S', and the reply catches A's world-line at $$t' = -5/8$$, $$x' = 1/2$$. Transform that event back to S with $$t = \gamma\,(t' + v\,x')$$ and $$x = \gamma\,(x' + v\,t')$$:

$$t = \tfrac53\left(-\tfrac58 + \tfrac45\cdot\tfrac12\right) = -\tfrac38, \qquad x = \tfrac53\left(\tfrac12 - \tfrac45\cdot\tfrac58\right) = 0.$$

The reply arrives at A at $$t = -3/8$$ years in A's own frame, before A sent the original message at $$t = 0$$. The check in the other direction agrees: transforming the arrival event $$(-3/8, 0)$$ forward to S' gives $$(-5/8, 1/2)$$, and the displacement from B in S' is 3/8 years of time for 3/2 light-years of distance, a speed of 4 as stated. With an A who could act on what the reply says, cause and effect would be in a loop. Replies at speed 10 in S' arrive at $$-12/23$$ years; a reply at speed 2 arrives at $$t = 0$$, the same event, so the speed needed to cross the line is above that.

This does not prove that nothing can exceed light speed. It shows that a theory with the first postulate (equivalent frames), the second (invariant light speed) and signals that exceed $$c$$ must either allow messages that return before they were sent, or restrict which frames or senders are allowed. The theory that Minkowski and Einstein describe resolves it by taking $$c$$ as the limit for anything that carries influence. The loop is why that limit is not an arbitrary add-on.

### Fast things that carry nothing

Not every speed above $$c$$ violates the limit, because not every moving pattern carries an influence. A laser pointer rotating at 10 radians per second and aimed at a screen 100 million metres away sweeps its spot at $$10 \times 10^8 = 10^9$$ metres per second, which is 3.34 times the speed of light. The spot at one position does not cause the spot at the next. Each is caused by light that left the pointer, at speed $$c$$, at a different moment, and the two spot events are spacelike separated. This is the same lesson as the *elsewhere* region: speed measured between two places is a geometric quantity unless something travels between them. The numbers here are the series' own illustration, not a measured experiment.

## Proper time along a path

Article 7 compared two journeys between the same pair of events. The interval gives the rule behind it. A body that moves slower than light has a **world-line** whose every small step is timelike, and the time its own clock records is the sum of the square roots of the small intervals, $$\tau = \int \sqrt{dt^2 - dx^2}$$. Minkowski's lecture defines the same integral, with a factor $$1/c$$ so that it is a time, and calls it the proper time along the world-line.

For the journey of article 7, with a star at 3 light-years and speed $$0.6\,c$$, each leg runs from O to A and from A to the reunion event $$(10, 0)$$. Each leg has interval $$\sqrt{5^2 - 3^2} = 4$$ years, so the travelling twin records $$4 + 4 = 8$$ years. The stay-at-home twin goes straight from O to the reunion and records $$\sqrt{10^2 - 0^2} = 10$$ years.

That the bent path records less is a general property. For two timelike-separated events there is a frame in which they happen at the same place (the first special frame above), so write the straight-line time as $$T$$. Any intermediate event $$(t_a, x_a)$$ on a slower-than-light path gives pieces $$\sqrt{t_a^2 - x_a^2} \le t_a$$ and $$\sqrt{(T - t_a)^2 - x_a^2} \le T - t_a$$, with equality only if $$x_a = 0$$. So the two legs add to at most $$T$$. This is the triangle inequality with its direction reversed: in the Euclidean plane a detour is longer, and in spacetime a detour records less. The unbalanced result of the twin comparison is not a paradox of the symmetry between frames; it is the statement that the two paths between the same events have different intervals along them.

The relation also explains why the cone picture is not only about light. Minkowski's lecture constructs the electromagnetic field of a moving charge at an event $$P_1$$ by drawing the fore-cone of $$P_1$$, which "cuts the unlimited world-line of the electron at a single point". Every slower-than-light world-line crosses the past cone of any event exactly once, so the cone defines a unique earlier moment of the source on which that event depends. That is the retarded-time construction of electrodynamics, shown here only as a geometric statement.

## Where the analogies stop

**The picture is Euclidean paper; the geometry is not.** In the diagrams, light is drawn at 45 degrees because $$c = 1$$, and the boosted axes of article 8 are drawn slanted toward the light line. Angles on the page do not give the interval, and perpendicularity on the page is not perpendicularity in spacetime. The invariant is read from the equation, not from the length of a drawn line.

**The cone is not a surface in space that spreads out.** It is the set of events at zero interval from O, a set in spacetime. A flash is a thing in space at each moment; its cone is the history of the flash.

**Adding time to space as a fourth axis is not a claim that time is a spatial direction.** The minus sign is the difference. In Euclidean geometry all directions are alike and a rotation can turn any axis into any other. In spacetime a boost cannot turn a timelike direction into a spacelike one, because the sign of the interval is preserved.

**The existence of a four-dimensional description does not decide the philosophy of time.** Minkowski writes that "the physical laws would find their fullest expression as mutual relations among these lines", the world-lines. Whether this means that the future exists in the way the present does is a philosophical interpretation. The invariant structure above is common to those readings, and no measurement mentioned in this article separates them. This series takes no side.

## What this does not mean

**It does not mean events in *elsewhere* are unreal or unknowable.** They are events that cannot yet influence O and are not influenced by O. Their light reaches O later and enters the past cone then.

**It does not mean time order is arbitrary.** Timelike and lightlike pairs have a fixed order, and so does everything on a single world-line, since each step along it is timelike. What varies is the order of spacelike pairs, and nothing can depend on it.

**It does not mean the cone is the same in all spacetimes.** In general relativity the cones are defined at each event and can tilt and bend with gravity, and the global picture above holds only where spacetime is flat or over small regions. Article 12 builds this up, and article 15 returns to cones at black-hole horizons.

**It does not describe what happens at a lightlike boundary from the inside.** A light ray has zero proper time between its events, and it has no rest frame, so statements like *light experiences no time* are not statements the theory makes about a clock.

**It does not replace the experiments.** That the world follows these rules is something to be tested, and these tests come in later articles; the material read for this article is theory and derivation.

## Checking the numbers

Every number was computed in code and checked a second way.

1. **Table.** Computed with exact fractions at $$v = 3/5$$, $$\gamma = 5/4$$; for each event the interval in S equals the interval in S'.
2. **The two special frames.** For A the frame $$v = 3/5$$ gives $$x' = 0$$, $$t' = 4$$. For B the frame $$v = 1/3$$ gives $$t' = 0$$ and $$x' = 2.828427$$, equal to $$\sqrt 8$$. For E the frame $$v = 3/5$$ gives $$t' = 0$$, $$|x'| = 4$$.
3. **Order.** Minimum of $$t'$$ for A over 200,001 speeds between $$-0.999$$ and $$0.999$$ is 4.000000000002, at $$v = 0.6$$ as the formula says, and no speed gives less than 4. For B the exact values $$-1/6$$, $$-1$$, $$-7/3$$, $$-23/5$$ at $$v = 5/13, 3/5, 4/5, 12/13$$.
4. **Random test.** In 200,000 random events and speeds (fixed seed), the interval matched between frames every time. Of the 100,190 timelike pairs, none changed time order. Of the 99,810 spacelike pairs, 24,819 (about 25%) were reversed in the random frame, and the frame $$v = t/x$$ gave $$|t'|$$ below $$3 \times 10^{-15}$$ in all of 20,000 further spacelike pairs.
5. **The signal loop.** Computed with exact fractions and checked by transforming the arrival event forward to S': the displacement from B is 3/8 years in 3/2 light-years, a speed of 4, and the arrival time in S is $$-3/8$$. Replies at speed 4 and 10 arrive before the sending, and at speed 2 the arrival equals the sending.
6. **The rotating spot.** $$10 \times 10^8 / 299\,792\,458 = 3.34$$.

## What the sources support

This is this article's own reading, one statement per source.

1. Minkowski's 1908 lecture, read in Meghnad Saha's 1920 English translation, supports the world-point and world-line vocabulary, the cone and its fore and aft halves, the statements about which events are earlier or later or may be either, the definition of proper time along a world-line, the statement that $$c$$ is the upper limit for substantial velocities, and the use of the cone in the field of a moving charge. His sign convention is $$c^2 t^2 - x^2 - y^2 - z^2$$.
2. Einstein's 1905 paper supports the two statements about speeds greater than that of light, quoted above.
3. The classification table, the two special-frame arguments, the order proofs, the signal loop, the rotating-spot example, the reversed triangle inequality and all checks are this series' own, from the stated formulas.

## Scope

All sources were read on 22 December 2026. Minkowski's lecture was read in the English translation by Meghnad Saha on Wikisource in full, from the opening to the end of the final section; its footnotes were not followed up. The page states that this translation is mostly complete and literal but that some passages were slightly changed and the figures were omitted, so the quotations here are from that translation and not from the German original or from other translations, which were not compared, and the lecture's own figures were not seen. For Einstein's 1905 paper, in the English translation on Fourmilab, the two cited passages (the closing remark of the section on rods and clocks and the sentence after the kinetic-energy result of the dynamics section) were read in their context; the whole paper was not re-read for this article beyond what earlier articles used. Every quotation was checked against the extracted text. The later history of the spacetime picture, textbook derivations of the light cone, and experimental tests of the speed limit and of causal structure were not examined and are not described. The calculations were run in code in the ways listed above.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), in an English translation, and [Minkowski's "Space and Time"](https://en.wikisource.org/wiki/Space_and_Time_(Saha)), in Saha's translation.

One number per pair of events, the interval, is the same in every inertial frame, and its sign sorts the pair into timelike, spacelike or lightlike. The sorting draws a cone around each event that divides the world into what can influence it, what it can influence and what it can only meet by waiting for light, and it fixes the order of exactly those pairs that could be cause and effect. Article 10 carries the same structure from events to motion: the combination of energy and momentum that every frame agrees on has the same minus sign, and it is where rest energy, and the odd case of massless light, comes from.
