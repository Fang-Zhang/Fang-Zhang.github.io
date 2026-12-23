---
title: "Time: What We Know and What We Don't (7/24): The Arrow of Time"
date: 2027-04-20 05:55:01 +1200
categories: [Science, Physics]
tags: [time, physics, philosophy, entropy, arrow-of-time, series]
description: "Eggs break and do not reassemble, yet the underlying equations of motion run equally well both ways. Statistics explains much of the difference, but not all of it."
---

**Where this sits:** Part II of VI - Time in the Physical World. This is article 7 of 24 in *Time: What We Know and What We Don't: Physics, Philosophy, Memory, and the Experience of Time*. Article 6 showed what a clock records along its path, and noted that the length of a path is the same whichever end is called the start. This article asks why so much of what happens along that path has an obvious direction.

![Six boxes naming the six parts of the series, with Part II highlighted, above twenty-four numbered cells with cell 7 highlighted.]({{ '/assets/pic/time-what-we-know-post-7-stage.png' | relative_url }})
_Part II, article 7 of 24._

Play a film of milk being stirred into coffee, then play it backwards. The second version, in which a brown cup sorts itself into black coffee and a white swirl, is recognised as reversed at once. Now film two billiard balls colliding on a very good table. Run that backwards and it still looks like a collision.

The "arrow of time" discussed here is this difference: many processes are only ever seen in one order. It is a claim about processes in time. It does not by itself show that time flows, a question taken up in Part III.

## Laws that do not choose

Newton's laws of motion for particles pushing and pulling on one another have a property called time-reversal invariance. Take any permitted history, run it backwards, reversing every velocity, and the result is also a permitted history. In 1874 William Thomson (Lord Kelvin), [quoted by the mathematical physicist Joel Lebowitz](https://arxiv.org/abs/cond-mat/9605183), put it this way: "The equations of motion in abstract dynamics are perfectly reversible". In the same passage he listed friction, heat conduction and diffusion as processes that are not.

Stirred coffee is made of molecules. If each collision could run either way, the whole cup should be able to unmix. Nothing in the equations forbids it.

