---
title: "Time: What We Know and What We Don't (13/24): How Does the Brain Tell Time?"
date: 2027-06-21 05:55:00 +1200
categories: [Science, Neuroscience]
tags: [time, neuroscience, timing, perception, brain, series]
description: "The brain times events from microseconds to days, and no known single clock covers that range. Several mechanisms are on the table, with very different kinds of evidence behind them."
---

**Where this sits:** Part IV of VI - How the Brain Experiences Time. This is article 13 of 24 in *Time: What We Know and What We Don't: Physics, Philosophy, Memory, and the Experience of Time*. Part III asked what time and the future are. Part IV changes the subject: whatever time is, how does a nervous system keep track of intervals? This article starts with the mechanisms.

![Six boxes naming the six parts of the series, with Part IV highlighted, above twenty-four numbered cells with cell 13 highlighted.]({{ '/assets/pic/time-what-we-know-post-13-stage.png' | relative_url }})
_Part IV, article 13 of 24._

Clap along to a song, wait for a slow traffic light to change, grow sleepy late in the evening. All three depend on timing. It is tempting to picture one clock somewhere in the head, read off by whatever needs it. The evidence gives little reason to believe in such a device, although it has not yet delivered a complete replacement.

## One word, many jobs

The range is enormous. Locating a sound can depend on differences in its arrival at the two ears measured in millionths of a second. Daily rhythms run over about twenty-four hours. A review by [Joseph Paton and Dean Buonomano](https://pmc.ncbi.nlm.nih.gov/articles/PMC5962026/) states that the daily clock's molecular feedback loops are entirely independent of the machinery that detects those tiny delays between the ears.

![Three boxes ordered by duration: microseconds for sound localization, tens of milliseconds to tens of seconds for speech and movement, and about a day for the circadian clock.]({{ '/assets/pic/time-what-we-know-post-13-scales.png' | relative_url }})
_Three examples of biological timing. The middle range is the subject of most of this article._

The daily clock is the clearest case of something that deserves the name. In mammals the principal pacemaker is a small structure in the hypothalamus, the suprachiasmatic nucleus. According to a [review by Michael Hastings and colleagues](https://pubmed.ncbi.nlm.nih.gov/29934559/), it is needed for daily rhythms of behaviour, grafts of it can restore them, and it keeps cycling when isolated. It also coordinates cellular clocks elsewhere in the body, so even here "one clock" means a leader among many.

Does that pacemaker also time a few seconds? [Penelope Lewis and colleagues](https://pubmed.ncbi.nlm.nih.gov/12932811/) trained fourteen mice to estimate a ten-second interval and then damaged the nucleus. Six became behaviourally arrhythmic. The study found no significant change in timing performance, and concluded that measuring ten seconds requires neither a working circadian pacemaker nor daily behavioural rhythm. This does not say that time of day never affects short judgments. It says the daily clock is not what counts the seconds.

## Three ways to build a timer

For intervals from a fraction of a second to many seconds, it helps to separate three kinds of model.

![Three schematic graphs: a step count rising with regular pulses, two firing-rate ramps reaching a threshold at different times, and five cells active one after another.]({{ '/assets/pic/time-what-we-know-post-13-models.png' | relative_url }})
_Conceptual illustrations. None of these curves is a recording._

**Count pulses.** A pacemaker emits ticks, an accumulator counts them, and the count is compared with a remembered value. This resembles a stopwatch. Its best-known version, scalar expectancy theory, has been valuable in guiding behavioural research. One regularity it addresses is that the spread of timing errors tends to grow in proportion to the interval being timed. Paton and Buonomano note that this rule is robust but not universal, and judge that there is "very little biological support for the standard pacemaker-accumulator models." A model can describe behaviour well without the brain containing its parts.

A related proposal replaces one pacemaker with many oscillators running at different periods, with neurons in the striatum, a structure deep in the brain, detecting when particular ones coincide. The same review finds little evidence that this is the mechanism. That criticism does not extend to all oscillations: rhythmic circuits plainly help time repeated movements such as walking and breathing.

**Ramp to a threshold.** Some neurons raise or lower their firing steadily. The level then indicates how much time has passed, and a steeper or shallower slope produces a shorter or longer interval. Such activity has been recorded in many brain areas during timing tasks.

**Follow a changing pattern.** In a "population clock", time is carried by which combination of neurons is active. Like ripples spreading on a pond, the state of the network now reflects how long ago something disturbed it. Nothing needs to count. The price is that a pattern has no built-in ruler: a reader must have learned which state corresponds to which interval.

These are not exclusive. A changing population pattern can drive a ramping readout, and different circuits may solve different problems in different ways.

## A test a stopwatch should pass

A stopwatch can be reset. If an irrelevant sound comes before the interval of interest, a stopwatch can simply start again. A network still reverberating from the earlier sound cannot return to rest on command.

[Uma Karmarkar and Dean Buonomano](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857310/) turned this difference into an experiment. Listeners judged whether the gap between two tones was shorter or longer than a standard. On some trials an extra tone came first, either at a fixed lead time or at a varying one.

![Three tone timelines: two tones alone, an extra tone at a fixed lead time, and an extra tone at a varying lead time. A summary says the varying tone impaired judgments of 100 millisecond gaps but not 1000 millisecond gaps.]({{ '/assets/pic/time-what-we-know-post-13-reset.png' | relative_url }})
_The design and main result, redrawn in simplified form._

With a target of 100 milliseconds, the varying extra tone made discrimination markedly worse. The threshold, the difference listeners needed in order to tell intervals apart reliably, was about 46 milliseconds, compared with roughly 20 percent of the target, or about 20 milliseconds, for two tones alone. With a target of one second, the varying tone had no such effect.

This is what a state-dependent network, one that reads time from its own changing state, predicts for short intervals, and it is awkward for a simple resettable stopwatch. It is not a direct observation of network states, and it does not rule out every clock model that could be given similar reset limits. It also suggests that 100 milliseconds and one second may not be handled alike.

## Looking inside the circuits

Recording activity that changes with time is not enough. Movements and expectations also change with time, so a neural signal can track elapsed time without being used to judge it. A stronger test changes the circuit and watches the judgment.

[Tiago Monteiro and colleagues](https://pubmed.ncbi.nlm.nih.gov/37443279/) cooled or warmed the striatum of rats performing tasks that required sorting durations into categories. Cooling stretched out the pattern of neural activity and the pattern of the animals' time judgments; warming compressed both. Movement was not affected in the same way. The authors conclude that the pace of striatal activity sets the speed of a hidden process used to guide choices.

Chemistry matters too. [Sofia Soares and colleagues](https://pubmed.ncbi.nlm.nih.gov/27940870/) measured and manipulated dopamine neurons in mice judging intervals. Briefly activating them slowed the animals' time estimates, and briefly inhibiting them sped the estimates up. That shows these neurons can influence judgments of duration. It does not make them a clock, and it does not by itself explain why an hour can feel long to a person.

## Special machinery or general property?

The larger argument is about architecture. **Dedicated** models hold that some circuits are specialised for representing duration and serve many tasks. **Intrinsic** models hold that ordinary neural circuits can time things through their own changing activity, wherever the information is being processed.

Paton and Buonomano argue for the intrinsic view and draw an analogy with space: the brain has many spatial maps rather than one area for "where". Their claim still allows some areas to be specialised for some kinds of timing.

[Richard Ivry and John Schlerf](https://pmc.ncbi.nlm.nih.gov/articles/PMC4335014/) are more cautious. They find intrinsic models neurally plausible, but point out that such models must explain what different precise timing tasks have in common, in behaviour and in the brain. They also note that some distortions taken to show local timing might instead come from non-temporal influences, such as attention or sensory processing, which matter whatever does the timing. Their 2008 article predates some of the experiments above, but one caution carries over: influencing a time judgment is not the same as generating the measure of time.

![A table comparing lesion, behavioural, circuit manipulation and modelling evidence, with what each example supports and what it does not show.]({{ '/assets/pic/time-what-we-know-post-13-evidence.png' | relative_url }})
_A summary by this article. Each kind of evidence answers a narrower question than where the clock is._

## What can be said

- No known single clock covers all of the brain's timing. The daily pacemaker is real, yet the mouse study above indicates that it is not needed for timing ten seconds.
- The plain pacemaker-and-counter model is a useful description of much behaviour with weak biological support.
- Changing population activity is a serious mechanism with experimental support, including causal evidence in the rat striatum. How far it generalises is open.
- Which tasks share circuits, and how much is specialised, remains disputed.

None of this settles what time is, and timing an interval is not the same as feeling it. A response can be well timed without that showing how long the interval felt. The next article turns to the feeling: why a stretch of time sometimes seems to crawl, and why the answer can depend on when the question is asked.

## Sources and how far they were read

- [Paton and Buonomano, 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC5962026/): the opening, the sections distinguishing kinds of models and tasks, passages on striatal population activity and motor timing models, and the conclusions.
- [Karmarkar and Buonomano, 2007](https://pmc.ncbi.nlm.nih.gov/articles/PMC1857310/): abstract, introduction, the simulation and reset task passages, and part of the discussion.
- [Ivry and Schlerf, 2008](https://pmc.ncbi.nlm.nih.gov/articles/PMC4335014/): abstract, passages on local versus dedicated timing, and future directions.
- [Hastings and colleagues, 2018](https://pubmed.ncbi.nlm.nih.gov/29934559/): the opening passage available on PubMed.
- [Lewis and colleagues, 2003](https://pubmed.ncbi.nlm.nih.gov/12932811/), [Soares and colleagues, 2016](https://pubmed.ncbi.nlm.nih.gov/27940870/) and [Monteiro and colleagues, 2023](https://pubmed.ncbi.nlm.nih.gov/37443279/): abstracts only.
