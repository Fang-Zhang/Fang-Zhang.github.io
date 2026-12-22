---
title: "Time: What We Know and What We Don't (2/24): How Do We Measure Time?"
date: 2027-06-15 05:55:01 +1200
categories: [Science, Physics]
tags: [time, physics, philosophy, clocks, measurement, series]
description: "A clock is a physical process that is counted and compared with others. This article follows the second from the turning Earth to the caesium atom, asks how anyone can know that one clock is better than another, and separates what precision settles from what it leaves open."
---

**Where this sits:** Part I of VI - What Do We Mean by Time? This is article 2 of 24 in *Time: What We Know and What We Don't: Physics, Philosophy, Memory, and the Experience of Time*. Article 1 separated four questions about order, duration, change and the present. This one takes up duration where it has been answered most precisely: measurement.

![Six boxes naming the six parts of the series, with Part I highlighted, above twenty-four numbered cells with cell 2 highlighted.]({{ '/assets/pic/time-what-we-know-post-2-stage.png' | relative_url }})
_Part I, article 2 of 24._

## A clock is a process that gets counted

Water drips from a vessel. A shadow crosses a mark. A pendulum swings, a crystal of quartz vibrates, an atom responds to radiation of a particular frequency. Each can serve as a clock when something in it can be counted or read off and compared with something else.

The [US National Institute of Standards and Technology (NIST) account of early clocks](https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-early-clocks) calls the history of timekeeping a search for ever more consistent actions or processes to regulate the rate of a clock. It mentions obelisk shadows and water clocks, one of the oldest found in the tomb of an Egyptian pharaoh buried around 1500 BCE. The [account of mechanical and quartz clocks](https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-revolution) reports that Christiaan Huygens's first pendulum clock of 1656 erred by less than a minute a day, and his later refinements by less than ten seconds.

An error of ten seconds a day raises an awkward question. Ten seconds compared with what?

## Comparison comes first

No instrument displays its own error. What can be observed is the difference between two readings.

Suppose, as an invented example, that clock B gains two seconds on clock A every day. That fact alone does not say whether B is fast or A is slow. A third clock, C, built on a different principle, helps. If A and C stay together while B drifts away, the economical conclusion is that B is the one at fault.

![Two plots of hypothetical clock differences. On the left, the difference between clocks B and A grows by two seconds a day. On the right, a third clock C stays level with A while B diverges.]({{ '/assets/pic/time-what-we-know-post-2-three-clocks.png' | relative_url }})
_Invented readings, not data. Agreement between two clocks makes the third the likely outlier, but cannot exclude a fault that the two share._

The conclusion is reasonable and still fallible. A and C might both respond to temperature, and drift together. Confidence grows when many clocks of different design agree, when the physics of each is understood well enough to predict its disturbances, and when those predictions survive testing.