One complication deserves to be stated early. The known laws are not all perfectly reversible. The BaBar experiment reported [direct observation of time-reversal violation](https://arxiv.org/abs/1207.5832) in the decays of particles called B mesons. But as [Craig Callender's survey of thermodynamic time asymmetry](https://plato.stanford.edu/entries/time-thermo/) notes, such violations in the weak interaction do not appear to be responsible for the behaviour of heat and mixing (while pointing to a dissenting discussion). A subtle asymmetry in rare particle decays is not an evident reason why milk spreads through coffee.

## Many more ways to be mixed

The second law of thermodynamics is often summarised as "entropy increases". Stated carefully, it is narrower: as Callender explains, it compares equilibrium states, and the expectation that an isolated system will actually *reach* equilibrium is an additional assumption.

Ludwig Boltzmann's way of understanding the increase starts by separating two descriptions. A microstate lists where every particle is and how it is moving. A macrostate records only what can be seen at large scale: the temperature here, the concentration of milk there. Enormously many microstates look the same as one another. The Boltzmann entropy of a macrostate measures, on a logarithmic scale, how much room in the space of microstates it takes up.

The sizes are wildly unequal. Suppose each particle of a gas is equally likely to be in the left or right half of a box, independently of the others. For 10 particles, finding all of them on the left has one chance in 1,024. For 100, the chance is about 8 in 10 to the power 31, and a split between 40 and 60 percent covers about 96 percent of arrangements. An everyday quantity of gas has vastly more particles than either.

![Three probability curves for the share of particles in the left half of a box, for 10, 100 and 1,000 particles. The curve narrows sharply around 50 percent as the number grows.]({{ '/assets/pic/time-what-we-know-post-7-counting.png' | relative_url }})
_Calculated for this article from the binomial distribution. It counts arrangements under an assumption of independent particles; it is not a measurement._

A system that starts in a tiny region, such as all the gas on one side, and then wanders under its own dynamics will almost always move into larger regions. The argument is not that every microstate does so. It is that the exceptions make up a minute share of the starting possibilities. Lebowitz's account calls the usual behaviour *typical*, and stresses that it applies to a single large system, not only to an average over many imagined copies.

James Clerk Maxwell had already seen the consequence. In the words Lebowitz quotes, the second law is "continually being violated" in "any sufficiently small group of molecules". As the group grows, a measurable violation becomes practically impossible.

This has been checked at small scales. [Wang and colleagues (2002)](https://pubmed.ncbi.nlm.nih.gov/12144431/) dragged a microscopic bead through water with an optical trap and followed individual trajectories. Some consumed entropy instead of producing it, as the fluctuation theorem they were testing predicts: in their words, "entropy consumption can occur over colloidal length and time scales". Small systems over short times do sometimes run the unusual way.

## A toy universe that runs both ways

A model introduced by the mathematician Mark Kac makes the logic visible without any molecules. [Gottwald and Oliver describe it](https://mids.ku.de/oliver/publications/SIR000613.pdf) as follows. Balls, each black or white, sit at sites around a ring and all move one step clockwise at every tick. Some of the gaps between sites carry a marker, and a ball passing a marker changes colour.

The rule is completely reversible: move the balls anticlockwise, flipping at the same markers, and the past is retraced exactly. Yet start with every ball white and the colours quickly become evenly mixed.

The run below was computed for this article with 20,000 sites and 1,000 randomly placed markers.

![Two plots of the colour balance on a ring of balls. Starting from all white, the balance falls towards zero whether the ring is run forwards or backwards. Over 20,000 steps it fluctuates near zero and then returns exactly to all white.]({{ '/assets/pic/time-what-we-know-post-7-kac-ring.png' | relative_url }})
_A simulation of a toy model, not of a real gas. Top: 100 steps either side of the all-white state. Bottom: one full cycle of the ring._

Two features of this picture correspond to the two classic objections to Boltzmann.

The first is **recurrence**. After 20,000 ticks every ball has gone once round and passed all 1,000 markers, an even number, so every ball is white again. A theorem of Henri Poincare gives a related return for a broad class of bounded mechanical systems, and Ernst Zermelo pressed it against Boltzmann. The reply, [as Lebowitz recounts it](https://arxiv.org/abs/cond-mat/9605183), is that for macroscopic systems the waiting time is so enormous that the theorem has no bearing on anything observed. The toy returns quickly only because it is so simple.

The second is **reversibility**, the objection associated with Josef Loschmidt, and the top panel shows why it bites.

## The statistics point both ways

Run the ring backwards from the all-white state and it mixes too. In this example the two curves are exact mirror images. The counting never used the direction of time.

Apply that to an ice cube, half melted, floating in water in an insulated flask. Among all the microstates that look like this now, the overwhelming majority lead to more melting. Good. But reverse the velocities and each becomes another state that looks the same now. So the overwhelming majority also *came from* a more melted condition: on this reckoning, the half cube grew out of lukewarm water.

Nobody believes that. A short while ago there was a whole ice cube.

![Two conceptual entropy curves through a present half-melted ice cube. Counting alone gives higher entropy in both past and future. Adding a special condition in the past gives lower entropy earlier and higher entropy later.]({{ '/assets/pic/time-what-we-know-post-7-past-problem.png' | relative_url }})
_A conceptual sketch with no measured quantities. The left curve is what naive counting from the present suggests; the right is what is actually recorded._

The repair is to stop treating the present microstate as a random pick from everything that looks like it. It is special in one respect: it descends from an earlier state of lower entropy. Among the states that satisfy that condition, typical ones still head towards higher entropy in the future. The asymmetry comes from a condition imposed at one end and not at the other.

For the ice cube, the earlier state was made by a freezer. But the freezer lowered entropy inside only by raising it elsewhere, and it ran on a power supply that itself depends on something further from equilibrium. Following the chain back leads to the proposal that the universe as a whole began in a condition of very low entropy. The philosopher David Albert named this the **Past Hypothesis**. It is the subject of the next article.

## How much has been explained?

Physicists and philosophers do not give one answer.

Lebowitz holds that Boltzmann's ideas, with the scale gap between molecules and cups and suitable initial conditions, satisfactorily resolve the classical puzzle. For certain idealised systems there are also mathematical derivations of one-way large-scale equations from reversible particle motion, under stated limits and assumptions.

[Callender's survey](https://plato.stanford.edu/entries/time-thermo/) presents the Boltzmann account as plausible and powerful while listing open questions. What justifies the way microstates are weighted when they are counted? Does a low-entropy beginning for the whole universe really guarantee one-way behaviour in each small, nearly separate system? Can the Past Hypothesis even be stated properly in general relativity, something John Earman has sharply doubted? Does the hypothesis need an explanation of its own, or can it simply be a law or a brute fact?

Quantum theory adds another layer. Lebowitz argues that measurement is not a new source of irreversibility, but that position belongs to a larger dispute about what quantum measurement is, which this article does not settle.

## What follows, and what does not

Three statements can be kept apart.

First, reversible laws and one-way behaviour do not contradict each other. The Kac ring has both.

Second, for large systems, counting explains why a state prepared with low entropy will almost certainly head towards equilibrium, given assumptions about which microstates count as typical.

Third, counting alone does not say why the low-entropy end lies in the direction called the past. That needs an extra ingredient, either in the conditions of the universe or, on some proposals, in the laws.

None of this shows that entropy *is* time, or that a region in equilibrium would have no time. A clock's proper time does not depend on an egg breaking nearby. Nor does the argument, as it stands, explain why memories concern the past or why causes seem to precede effects. Those links are often proposed, and they need separate arguments, which later articles examine.

The arrow found in coffee and ice is therefore borrowed. It points away from a special beginning, and the question becomes why there was one.

## Sources and how far they were read

- [Callender, "Thermodynamic Asymmetry in Time"](https://plato.stanford.edu/entries/time-thermo/), Stanford Encyclopedia of Philosophy: the sections on the second law, the direction of thermodynamic asymmetry and the Past Hypothesis.
- [Lebowitz, "Microscopic Reversibility and Macroscopic Behavior"](https://arxiv.org/abs/cond-mat/9605183): the introductory discussion of entropy, scale separation, typicality, initial conditions and recurrence. The later mathematical sections were not examined. The quotations from Thomson and Maxwell are taken from this paper.
- [Gottwald and Oliver (2009), "Boltzmann's Dilemma"](https://mids.ku.de/oliver/publications/SIR000613.pdf): the definition of the Kac ring and its reversibility and recurrence.
- [Wang and colleagues (2002), on small-system violations of the second law](https://pubmed.ncbi.nlm.nih.gov/12144431/): the abstract.
- [BaBar Collaboration (2012), time-reversal violation](https://arxiv.org/abs/1207.5832): the abstract.
