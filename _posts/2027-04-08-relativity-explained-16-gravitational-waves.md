---
title: "Relativity, Explained (16/20): Gravitational Waves"
date: 2027-04-08 05:55:02 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, gravitational-waves, ligo, gw150914, hulse-taylor, binary-pulsar, quadrupole, interferometer, einstein, series]
math: true
description: "Why general relativity has wave solutions, what a gravitational wave does, how a pair of orbiting masses makes one, and how one was detected. Linearising the field equations around flat spacetime gives an ordinary wave equation with waves that travel at the speed of light; counting the gauge freedom leaves two polarisations, called plus and cross, and the physical effect is a change in the distance between freely falling masses, of fractional size h. The article derives the quadrupole power formula for two orbiting masses, the shrinking orbit and the rising-frequency chirp, and compares the numbers with the first detection, GW150914: a change of about 4e-18 m in a 4 km arm, a two-site delay of 6.9 ms, and a chirp matching two black holes of about 36 and 29 solar masses. The indirect evidence from the Hulse-Taylor binary pulsar, where the measured orbital decay is 0.9983 of the predicted rate, is set beside the direct detection, and the evidence is laid out as what was measured, what was concluded and what it does not show by itself. Sixteenth of 20 articles, and the sixth and last of Part III."
---

**Where this sits:** Part III of IV - General relativity. This is article 16 of 20 in *Relativity, Explained*, and the sixth and last article of Part III. Article 14 gave the field equations, and article 15 took their spherical vacuum solution inward to the horizon. At the end of article 15 the evidence for black holes ended with a signal in two detectors, GW150914, and the step from that signal to a horizon was left for this article. The signal comes first here: what a gravitational wave is, and how the theory connects a wiggle in a detector to the motion of two masses 410 megaparsecs away.