Henri Poincare pressed the point further in [The Measure of Time](https://en.wikisource.org/wiki/The_Measure_of_Time), a chapter of *The Value of Science*. There is no direct intuition that two intervals are equal, since one cannot be laid beside the other. A rule has to be chosen. Astronomers took successive rotations of the Earth to be equal, yet also suspected that the tides were slowing those rotations, and justified the correction by appeal to Newton's law and the conservation of energy. Poincare concluded that time is in effect defined so that "the equations of mechanics may be as simple as possible", and that "there is not one way of measuring time more true than another; that which is generally adopted is only more convenient."

This is a substantial philosophical position, often called conventionalism, and it is not the only one. Convenience here is far from free choice: a definition that made the laws of physics erratic would be badly inconvenient. A more realist reading says that simple laws are evidence that the chosen clock tracks a duration that was there all along. The [Stanford Encyclopedia of Philosophy entry on measurement](https://plato.stanford.edu/entries/measurement-science/) describes a further line, associated with Hasok Chang, in which the concept of a quantity and the standard for measuring it develop together, each round correcting the last. On that view the apparent circle, needing a good clock to test the theory and the theory to judge the clock, is real but not vicious.

## The second moves from the sky to the atom

For most of history the obvious standard was overhead. Before 1960 the second was [1/86 400 of the mean solar day](https://www.bipm.org/en/history-si/second). Measurements showed that irregularities in the Earth's rotation made this unsatisfactory.

In 1960 the standard moved from the Earth's spin to its orbit: the second became [a stated fraction of the tropical year for 1900](https://www.bipm.org/en/committees/cg/cgpm/11-1960/resolution-9). In 1967 it moved to the caesium atom. In the [current wording](https://www.bipm.org/en/si-base-units/second), adopted in 2018, the frequency of a particular transition in an undisturbed caesium-133 atom is fixed at exactly 9 192 631 770 hertz. Equivalently, one second is that many periods of the corresponding radiation.

![A sequence of four stages for the second: the Earth's rotation before 1960, the Earth's orbit in 1960, the caesium atom in 1967, and optical transitions as a future candidate with a proposal sought for 2030.]({{ '/assets/pic/time-what-we-know-post-2-standards.png' | relative_url }})
_Changes of standard. The optical stage is a possibility under study, not an adopted definition._

The rotation of the Earth did not stop mattering; it changed from the standard into something measured. A [study of eclipse and occultation records from 720 BC to AD 2015](https://pubmed.ncbi.nlm.nih.gov/28119545/) by Stephenson, Morrison and Hohenkerk found that the length of the mean solar day has increased at an average rate of 1.8 milliseconds per century, with fluctuations over decades and centuries on top of the trend.

A millisecond sounds negligible. It is not, because the differences accumulate day after day. The curve below is an idealised calculation, not the study's reconstruction: with a steady change at that rate, a clock counting uniform seconds and a count of rotations would differ by about 0.91 hours over ten centuries and 3.7 hours over twenty.

![A curve rising quadratically: accumulated offset of about 0.23 hours over 5 centuries, 0.91 hours over 10 and 3.7 hours over 20.]({{ '/assets/pic/time-what-we-know-post-2-day-length.png' | relative_url }})
_Arithmetic from a constant 1.8 ms per century. The real rotation also fluctuates._

## One definition, many clocks

A definition is not yet a clock. Laboratories must build devices that realise it, correcting for the ways in which real atoms are disturbed. The [International System of Units brochure](https://www.bipm.org/en/publications/si-brochure) also states that the second so defined is a unit of proper time in the sense of general relativity: roughly, time as read by a clock where that clock is. Signals from clocks in different places have to be corrected for relativistic effects before they are combined.

Nor does any single device keep world time. The [2020 time report of the International Bureau of Weights and Measures (BIPM)](https://www.bipm.org/documents/20126/59466374/6_establishment_TAR20.pdf) describes data from about 450 atomic clocks at more than 80 timing centres. An algorithm forms a weighted average, which is then steered using the most accurate frequency standards to give International Atomic Time, TAI. Coordinated Universal Time, UTC, runs at the same rate and differs from it by a whole number of seconds.

![Five boxes joined by arrows: the definition of the second, about 450 atomic clocks, the averaged atomic time scale TAI, UTC, and civil time.]({{ '/assets/pic/time-what-we-know-post-2-chain.png' | relative_url }})
_From a definition to civil time, simplified. The time in daily use is computed and agreed, not read from one master instrument._

Those whole seconds were the way UTC was kept close to the Earth's rotation: an occasional leap second was inserted. In 2026 the General Conference on Weights and Measures [decided to make UTC continuous from 20 May 2027](https://www.bipm.org/en/cgpm-2026/resolution-5), allowing the difference from rotational time to grow as large as one hour. The resolution cites the needs of transport, energy, telecommunications and space systems. No experiment could have dictated this choice. Physics supplies the rate of the atomic seconds and astronomy the angle of the Earth; how closely civil time should follow the second of these is a decision about what clocks are for.

## Better than the definition

Two properties of a clock are easily run together. [NIST describes](https://www.nist.gov/news-events/news/2025/07/nist-ion-clock-sets-new-record-most-accurate-clock-world) accuracy, expressed as systematic uncertainty, as how close a clock comes to an ideal value, and stability as how efficiently it reaches a given statistical precision. A clock can be very steady and steadily wrong.

Optical clocks count transitions at far higher frequencies than the microwave transition in caesium, dividing each second more finely. In 2025 [Marshall and colleagues reported](https://arxiv.org/abs/2504.13071) an aluminium-ion clock with a fractional frequency uncertainty of 5.5 parts in 10 to the 19th power. For a sense of scale only, that fraction of one second per second would take more than fifty billion years to add up to a second. It does not mean that any machine has run, or will run, that long.

How can a clock be judged better than the definition of the second? Its absolute frequency in hertz cannot be known more sharply than caesium allows, since caesium fixes the hertz. But its own disturbances can be evaluated, and it can be compared with other optical clocks as a ratio of frequencies, with no caesium in between. The General Conference noted in 2026 that [the best optical standards surpass what current realisations of the definition achieve by a factor of up to 100](https://www.bipm.org/en/cgpm-2026/resolution-4). It also noted that there is no consensus yet on which atom or group of atoms should replace caesium, and that some comparisons between optical standards show noticeable inconsistencies. It asked for a proposal to be brought in 2030. Precision has not removed the need to check clocks against one another.

At this level the location of a clock becomes visible. General relativity predicts that a clock higher in the Earth's gravity runs slightly faster than one below. In 2022 [Bothwell and colleagues resolved the effect across a cloud of strontium atoms about a millimetre in size](https://arxiv.org/abs/2109.12238). The expected size near the Earth's surface is about 1.09 parts in 10 to the 19th per millimetre of height. Scaled to one metre over a year, by simple arithmetic, that is a little over three billionths of a second.

Neither of two such clocks is broken. They give different elapsed times because elapsed time depends on where and how a clock has travelled. A shared time scale is therefore built by correcting readings to an agreed reference, not by expecting all clocks to agree unaided. Articles 5 and 6 take up why.

## What measurement does and does not tell

Fairly firm: physical processes can be compared with extraordinary consistency. Atomic frequencies are far steadier than the rotation of the Earth. Differences predicted by relativity show up between clocks and have to be taken into account.

Open or under way: which optical standard should define the second, and how to resolve the discrepancies among candidates. Disputed in philosophy: whether equality of durations is a fact that good clocks discover, a convention justified by the simplicity it brings, or something refined jointly with the theory that uses it.

Outside what a clock reading alone can establish: whether time passes, whether the past still exists, and why a particular hour felt long. A clock relates one process to another. It does so superbly, and the relation is the thing measured.

One further assumption has been at work throughout. Every clock here is something changing: dripping, swinging, oscillating. That shows how time is measured by change. Whether time needs change in order to exist is a separate question, and the next article asks it.

## Sources and how far they were read

- NIST, [early clocks](https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-early-clocks) and [mechanical and quartz clocks](https://www.nist.gov/pml/time-and-frequency-division/popular-links/walk-through-time/walk-through-time-revolution): the passages used here. Both are archived historical pages.
- [Poincare, The Measure of Time](https://en.wikisource.org/wiki/The_Measure_of_Time), English translation: the passages on equal durations, the Earth's rotation and the definition of time.
- [Stanford Encyclopedia, Measurement in Science](https://plato.stanford.edu/entries/measurement-science/): the passages on the coordination of concepts and standards. Chang's work is reported as summarised there.
- BIPM: [history of the second](https://www.bipm.org/en/history-si/second), [the 1960 resolution](https://www.bipm.org/en/committees/cg/cgpm/11-1960/resolution-9), [the current definition](https://www.bipm.org/en/si-base-units/second), [SI brochure](https://www.bipm.org/en/publications/si-brochure) (passage on the second), [TAI and UTC, 2020](https://www.bipm.org/documents/20126/59466374/6_establishment_TAR20.pdf), and 2026 resolutions [4](https://www.bipm.org/en/cgpm-2026/resolution-4) and [5](https://www.bipm.org/en/cgpm-2026/resolution-5).
- [Stephenson, Morrison and Hohenkerk, 2016](https://pubmed.ncbi.nlm.nih.gov/28119545/): abstract only.
- [NIST news on the aluminium-ion clock](https://www.nist.gov/news-events/news/2025/07/nist-ion-clock-sets-new-record-most-accurate-clock-world) and [the paper's preprint](https://arxiv.org/abs/2504.13071): the news text and the abstract.
- [Bothwell and colleagues](https://arxiv.org/abs/2109.12238): the summary, introduction and passages reporting the uncertainty and expected gradient.
