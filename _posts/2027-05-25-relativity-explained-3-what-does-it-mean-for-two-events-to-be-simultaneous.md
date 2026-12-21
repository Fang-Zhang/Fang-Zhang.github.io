---
title: "Relativity, Explained (3/20): What Does It Mean for Two Events to Be Simultaneous?"
date: 2027-05-25 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, simultaneity, synchronization, einstein, poincare, series]
math: true
description: "How two clocks in different places are set to agree, why seeing two flashes together is not the same as dating them together, what part of that rule is measured and what part is chosen, and why Einstein's railway-train example gives two observers different answers about which flash came first. Third of 20 articles."
---

**Where this sits:** Part I of IV - The problem. This is article 3 of 20 in *Relativity, Explained*. Article 2 showed that a speed of light is defined through a round trip timed by one clock, and that a one-way speed needs clocks at two places that agree. This article asks what "agree" can mean: how a time is assigned to an event far from the clock, which part of the answer is measured and which part is chosen, and what happens to the answer when the observer is moving. Article 4 then puts the two principles that follow from this together.

![The four parts of the series as a row of boxes, with Part I, The problem, highlighted, above a strip of twenty numbered cells with cell 3 highlighted.]({{ '/assets/pic/relativity-post-3-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part I, highlighted, covers articles 1 to 4; this is article 3. The grouping is this series' own._

"These two things happened at the same time" feels like the plainest kind of statement. Two flashes, two clocks striking noon, two lightning strokes on opposite sides of a field: either they coincided or they did not. For events at one place that is true in a way nobody disputes. For events at two places it is a statement that needs a procedure behind it, and the procedure has a free choice in it. This article lays the procedure out, separates the part that experiments constrain from the part that is a rule, and then shows what Einstein's 1905 paper and his later popular book do with the one extra ingredient, a second observer in uniform motion.

It rests on four texts that were actually read: sections 1 and 2 of Einstein's 1905 paper, chapters VIII and IX of his book *Relativity: The Special and General Theory* in Robert Lawson's authorised English translation, the second chapter of Henri Poincare's *The Value of Science* ("The Measure of Time") in George Bruce Halsted's translation, and the Stanford Encyclopedia of Philosophy entry on the conventionality of simultaneity. The Scope section at the end states what was read from each.

## One place is easy

Einstein's 1905 paper begins its kinematics by saying that a description of motion "has no physical meaning unless we are quite clear as to what we understand by 'time'", and then makes the observation everything else rests on:

> We have to take into account that all our judgments in which time plays a part are always judgments of simultaneous events. If, for instance, I say, "That train arrives here at 7 o'clock," I mean something like this: "The pointing of the small hand of my watch to 7 and the arrival of the train are simultaneous events."

A watch hand at 7 and a train at the platform are at the same place, so comparing them needs no assumption. The paper adds that this works for events "in the immediate proximity" of a clock, and that a time defined by one watch "is no longer satisfactory when we have to connect in time series of events occurring at different places".

So there are two separate jobs. One is local: read a clock next to the event. The other is to say which of two far-apart events happened "at the same time", and that needs a relation between clocks at different places.

## Seeing is not dating

The most direct way to compare distant events is to look at them, and looking is not the same as dating. Light takes time to arrive, and the delay depends on distance.

Take a straight line with an observer at position 0. Flash A goes off 300 m to one side and flash B 900 m to the other. The observer sees both flashes at the same instant, 5.000 microseconds on the observer's clock. Does that make them simultaneous? The light from A took $$300\ \mathrm{m}/c = 1.0007$$ microseconds and the light from B took $$900\ \mathrm{m}/c = 3.0021$$ microseconds, with $$c = 299{,}792{,}458$$ m/s. Subtracting those delays gives emission times of 3.9993 microseconds for A and 1.9979 microseconds for B. Flash B happened 2.0014 microseconds before flash A, which is exactly the 600 m difference in distance divided by $$c$$. Two events that were seen together were not simultaneous.

Einstein's 1905 paper considers this "disadvantage" of dating events by the signals that reach one observer: such a time "is not independent of the standpoint of the observer with the watch". The same flashes seen from a different place would be seen in a different order and with a different gap. The correction that removes that dependence is exactly the subtraction in the example, and it contains the assumption worth looking at: it takes the speed of the light to be the same on the way from A and on the way from B, and to be known.

## The rule: synchronizing two clocks

Einstein's way out in section 1 is to put a clock at each place and to define when two of them agree. Clocks at A and B, "in all respects resembling" each other, each give the times of events next to them, an "A time" and a "B time", but "it is not possible without further assumption to compare, in respect of time, an event at A with an event at B." The further assumption is a definition. A ray leaves A at A time $$t_A$$, is reflected at B at B time $$t_B$$, and returns to A at A time $$t'_A$$. The two clocks are defined to be synchronous if

$$t_B - t_A = t'_A - t_B.$$

In words: B's clock, when the ray is reflected, must read the midpoint of the interval that A's clock recorded for the round trip. The paper then assumes this definition "is free from contradictions, and possible for any number of points", and that two relations hold: if the clock at B synchronizes with the clock at A, then A synchronizes with B; and if A synchronizes with B and with C, then B and C synchronize with each other. The "time" of an event is then the reading of the synchronized clock at the place of the event.

Notice that the rule is built from things a single clock can record: $$t_A$$ and $$t'_A$$ are both read at A. The reading $$t_B$$ at B is what is being set. Nothing in the procedure checks the outward and the return legs separately.

### Worked example

Let A and B be 600 m apart, at rest in one frame, meaning both are at rest relative to the same rigid rods and the same set of clocks. A sends a pulse at $$t_A = 0$$. The round trip is $$2\times600\ \mathrm{m}/c = 4002.77$$ ns, so the pulse returns at $$t'_A = 4002.77$$ ns. The definition says B's clock should read 2001.39 ns when the pulse is reflected.

Suppose instead B's clock reads 1500 ns at the reflection. The clocks are then not synchronous in Einstein's sense: B's clock is 501.39 ns behind where the definition would put it, and it would be reset forward by that amount. The check needs only the returning signal, A's clock and B's reading.

### What would a different rule do?

The Stanford Encyclopedia entry describes the position of Reichenbach and Grunbaum. They argue that "the only nonconventional basis for claiming that two distinct events are not simultaneous would be the possibility of a causal influence connecting the events". If no signal can travel faster than light in vacuum, then an event at A is causally connectable to the reflection event at B whenever it lies in the open interval between $$t_A$$ and $$t'_A$$. The entry writes the alternative as $$t_A + \varepsilon\,(t'_A - t_A)$$ with $$0 < \varepsilon < 1$$, where Einstein's choice is $$\varepsilon = 1/2$$.

Take the reflection to be a fraction $$\varepsilon$$ of the way through the round trip $$T = t'_A - t_A$$. The outward leg then takes $$\varepsilon T$$ and the return leg takes $$(1-\varepsilon)T$$, over the same length $$AB = L$$, so

$$v_{\text{out}} = \frac{L}{\varepsilon T} = \frac{c}{2\varepsilon}, \qquad v_{\text{back}} = \frac{L}{(1-\varepsilon)T} = \frac{c}{2(1-\varepsilon)},$$

where the last step in each uses $$T = 2L/c$$. Only for $$\varepsilon = 1/2$$ do both equal $$c$$. For the clock reading in the worked example, $$\varepsilon = 1500/4002.77 = 0.3747$$, which assigns $$1.334\,c$$ going out and $$0.800\,c$$ coming back. The round trip still takes $$T$$ and the round-trip speed is still $$c$$ for every $$\varepsilon$$, since $$L/v_{\text{out}} + L/v_{\text{back}} = T$$ by construction. The two numbers were computed in code and checked by solving the round-trip constraint numerically.

![Left: a space-time sketch with position horizontally and time vertically, showing worldlines of clocks A and B 600 metres apart, a light ray from A reaching B and returning, with B's reflection marked at 2.001 microseconds (epsilon one half) and at 1.500 microseconds (epsilon 0.375). Right: curves of the one-way speed assigned to the outward and the return leg against epsilon, crossing at one times c when epsilon is one half.]({{ '/assets/pic/relativity-post-3-sync.png' | relative_url }})
_Left: Einstein's protocol for two clocks at rest in one frame. Right: the one-way speeds that each choice of epsilon assigns. Both panels are this series' own calculation from the 600 m example; the Stanford entry gives the epsilon notation._

Two cautions on this. First, the entry reports this as a thesis that is argued, not as a settled result. It also reports the opposing literature: it describes an argument, attributed to Janis and to Norton, that schemes claiming to fix synchrony without any convention cannot work, because the same sequence of events can be redescribed with reset clocks, and it describes Malament's theorem, that standard synchrony is the only non-trivial simultaneity relation definable from causal connectibility and a given inertial observer, together with Grunbaum's critique of what that theorem shows. This article does not adjudicate those arguments and read only the start of the entry's section on Malament. Second, the entry says all of special relativity has been reformulated with nonstandard synchronies, in an unfamiliar form. That is a statement about equivalent descriptions of the same observations, not a different physical prediction.

### Poincare on the same problem

Poincare's essay, as translated by Halsted, reaches the same place from a different direction. He asks how astronomers and navigators actually establish that two events happened at once, and notes that they assume light has the same velocity in all directions: "That is a postulate without which no measurement of this velocity could be attempted. This postulate could never be verified directly by experiment." About the whole practice he writes:

> We have not a direct intuition of simultaneity, nor of the equality of two durations. If we think we have this intuition, this is an illusion. We replace it by the aid of certain rules which we apply almost always without taking count of them.

and then: "We therefore choose these rules, not because they are true, but because they are the most convenient". The essay says that the simultaneity of two events, the order of their succession and the equality of two durations are "to be so defined that the enunciation of the natural laws may be as simple as possible". That is his proposal, in his own terms, for what makes a rule good. It is philosophy of measurement, not a theory of moving clocks: the essay as read does not contain the 1905 argument about observers in relative motion, and this article does not claim it does.

## A second observer: the railway train

All of the above is done in one frame. The 1905 paper's next step is to ask what happens to the clock rule when a second frame moves relative to the first. Section 2 of the paper puts a rod in motion with clocks at its ends, synchronized from the stationary frame, and then has observers moving with the rod apply the section 1 rule to the same two clocks. The result, obtained by applying the principle of the constancy of the velocity of light to the stationary frame, is:

> Observers moving with the moving rod would thus find that the two clocks were not synchronous, while observers in the stationary system would declare the clocks to be synchronous.

and the conclusion that follows:

> So we see that we cannot attach any absolute signification to the concept of simultaneity, but that two events which, viewed from a system of co-ordinates, are simultaneous, can no longer be looked upon as simultaneous events when envisaged from a system which is in motion relatively to that system.

Einstein's popular book, written in 1916, gives a picture of the same point that needs no formulas. Chapter VIII asks what it means to say that two lightning strokes at A and B on a railway embankment were simultaneous. It rules out a bare appeal to meaning: "The concept does not exist for the physicist until he has the possibility of discovering whether or not it is fulfilled in an actual case." Placing an observer at the midpoint M of AB who sees both flashes at once is not enough, the book says, unless the light is known to travel the two halves at the same speed, and checking that would need clocks. The book's answer is the one above, put as a choice: that light needs the same time for $$A \to M$$ and $$B \to M$$ is "neither a supposition nor a hypothesis about the physical nature of light, but a stipulation which I can make of my own freewill in order to arrive at a definition of simultaneity." The book then adds that the clocks are assumed to go at the same rate, and in a footnote that if A is simultaneous with B and B with C, then A is simultaneous with C, which it calls "a physical hypothesis about the law of propagation of light".

Chapter IX adds the train. It runs along the embankment at speed $$v$$. The train has its own midpoint M', which is at M at the instant of the flashes. Einstein's argument runs:

> Now in reality (considered with reference to the railway embankment) he is hastening towards the beam of light coming from B, whilst he is riding on ahead of the beam of light coming from A. Hence the observer will see the beam of light emitted from B earlier than he will see that emitted from A. Observers who take the railway train as their reference-body must therefore come to the conclusion that the lightning flash B took place earlier than the lightning flash A.

and the book states the result: "Every reference-body (co-ordinate system) has its own particular time; unless we are told the reference-body to which the statement of time refers, there is no meaning in a statement of the time of an event."

### Worked example, step by step

Choose numbers. A and B are 600 m apart on the embankment, the flashes occur at $$t = 0$$ in the embankment frame, and the train moves toward B at $$v = 0.6\,c$$. The conditions matter, and they are these: the flashes are simultaneous by the section 1 rule applied with embankment clocks; the train observer sits at M', the middle of the train, which is level with M at $$t=0$$; and in the train frame light also travels at $$c$$ in both directions. That last condition is the constancy of the speed of light for the train as well, which article 4 states as a principle; here it is used, not proved.

**In the embankment frame.** Put M at the origin, A at $$-300$$ m and B at $$+300$$ m. M' moves as $$x = vt$$. Light from B, going toward negative $$x$$, is at $$x = L/2 - ct$$ and meets M' when $$vt = L/2 - ct$$, so

$$t_B = \frac{L}{2(c+v)}.$$

Light from A is at $$x = -L/2 + ct$$ and meets M' when

$$t_A = \frac{L}{2(c-v)}.$$

With $$L = 600$$ m and $$v = 0.6c$$, the light from B reaches M' at 0.6254 microseconds and the light from A at 2.5017 microseconds, a gap of $$L v/(c^2-v^2) = 1.8763$$ microseconds. This part uses only the embankment frame and light at speed $$c$$ in it.

**In the train frame.** The observer at M' is in the middle of the train and at rest in it, so the distance to each flash site is the same, and by the condition above light covers both distances at the same speed. The light from B arrives first, so the flash at B happened first in the train's account. That is Einstein's argument. It does not yet say by how much.

![Two space-time sketches of the same four events with position horizontally and time vertically. Left: the embankment frame, where flashes A and B occur at t equals 0, the train's midpoint M' moves to the right, light from B reaches M' at 0.63 microseconds and light from A at 2.50 microseconds. Right: the train frame, where M' is at rest, flash B occurs at minus 0.75 microseconds and flash A at plus 0.75 microseconds, and the light arrives at 0.50 and 2.00 microseconds.]({{ '/assets/pic/relativity-post-3-train.png' | relative_url }})
_The same four events, each described in two frames. Train speed is 0.6 c and the embankment separation of A and B is 600 m. The right panel's values come from the Lorentz transformation, which article 8 derives, and were checked against the left panel in code. The drawing is this series' own._

### Optional algebra: the size of the effect

The size of the difference in the train frame needs the transformation between frames, which this series derives in article 8; it is used here only as a cross-check. For events with embankment coordinates $$(t, x)$$, the train-frame coordinates are

$$t' = \gamma\left(t - \frac{v x}{c^2}\right), \qquad x' = \gamma\,(x - v t), \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}.$$

For $$v = 0.6c$$, $$\gamma = 1.25$$. Flash A has $$(t,x) = (0, -300\ \mathrm{m})$$ and flash B has $$(0, +300\ \mathrm{m})$$. So A is at $$t' = +0.7505$$ microseconds, $$x' = -375$$ m and B is at $$t' = -0.7505$$ microseconds, $$x' = +375$$ m. In the train frame the flashes are separated by

$$\Delta t' = \frac{\gamma v L}{c^2} = 1.5010\ \text{microseconds},$$

with B first. Sending light at speed $$c$$ from each flash to M' at $$x'=0$$ gives arrivals at 0.5003 microseconds for B and 2.0014 microseconds for A. Those two arrival times are the embankment arrival times divided by $$\gamma$$ (0.6254/1.25 and 2.5017/1.25): a consistency check between the two descriptions, which holds here. This was computed once by solving the meeting conditions numerically in the embankment frame and once by transforming the events, and the two agree.

For everyday speeds the effect is real but tiny. The leading term is $$vL/c^2$$: for a train at 30 m/s and flash sites 600 m apart it is $$2\times10^{-13}$$ s. That is why nothing in ordinary experience suggests that simultaneity depends on the observer.

## What is measured and what is chosen

It helps to keep four statements apart.

1. **Local coincidence.** Two events at the same place and the same time either coincide or not, and every observer agrees. The train reaching the platform and the watch pointing to 7 is of this kind.
2. **Arrival of signals.** When a light signal from each of two events reaches a given observer, whether it arrives together is a fact about that observer's position, as in the flash example.
3. **Frame-assigned time.** A time for a distant event, obtained by subtracting a travel time or by reading a synchronized clock next to the event, depends on the rule used to synchronize the clocks.
4. **The rule itself.** Einstein calls it a stipulation, and Poincare calls such rules "the fruit of an unconscious opportunism". What the physics adds is that, with the rule fixed, the clocks in different uniformly moving frames disagree in the way the train example shows.

The experimental content in this article is therefore narrow. The round-trip speed of light is measurable with one clock, as article 2 showed, and standard synchrony is built from it. The one-way speeds under other values of $$\varepsilon$$ are not separately measurable with this procedure, since any claimed measurement needs clocks that were set by some synchronization convention; the Stanford entry reports that argument, and also reports that Malament's theorem is read by some commentators as settling the matter and is disputed by others. No experiment is reported in this article that decides it.

## What this does not mean

**It does not mean that time order is arbitrary for every pair of events.** The Stanford entry's account of Reichenbach and Grunbaum limits the freedom to events that no signal could connect: a causal influence between two events is what could make one of them definitely earlier. How far that holds for all frames is the subject of article 9, and it is not shown here.

**It does not mean that clocks are unreliable or that observers misjudge.** The two observers in the train example are both right in their own frame. Each has applied the same rule carefully; the rule gives different answers for the two groups.

**It does not mean that what the eye sees is the physics.** The flash example shows that what arrives together need not have happened together. Frame-assigned times are reconstructed from the arrival times by subtracting travel times, not read off.

**It does not mean everything is relative.** The word "relative" here applies to a particular quantity, the time assigned to a distant event, and to a particular frame-dependent statement, whether two such events coincide. Local coincidences are the same for everyone, and the examples above assume the same value of $$c$$ in each frame, a premise article 4 examines. Which other quantities are frame-independent is the subject of article 19.

## What the sources support

This section is this article's own reading, one statement per source.

1. Einstein's 1905 section 1 supports defining a common time for two places by a stated signal procedure, and section 2 supports the claim that clocks synchronous in one frame are not synchronous for observers moving with respect to it, given the two principles.
2. Einstein's book, chapters VIII and IX, supports a nonmathematical presentation of both points, with the stipulation described in his own words.
3. Poincare's essay supports the point that simultaneity is defined by rules, chosen for convenience, and that measuring light's velocity presupposes a postulate about it. It does not, in the parts read, state the relativity of simultaneity.
4. The Stanford entry supports the description of the epsilon family and of the conventionality debate, with the stated opposition, and it is a secondary source.

## Scope

All sources were read on 22 December 2026. For Einstein's 1905 paper, sections 1 and 2 as far as the conclusion about simultaneity, in the English translation on Fourmilab, where the formulas appear in the extracted text as LaTeX alt-text; nothing after the start of section 3 was read for this article, and the German original was not read. For Einstein's book, chapters VIII, IX and the start of X, from the Project Gutenberg text of Lawson's authorised translation; the figure the chapter refers to was not examined. For Poincare, the opening of section I, sections VIII and IX, and sections XII and XIII of chapter II, from the Project Gutenberg text of Halsted's translation; the rest of the chapter was not read, and the essay's original date and place of publication come from the Stanford entry's bibliography reference to 1898, not from the text itself. For the Stanford entry, sections 1 and 2 and the first part of section 3 on Malament's theorem; the rest of the entry and its supplementary document on clock transport were not read, and Greaves and colleagues' one-way speed paper, mentioned in the entry, was not read either. The worked numbers were run in code, once directly and once with exact fractions, numerical root finding and an explicit Lorentz transformation.

The sources linked above are [Einstein's 1905 paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), [Einstein's *Relativity: The Special and General Theory*](https://www.gutenberg.org/cache/epub/30155/pg30155-images.html), [Poincare's *The Value of Science* in *The Foundations of Science*](https://www.gutenberg.org/cache/epub/39713/pg39713-images.html) and the [Stanford Encyclopedia of Philosophy entry on the conventionality of simultaneity](https://plato.stanford.edu/entries/spacetime-convensimul/).

Article 4 takes the two ingredients that appeared here without proof, the principle of relativity and the constancy of the speed of light for every inertial observer, and states them as Einstein's two principles: what each says, what each assumes and what follows from them.