![The four parts of the series as a row of boxes, with Part III, General relativity, highlighted, above a strip of twenty numbered cells with cell 16 highlighted.]({{ '/assets/pic/relativity-post-16-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part III, highlighted, covers articles 11 to 16; this is article 16, the last of the part. The grouping is this series' own._

The idea is old and the confirmation is recent. Einstein predicted waves in 1916, and according to the Nobel Committee's 2017 scientific background the 1916 paper contained "a regrettable error", a missing factor 2, which was corrected in 1918. The GW150914 paper adds that Einstein "understood that gravitational-wave amplitudes would be remarkably small" and that "until the Chapel Hill conference in 1957 there was significant debate about the physical reality of gravitational waves". The first direct detection was made on 14 September 2015. Three questions organise what follows. Why does the theory allow waves at all, and what are they made of? What would a wave do to a ruler, or to two mirrors? And how does a change in length of a few times $$10^{-18}$$ metres get read as two black holes merging?

## The setting and its conditions

- **Signature and units.** The metric has signature $$(-,+,+,+)$$, as in the earlier articles. Formulas show $$G$$ and $$c$$ where it helps. Carroll's lecture notes, the main source for the derivation, set $$c = 1$$, and this is said where it matters.
- **Weak field.** The metric is written as flat spacetime plus a small perturbation, $$g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$$ with $$\lvert h_{\mu\nu}\rvert \ll 1$$, and only terms linear in $$h$$ are kept. Everything in the derivation holds only while this is true. A merger of two black holes is not weak-field near its peak, and the article says where the linear treatment stops.
- **Far from the source.** The waves are treated as plane waves, which requires a distance from the source far larger than the wavelength. The detected signal had a wavelength of about 2000 kilometres at 150 Hz and a source at 410 megaparsecs, so this holds with a huge margin.
- **Slow motion.** The quadrupole formula below assumes the source's parts move slowly compared with $$c$$. It is used here for the inspiral, the long approach, and not for the merger.
- **Which observers.** The measurable effect is the change in distance between freely falling test masses. A single mass tells nothing, as shown below.
- **Sources read.** The derivation follows Carroll's lecture notes on general relativity, chapter 6. The detector, the data and the numbers come from the GW150914 discovery paper by the LIGO Scientific Collaboration and Virgo Collaboration, and the binary-pulsar numbers from the 2016 timing paper by Weisberg and Huang. The Nobel Committee's 2017 scientific background supplies the history and some orders of magnitude.
- **Constants.** $$G = 6.67430 \times 10^{-11}$$ m$$^3$$ kg$$^{-1}$$ s$$^{-2}$$, $$c = 299792458$$ m/s and $$GM_\odot = 1.32712440018 \times 10^{20}$$ m$$^3$$/s$$^2$$ are standard values and were not re-sourced.
- **Own calculations.** Every number labelled as computed here was produced in code and checked a second way, as listed in the section Checking the calculations.

## From the field equations to a wave

Take the field equations of article 14 and ask what they say when the geometry is nearly flat. Write $$g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$$ and define the trace-reversed perturbation

$$\bar h_{\mu\nu} = h_{\mu\nu} - \tfrac{1}{2}\,\eta_{\mu\nu}\,h, \qquad h = \eta^{\mu\nu} h_{\mu\nu}.$$

There is freedom in the choice of coordinates, and Carroll uses it to impose the harmonic gauge condition $$\partial^\mu \bar h_{\mu\nu} = 0$$. In that gauge the linearised field equations become Carroll's equation (6.22), written with $$c = 1$$ there,

$$\Box\, \bar h_{\mu\nu} = -\frac{16\pi G}{c^4}\, T_{\mu\nu}, \qquad \Box = -\frac{1}{c^2}\frac{\partial^2}{\partial t^2} + \nabla^2 .$$

In vacuum the right side is zero. Carroll's remark on the result is short: it "is simply the conventional relativistic wave equation". That is the whole origin of gravitational waves. The same equation that describes light in vacuum describes the perturbation of the metric, so disturbances of the metric travel at $$c$$.

### What a plane wave has in it

Look for a plane-wave solution $$\bar h_{\mu\nu} = \mathrm{Re}\,[\,C_{\mu\nu}\, e^{i k_\sigma x^\sigma}]$$. The wave equation forces the wave vector $$k$$ to be null, so $$\omega = c\,\lvert\mathbf{k}\rvert$$. A symmetric $$4\times 4$$ matrix $$C_{\mu\nu}$$ has 10 independent components, and the counting goes as follows, checked symbolically for this article:

1. The gauge condition $$k^\mu C_{\mu\nu} = 0$$ is four equations, which leaves 6 free components.
2. Gauge freedom is not used up. A further coordinate change by a harmonic function shifts $$C_{\mu\nu}$$ by $$k_\mu B_\nu + k_\nu B_\mu - \eta_{\mu\nu}\, k^\sigma B_\sigma$$ for any four numbers $$B_\mu$$, and the shifted matrix still satisfies the gauge condition. The calculation confirmed that this map has rank 4.
3. Four of the six components are therefore coordinate artefacts, which leaves 6 - 4 = 2 physical components. Carroll's count is the same: "two independent components".

For a wave moving along the $$z$$ axis, the surviving form is, in the transverse-traceless gauge that Carroll uses, with rows and columns $$(t,x,y,z)$$,

$$C_{\mu\nu} = \begin{pmatrix} 0&0&0&0 \\ 0&C_+&C_\times&0 \\ 0&C_\times&-C_+&0 \\ 0&0&0&0 \end{pmatrix}.$$

The two numbers $$C_+$$ and $$C_\times$$ are the two polarisations, called plus and cross. In this gauge the perturbation only has components in the plane perpendicular to the direction of travel, which is why gravitational waves are called transverse, and it is traceless. The word gauge is worth a second look, because the counting above is what it buys. Ten functions describe the metric perturbation, but four are different labellings of the same geometry and four more are tied up by the field equations, so a wave in empty space carries two. The statement is about the wave region far from the source, where there is no matter.

## What a wave does to two free masses

If the metric perturbation is $$C_+$$ times a cosine, what moves? Here a subtlety bites. In the transverse-traceless coordinates, a free test mass that starts at rest stays at the same coordinate position forever. Carroll puts it this way: "for any single particle we can find transverse traceless coordinates in which the particle appears stationary to first order" in the perturbation. A single particle therefore says nothing, and Carroll says so plainly: "It is certainly insufficient to solve for the trajectory of a single particle, since that would only tell us about the values of the coordinates along the world line."

What does change is the proper distance between two such particles, because the metric itself oscillates. For two particles held at fixed coordinate separation along $$x$$, the proper length is $$\sqrt{1 + h_{xx}}$$ times the coordinate length, which to first order is $$1 + \tfrac12 h_{xx}$$, and along $$y$$ it is $$1 - \tfrac12 h_{xx}$$. This is the same as the geodesic-deviation result in Carroll for slow particles, $$\ddot S^i = \tfrac12\, \ddot h_{ij}\, S^j$$, where $$S^i$$ is the separation vector. For the plus polarisation the consequence is, in Carroll's words, that "the test particles are only disturbed in directions perpendicular to the wave vector", and in that plane a ring of test masses is squeezed along one axis while it is stretched along the other, and then the opposite way half a cycle later. The cross polarisation does the same on axes rotated by 45 degrees.

![Two rows of three snapshots of a ring of free test masses hit by a wave travelling out of the page. Top row, the plus polarisation: the ring is an ellipse stretched horizontally when h is plus A, a circle when h is zero, and an ellipse stretched vertically when h is minus A. Bottom row, the cross polarisation: the same sequence on axes rotated by 45 degrees.]({{ '/assets/pic/relativity-post-16-polarizations.png' | relative_url }})
_The effect of a wave travelling out of the page on a ring of free test masses, for the two polarisations; the dashed circle marks the positions without the wave. The distortion is drawn with an amplitude of 0.35 so that it can be seen; real strains are about $$10^{-21}$$._

The size of the effect is the strain $$h$$, the fractional change in length. For two free masses a distance $$L$$ apart along $$x$$ the change in separation is $$\Delta L \approx \tfrac12 h L$$. A pair of arms at right angles responds with opposite signs, so the difference in arm lengths is $$\Delta L = h L$$, and this is the quantity the GW150914 paper uses.

A numerical example, computed for this article. With $$h = 10^{-21}$$, which is the peak strain reported for GW150914, and the 4 km arm length of the detectors, the differential change is $$\Delta L = hL = 4 \times 10^{-18}$$ m. The wavelength of the infrared laser light is 1064 nanometres, according to the paper, so the change is about $$4 \times 10^{-12}$$ of a wavelength. For scale, a proton's radius is about $$0.84 \times 10^{-15}$$ m, a standard value that was not re-sourced, so the arm-length change is about half a percent of it; this comparison is this article's illustration and not a statement from the sources.

Two limits apply. The relation $$\Delta L = h L$$ treats the arm as short compared with the wavelength, which holds here, since the ratio of 4 km to 2000 km is 0.002, and the paper uses the relation without further qualification. It also describes free masses. Objects held together by forces, such as a metre rule or a crystal, are not in free fall relative to each other, and the derivation above does not say what happens inside them. The paper calls the mirrors test masses and hangs them as the last stage of a multi-stage pendulum; whether a given suspension makes a mirror free at a given frequency is a question about the suspension and was not examined here.

## How a source makes a wave

The coupled equation, $$\Box\,\bar h_{\mu\nu} = -16\pi G\, T_{\mu\nu}/c^4$$ with matter on the right, is solved like the electromagnetic analogue, with a Green's function. The result for the far field, in the slow-motion approximation, is the quadrupole formula as the Nobel Committee's background writes it,

$$h^{TT}_{ij}(t, r) = \frac{2G}{c^4\, r}\,\frac{d^2 I^{TT}_{ij}}{dt^2}\Big\vert_{\text{retarded}}, \qquad I_{ij} = \int \rho\, x_i x_j \, d^3x \;\;(\text{up to a trace}),$$

where $$I_{ij}$$ is the second moment of the mass distribution, the retarded time accounts for the travel time of the signal, and the superscript TT picks out the transverse, traceless part. Conventions differ between sources: the quantity Carroll calls $$q_{ij}$$ carries an extra factor of 3 relative to this second moment, and the factor appears in the power formula, so the formulas from different sources have to be matched with care.

### Why the lowest multipole is the quadrupole

An oscillating electric charge distribution radiates through its dipole moment. The Nobel background gives the reason the gravitational analogue is higher: "energy conservation forbids monopole radiation, and momentum conservation forbids dipole radiation, leaving the quadrupole as the lowest multipole". The mass monopole is the total energy, which is constant, and the mass dipole's second time derivative is the net force on the system, which is zero for an isolated system. The first non-vanishing term is the quadrupole, which measures how the mass is stretched into an elongated shape and so depends on the second moment above.

### Two masses in orbit

Take two masses $$M$$ each on a circular orbit of radius $$r$$ about their common centre, with angular frequency $$\Omega$$. In the plane of the orbit the second moment is

$$I_{xx} = M r^2 (1 + \cos 2\Omega t), \quad I_{xy} = M r^2 \sin 2\Omega t, \quad I_{yy} = M r^2 (1 - \cos 2\Omega t).$$

Everything that varies does so at $$2\Omega$$, because the shape of a two-mass system is the same after half a turn. The gravitational wave frequency is twice the orbital frequency, a point the GW150914 paper uses when it quotes an orbital frequency of 75 Hz for a signal at 150 Hz. For an observer a distance $$R$$ away along the orbital axis the strain amplitude is, in the sympy calculation made for this article and in Carroll's text,

$$h = \frac{8\, G M\, \Omega^2 r^2}{c^4\, R}.$$

The power radiated, from Carroll and checked against the Nobel background's equivalent expression, is

$$P = \frac{128}{5}\,\frac{G}{c^5}\, M^2 r^4 \Omega^6 .$$

With Kepler's law for this pair, $$\Omega^2 = GM/(4 r^3)$$, it becomes

$$P = \frac{2}{5}\,\frac{G^4 M^5}{c^5\, r^5}.$$

Two symbolic routes gave the same expression, as noted below. The factor $$c^5/G = 3.63 \times 10^{52}$$ W is the natural unit of power in gravity. The Nobel background estimates that the peak power, reached when two black holes touch, is about $$c^5/G \sim 10^{52}$$ W whatever their masses, and then adds: "In reality, the radiated power is a few orders of magnitude lower, but still much higher than that of the combined light of all stars in the visible Universe." For an ordinary system, far from this limit, the power is tiny, which is why the effect is feeble.

### The orbit shrinks, and the pitch rises

The orbit loses energy equal to the power radiated. The total energy of the pair is $$E = -GM^2/(4r)$$. Setting $$dE/dt = -P$$ gives

$$\frac{dr}{dt} = -\frac{8}{5}\,\frac{G^3 M^3}{c^5\, r^3}, \qquad \tau = \frac{5\, c^5\, r_0^4}{32\, G^3 M^3},$$

where $$\tau$$ is the time until the separation would reach zero, in this leading-order model, starting from $$r_0$$. Because $$dr/dt$$ grows as the orbit tightens, the process accelerates. The frequency of the wave rises, and so does the amplitude. In terms of the gravitational-wave frequency $$f = \Omega/\pi$$, the model gives

$$\dot f = \frac{96}{5}\,\pi^{8/3}\left(\frac{G\mathcal{M}}{c^3}\right)^{5/3} f^{11/3}, \qquad \tau(f) = \frac{5}{256}\left(\frac{G\mathcal{M}}{c^3}\right)^{-5/3} (\pi f)^{-8/3},$$

and the combination $$\mathcal{M}$$ is the chirp mass, $$\mathcal{M} = (m_1 m_2)^{3/5}/(m_1 + m_2)^{1/5}$$. For two equal masses $$M$$ it equals $$M\,2^{-1/5}$$. The sympy calculation for this article confirmed that the equal-mass orbit, worked out above, reproduces the chirp-mass form of $$\tau(f)$$. For unequal masses the chirp-mass form is the one given in the GW150914 paper and the Nobel background, and was not re-derived here.

![Two stacked panels for a leading-order inspiral with chirp mass 30 solar masses, against time relative to the 150 Hz point. Top: strain relative to its value at 150 Hz, a sinusoid with rising amplitude and frequency between two dashed envelope curves, about 8.7 cycles in 0.167 seconds, with a note that the formula stops being valid at the right edge and that the merger and ringdown are not drawn. Bottom: the gravitational-wave frequency rising from 35 Hz to 150 Hz, steeply at the end.]({{ '/assets/pic/relativity-post-16-chirp.png' | relative_url }})
_The leading-order chirp for a chirp mass of 30 solar masses, computed for this article. The formula describes the inspiral only; near the merger it stops being valid, and the figure does not draw the merger or the ringdown._

### The numbers for GW150914

The GW150914 paper reports a chirp mass of about 30 solar masses in the detector frame, with component masses of 36 and 29 solar masses at the source and a redshift of about 0.09. A check made for this article: the source-frame chirp mass from 36 and 29 is 28.1 solar masses, and multiplying by $$1 + z = 1.09$$ gives 30.6, which matches. The total also balances, $$36 + 29 = 65$$ and $$62 + 3.0 = 65$$ solar masses, the 3.0 being the mass radiated.

With a detector-frame chirp mass of 30 solar masses the leading-order formulas, computed here, give:

| Frequency | Rate $$\dot f$$ | Time to merger $$\tau$$ |
|---|---|---|
| 35 Hz | 77 Hz/s | 0.170 s |
| 75 Hz | 1260 Hz/s | 0.022 s |
| 150 Hz | 16000 Hz/s | 0.0035 s |

From 35 Hz to 150 Hz the model has about 8.7 wave cycles in about 0.167 s. The GW150914 paper says that "over 0.2 s, the signal increases in frequency and amplitude in about 8 cycles from 35 to 150 Hz, where the amplitude reaches a maximum". These agree roughly. They are not the same calculation: the paper's numbers are rounded and describe the measured signal, and the leading-order formula is not valid near the merger.

Two more numbers fit. The paper bounds the total mass from the chirp mass, $$M \gtrsim 70$$ solar masses in the detector frame, and so the sum of the two Schwarzschild radii, $$2GM/c^2 \gtrsim 210$$ km. It adds that equal Newtonian point masses orbiting at 75 Hz, half the wave frequency, would be only about 350 km apart. Both values were computed here for 70 solar masses: Kepler's third law gives a separation of 347 km, and the Schwarzschild-radius sum is 207 km. The separation is only about 1.7 times the sum of the radii, so the pair was nearly touching. The paper draws the conclusion: "This leaves black holes as the only known objects compact enough to reach an orbital frequency of 75 Hz without contact."

The strain estimate from the quadrupole formula is less successful. Applying the amplitude formula above at the 150 Hz point gives about $$2.4 \times 10^{-21}$$, against a measured peak of $$1.0 \times 10^{-21}$$, so about a factor of 2.4 high. This is an order-of-magnitude agreement and no more, and two effects can be named: the formula assumes point masses far apart, whereas at this stage the separation is only about 1.7 times the sum of the Schwarzschild radii; and the amplitude depends on the angle between the orbit and the line of sight, which was taken as zero. Which of these accounts for the difference, or whether others contribute, was not worked out. The Nobel background gives an estimate of the maximum amplitude, reached when the two horizons just touch, as $$h \sim r_s / d$$, and notes that "the exact result is somewhat smaller". For $$r_s$$ of 70 solar masses and 410 megaparsecs, computed here, this is $$1.6 \times 10^{-20}$$, sixteen times the measured peak, so the measured value sits below it, as it should.

The energy balance is cleaner. The paper reports a peak power of about 200 solar masses times $$c^2$$ per second, which is $$3.6 \times 10^{49}$$ W, and the radiated 3.0 solar masses times $$c^2$$ is about $$5.4 \times 10^{47}$$ J. Their ratio is a time of 15 milliseconds, which fits a burst whose strongest part lasts a few cycles of a 150 to 250 Hz signal. The peak power is about $$10^{-3}$$ of $$c^5/G$$, which matches the Nobel background's "a few orders of magnitude lower".

The slow-motion formula has its limit here. When the two holes touch and merge, the speeds are a sizeable fraction of $$c$$ and the field is strong, so the linear treatment and the quadrupole formula are both outside their domain. The waveform the paper compares with the data comes from numerical solutions of the full field equations for that stage, together with analytic approximations for the inspiral; this article does not reproduce them.

## The first indirect evidence

Before 2015 there was evidence of a different kind: no wave was detected, but a system lost energy at the rate the theory predicted. The Hulse-Taylor pulsar, PSR B1913+16, is a radio pulsar orbiting another neutron star. The timing paper by Weisberg and Huang uses 9257 pulse arrival times over 35 years. It finds component masses of 1.438 and 1.390 solar masses, an orbital period of 0.322997 days and an eccentricity of 0.617. The orbit should shrink as energy is radiated away, and the period should decrease. The general-relativity prediction, from the Peters and Mathews formula that the paper gives as its Eq. 22, is

$$\dot P_b^{GR} = -\frac{192\pi}{5}\,\frac{G^{5/3}}{c^5}\left(\frac{P_b}{2\pi}\right)^{-5/3} \frac{1 + \frac{73}{24}e^2 + \frac{37}{96}e^4}{(1 - e^2)^{7/2}}\; m_1 m_2\,(m_1 + m_2)^{-1/3}.$$

The paper evaluates this at $$(-2.40263 \pm 0.00005) \times 10^{-12}$$ seconds per second. The same formula, evaluated for this article in plain Python from the masses, period and eccentricity quoted above, gives $$-2.4021 \times 10^{-12}$$, within 0.02 percent. A second route, through the circular-orbit power, the eccentricity enhancement factor and the orbital energy, gave the same number. The eccentricity matters a lot: the enhancement factor is 11.86, so a circular orbit with the same period and masses would decay about twelve times more slowly.

The observed value, after correcting for the acceleration of the Sun and the pulsar in the Galaxy, matches. The paper's abstract states that the orbital decay is $$0.9983 \pm 0.0016$$ of the general-relativity prediction, "thereby confirming the existence and strength of gravitational radiation as predicted by general relativity". The galactic correction is itself about 1 percent of the effect (the paper's raw value is $$-2.423$$ and the corrected one $$-2.398$$, in units of $$10^{-12}$$), so the 0.16 percent precision depends on how well that correction is known. A period that shrinks at $$2.4 \times 10^{-12}$$ s/s is 76 microseconds shorter after a year, a figure computed here from the rate and the number of seconds in a year.

The binary pulsar establishes that the energy is going somewhere, at the right rate. It does not detect a wave. The Nobel background draws the same line when it says that "indirect effects, however, have been demonstrated" for the case where waves had not yet been seen. A direct detection of a wave is a separate achievement.

## How an interferometer detects a wave

The detector is a Michelson-type interferometer: two perpendicular arms with a mirror at the end of each. Light from one laser is split into two beams, sent down both arms, reflected, and recombined. The paper describes the effect: "A passing gravitational wave effectively alters the arm lengths such that the measured difference is" $$\Delta L(t) = \delta L_x - \delta L_y = h(t)\, L$$. When the arms change length in opposite senses the recombined light changes in brightness.

The size of the effect on the light is the question. For one pass the phase shift between the beams is $$4\pi\,\Delta L/\lambda$$, which for $$\Delta L = 4 \times 10^{-18}$$ m and $$\lambda = 1064$$ nm is $$4.7 \times 10^{-11}$$ radians. The paper describes how the design multiplies this. Each arm contains a resonant cavity, "that multiplies the effect of a gravitational wave on the light phase by a factor of 300", and a power-recycling mirror raises the laser power in the arms. The paper says the light entering is 20 W and the power incident on the beam splitter is 700 W, and the arms hold about 100 kW. A rough own estimate of the resulting phase, ignoring the readout details, is 14 nanoradians: $$300 \times 4.7 \times 10^{-11}$$.

![Left: a schematic of a Michelson interferometer drawn as an L, with a laser of 1064 nm entering at the beam splitter, an arm x and an arm y each 4 km long with an extra mirror near the beam splitter forming a cavity, end mirrors, and a photodetector below the beam splitter whose output depends on the difference of the two arm lengths. Right: a logarithmic bar chart of lengths in metres comparing the arm length of 4e3 m, the laser wavelength of 1.064e-6 m, a proton radius of 8.4e-16 m and the arm-length change of 4e-18 m for a strain of 1e-21.]({{ '/assets/pic/relativity-post-16-detector.png' | relative_url }})
_One detector as a schematic, not to scale, and the arm-length change set against other lengths. The numbers are from the GW150914 paper and the calculations for this article._

### Noise, and why two sites

The signal must be found in noise that is orders of magnitude larger at most frequencies, and the paper lists the sources: seismic noise, thermal noise in the mirrors and suspensions, and shot noise in the light. The detector is isolated from ground motion by a stack of pendulums, and the paper says the isolation reaches "more than 10 orders of magnitude" above 10 Hz. Calibration is accurate to better than 10 percent in amplitude and 10 degrees in phase. Whether this is enough depends on the question asked. For detection the claim is a signal at a particular time, and for parameter estimation the uncertainty is carried into the results.

The two detectors, at Hanford in Washington state and Livingston in Louisiana, are about 3000 kilometres apart. Light takes about 10 milliseconds to cross that distance, so a wave arriving from any direction reaches both within 10 ms of each other. GW150914 reached Livingston first, 6.9 milliseconds before Hanford (the range quoted is 6.4 to 7.4 ms). A delay of 6.9 ms out of a maximum of 10 ms fixes the angle between the direction of arrival and the line joining the sites at about 46 degrees, in a calculation made here that takes the sites to be exactly 3000 km apart. A cone of directions remains, and the two detectors alone left a sky region of about 600 square degrees. The paper gives the purpose of the arrangement: "Gravitational-wave astronomy exploits multiple, widely separated detectors to distinguish gravitational waves from local instrumental and environmental noise, to provide source sky localization, and to measure wave polarizations."

The strain sensitivity also sets the reach. The paper states: "Because the detectors respond proportionally to gravitational-wave amplitude, at low redshift the volume of space to which they are sensitive increases as the cube of strain sensitivity." A detector twice as sensitive sees eight times the volume, which is why small improvements matter.

## From a noise bump to a claim

A strain signal that looks like the prediction is not yet a detection. The question is how often noise alone would produce something as strong, and the paper handles it with two kinds of search. The first is a matched-filter search against a bank of waveforms from general relativity, about 250,000 templates; the second makes no waveform assumption. The paper reports: "GW150914 is confidently detected by two different types of searches." The generic search, which uses no waveform model, ranked GW150914 as the strongest event of its entire search, with a false-alarm rate lower than 1 in 22,500 years, a probability below $$2 \times 10^{-6}$$ and a significance of 4.6 standard deviations. The template search found a rate lower than 1 in 203,000 years across its three search classes, a probability below $$2 \times 10^{-7}$$ and a significance above 5.1 standard deviations. A second, independent matched-filter analysis also detected the event.

The background in those searches is measured by sliding the data from one detector against the other by amounts too large for a real wave to account for, many times over. The paper explains why: "it is not possible to shield the detector from gravitational waves to directly measure a signal-free background", and the time shifts stand in for one. The template search's background, from about $$10^{7}$$ shifts, is equivalent to 608,000 years of data. The paper says the detection statistic of GW150914, 23.6, "is larger than any background event, so only an upper bound can be placed on its false alarm rate". That bound, with the factor of 3 for the three search classes, is one in 203,000 years. The second most significant event in the data had a false-alarm rate of about one per 2.3 years, so it was not a candidate for an astrophysical signal.

Two checks of the arithmetic were made for this article. The one-sided Gaussian tail beyond 5.1 standard deviations is $$1.7 \times 10^{-7}$$ and beyond 4.6 it is $$2.1 \times 10^{-6}$$, computed two ways; the second value is slightly above the paper's rounded "smaller than $$2 \times 10^{-6}$$", and the paper states the significance as above 4.6, which is consistent. The other check turns the rate bound into a probability over the observation time: 16 days against 203,000 years gives $$2.2 \times 10^{-7}$$, again close to the paper's "smaller than $$2 \times 10^{-7}$$". The last digit does not match, and the paper's exact live time and the handling of trials were not examined, so the difference is noted and not resolved.

The paper also looked for a boring explanation. About 105 auxiliary channels monitored the environment, and the paper reports that "exhaustive investigations of instrumental and environmental disturbances were performed, giving no evidence to suggest that GW150914 could be an instrumental artifact". The environmental fluctuations it measured were "too small to account for more than 6% of its strain amplitude".

### What the signal says about the source

With the detection in hand, the paper compares the data with waveforms from general relativity and reports parameters with 90 percent credible intervals. The results quoted in the abstract and tables are black holes of about 36 and 29 solar masses merging into one of about 62 solar masses, at a distance of about 410 megaparsecs, which is a redshift of about 0.09, and with about 3 solar masses radiated. The abstract's wording of the match is: "It matches the waveform predicted by general relativity for the inspiral and merger of a pair of black holes and the ringdown of the resulting single black hole." After the peak the signal fades in the way that fits "the damped oscillations of a black hole relaxing to a final stationary Kerr configuration".

The conclusions in the paper are specific: "These observations demonstrate the existence of binary stellar-mass black hole systems. This is the first direct detection of gravitational waves and the first observation of a binary black hole merger." Three further tests compared the signal with general relativity: whether the remnant mass and spin deduced from the early and the late signal agree, whether the inspiral phase coefficients fit, and whether a modified dispersion relation is needed. The paper's summary is that "all three tests are consistent with the predictions of general relativity in the strong-field regime of gravity". A related bound follows, a Compton wavelength of the graviton larger than $$10^{13}$$ km.

## Analogies and where they fail

**Ripples in spacetime, like waves on a pond.** The pond picture is useful for the travelling-disturbance part and misleading in two ways. A pond wave is a displacement of water, and a gravitational wave is not a displacement of anything; it is a time-dependent metric, felt as a changing distance between free masses. And a pond has a surface, while the wave here spreads through three dimensions, with a strain that falls as $$1/r$$, as the quadrupole formula shows.

**Space stretches, so everything stretches.** The derivation gives a change in proper distance between free test masses. It does not say that a ruler, an atom or the Earth stretches by the same fractional amount, because bound objects are held together by forces that the derivation did not include. The detectors measure the distance between mirrors, which are suspended and treated as free in the paper's analysis.

**A gravitational wave is gravity's version of light.** Some properties are shared: speed $$c$$, transverse oscillation, two polarisations. The differences are structural. Radiation from a changing electric dipole is the lowest order for light, and the lowest order for gravity is the quadrupole, for the conservation reasons given above. The effect on matter also differs: light pushes charges, and a gravitational wave changes the geometry between free masses.

**The chirp is the sound of a collision.** The signal is within the audio range, and it is possible to play it as sound. The rising pitch is the frequency evolution in the formula above. Nothing is heard in space, and the rendering is a choice of display and not a property of the wave.

## What this article does not settle

- **The merger itself.** The linear treatment fails there, and the waveform comes from numerical solutions of the full equations. They are not worked out here.
- **Energy carried by the wave.** The power formula was taken from the sources and verified against a second source and a symbolic calculation, but the definition of gravitational-wave energy in a curved background, which raises subtle questions, was not derived.
- **Other sources.** Mergers involving neutron stars, continuous waves from spinning stars and a background from the early Universe were not examined.
- **Precision tests.** One event at one signal-to-noise ratio constrains deviations from general relativity only so far. The three tests are consistent with the theory and do not prove it.
- **The horizon.** The signal is consistent with a ringdown of a black hole. It does not image a horizon, and the claim that the objects were black holes rests on their masses, their compactness and the waveform together.

![A table with three rows and four columns. Rows: the orbit of the binary pulsar PSR B1913+16, the LIGO detection GW150914, and the consistency checks in the GW150914 paper. Columns: observation, what was measured, what the source concludes, and what it does not show on its own.]({{ '/assets/pic/relativity-post-16-evidence.png' | relative_url }})
_Evidence for gravitational waves as read from the sources: what was measured, what the source concludes, and what it does not show on its own. The last column is this series' own reading._

## Checking the calculations

Each numerical claim attributed to this article's own computation was produced in code and checked a second way.

- **Plane-wave counting.** A symbolic calculation confirmed that the harmonic-gauge condition leaves 6 components, that the residual gauge map has rank 4, and that the shifted matrix still satisfies the gauge condition: 6 - 4 = 2.
- **Quadrupole power.** A symbolic calculation reproduced $$P = \tfrac{128}{5} G M^2 r^4 \Omega^6 / c^5$$ from the second moment of two orbiting masses, and with Kepler's law gave $$\tfrac{2}{5} G^4 M^5/(c^5 r^5)$$. Carroll's own form, with his factor-3 definition of the moment and a prefactor of $$G/45$$, gave the same result. Using his moment in a formula with prefactor $$G/5$$ gives a result nine times too large; the mismatch was found by the check, and is a reminder to match conventions before comparing formulas.
- **Strain amplitude and orbit decay.** The strain amplitude $$8GM\Omega^2 r^2/(c^4 R)$$ and the decay time $$\tau = 5 c^5 r_0^4/(32 G^3 M^3)$$ were derived symbolically, and the decay time agrees with the chirp-mass form for equal masses.
- **Proper length.** A series expansion confirmed that $$\sqrt{1 \pm h}$$ is $$1 \pm h/2$$ to first order, and that two points along the 45-degree axis under the cross polarisation are separated by a factor of $$1 + h_\times$$ before the square root.
- **Strain and phase.** $$\Delta L = hL = 4 \times 10^{-18}$$ m for $$h = 10^{-21}$$ and $$L = 4000$$ m, and the phase $$4\pi\Delta L/\lambda$$ for 1064 nm, were computed in plain Python, as were the wavelengths at 150 Hz and 35 Hz, and the two-site delay geometry.
- **Chirp numbers.** The leading-order chirp rates, times to merger and the count of 8.7 cycles from 35 to 150 Hz came from the closed forms, and the cycle count was also obtained by numerical integration.
- **GW150914 bookkeeping.** The source-frame chirp mass of 28.1 solar masses, 30.6 after the redshift factor, the mass sums 65 and 65, the separation of 348 km at 75 Hz, the Schwarzschild-radius sum of 209 km, the 15 ms energy time and the Gaussian tails were computed in plain Python, with the Gaussian tails obtained both from the complementary error function and by numerical integration.
- **Hulse-Taylor.** The Peters and Mathews expression, evaluated from the quoted masses, period and eccentricity, gave $$-2.4021 \times 10^{-12}$$ by two routes, against the paper's $$-2.40263 \times 10^{-12}$$.

The scripts and their output are kept with the series working files. Where the independent check differed from the source, as for the significance in the last digit and for the estimated strain, the difference is stated in the text.

## What the sources support

- **The wave equation.** Carroll's notes give the linearised equation and its vacuum form, the null wave vector, the two independent components and the effect on test particles.
- **The quadrupole formula and the lowest order.** The Nobel Committee's background gives the formula and the conservation arguments for why there is no monopole or dipole radiation.
- **The binary pulsar.** The Weisberg and Huang timing paper gives the masses, the period decay and the ratio of 0.9983 to the prediction.
- **The detection.** The GW150914 paper gives the detector design, the noise and calibration, the two searches, the significance, the parameters and the three tests.
- **History.** The Nobel background gives Einstein's early error and its correction, and the GW150914 paper's introduction notes the debate over physical reality that continued until the 1950s.
- **Not supported by these sources.** Statements about what bound objects do in a wave, about the sound analogy and about the strain estimate's disagreement are this article's own reasoning, and are marked where they appear.

## Scope

This article covers linearised gravity around flat spacetime, the quadrupole formula for a slowly moving source, one binary-pulsar test and the first direct detection. It does not cover the numerical-relativity waveform, the full signal-processing pipeline, later detections or the detectors planned for the future. It does not claim that the theory is proven. The evidence read here is consistent with general relativity and does not contradict it, in one binary pulsar and one merger. The next article turns from the sky to the technology that uses relativity every day: the timing corrections in satellite navigation, which combine the special and general effects of articles 5 to 13 in one working system.

## Sources

- Carroll, S. M. [Lecture Notes on General Relativity](https://arxiv.org/abs/gr-qc/9712019), chapter 6, Weak fields and gravitational radiation.
- LIGO Scientific Collaboration and Virgo Collaboration (2016). [Observation of Gravitational Waves from a Binary Black Hole Merger](https://arxiv.org/abs/1602.03837), Physical Review Letters 116, 061102.
- Weisberg, J. M. and Huang, Y. (2016). [Relativistic Measurements from Timing the Binary Pulsar PSR B1913+16](https://arxiv.org/abs/1606.02744), The Astrophysical Journal 829, 55.
- Nobel Committee for Physics (2017). [Scientific Background on the Nobel Prize in Physics 2017: The Laser Interferometer Gravitational-Wave Observatory and the First Direct Observation of Gravitational Waves](https://www.nobelprize.org/uploads/2018/06/advanced-physicsprize2017.pdf).
