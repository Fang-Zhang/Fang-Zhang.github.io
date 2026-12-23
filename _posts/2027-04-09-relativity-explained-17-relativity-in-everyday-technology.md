---
title: "Relativity, Explained (17/20): Relativity in Everyday Technology"
date: 2027-04-09 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, special-relativity, gps, atomic-clocks, sagnac-effect, time-dilation, navigation, einstein, series]
math: true
description: "How satellite navigation uses special and general relativity, with the frames, the numbers and the limits of the claim. A position comes from four signal travel times and an unknown receiver clock offset. An orbiting clock runs slow by 7.2 microseconds per day because of its speed and fast by 45.8 because it sits higher in Earth's potential, a net of 38.6 microseconds per day, which is why GPS satellite clocks are set 4.5674 millihertz low before launch. A satellite on an eccentric orbit adds a periodic term of up to 23 nanoseconds, and the rotation of Earth during a 67 millisecond signal flight moves a receiver by tens of metres. The article derives each term from the weak-field metric, checks the numbers by two routes, runs a toy four-satellite position fix to show which effects move the position and which are absorbed by the receiver clock, and sets the evidence (a 1977 satellite clock, the TOPEX receiver, a 1984 around-the-world Sagnac experiment) beside what it does not show. Seventeenth of 20 articles, and the first of Part IV."
---

**Where this sits:** Part IV of IV - Evidence, interpretation and open questions. This is article 17 of 20 in *Relativity, Explained*, and the first article of Part IV. Parts II and III built the pieces: moving clocks run slow (article 5), a clock deeper in a gravitational potential runs slow (article 13), and light travels at $$c$$ in an inertial frame (articles 2 and 4). This article puts all three in one working system, satellite navigation, and asks which of the effects matter, how large each one is, and what it means to say that the system "uses" relativity.

![The four parts of the series as a row of boxes, with Part IV, Evidence, interpretation and open questions, highlighted, above a strip of twenty numbered cells with cell 17 highlighted.]({{ '/assets/pic/relativity-post-17-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part IV, highlighted, covers articles 17 to 20; this is article 17. The grouping is this series' own._

The usual one-line version is that GPS satellite clocks run fast by 38 microseconds per day because of relativity, and that without a correction the system would drift by kilometres. The first half is a measured and calculated fact. The second half is true in one sense and misleading in another, and the difference is the most useful thing the system has to teach. Three questions organise what follows. How does a receiver turn signal times into a position, and why does the answer depend on a clock? How much does an orbiting clock differ from a clock on the ground, and why are there two effects with opposite signs? And which corrections change the computed position, which only change the computed time, and which are absorbed without anyone noticing?

## The setting and its conditions

- **Frames.** Two frames appear. The *earth-centred inertial* frame (ECI) does not rotate and is freely falling with Earth; the speed of light is $$c$$ in it and signals travel in straight lines at that speed. The *earth-centred earth-fixed* frame (ECEF) rotates with Earth at $$\omega_E = 7.2921151467 \times 10^{-5}$$ rad/s, which is the frame in which receivers on the ground are at rest and in which satellite positions are broadcast. Ashby's review of relativity in GPS states the design decision: users are almost all at fixed places on the rotating Earth, so the satellite orbits are broadcast in an earth-fixed frame.
- **Weak field and slow motion.** The metric is written as flat spacetime plus a small potential, keeping first order in $$GM/(rc^2)$$ and in $$v^2/c^2$$. Both are below $$10^{-9}$$ for every orbit used here, so first-order formulas are accurate far beyond what is needed. Part of the check below compares the first-order result with an exact-orbit result.
- **Which clock, compared to which.** An orbiting clock rate has no meaning by itself. The rates quoted are those of an ideal clock carried by the satellite, expressed per unit of *coordinate time*, where the coordinate time is chosen to tick at the rate of a clock at rest on the geoid, the surface of constant effective potential that mean sea level follows. Rates are compared through the signals and the modelled orbit, not by looking at the satellite clock directly.
- **Idealised orbit.** Rates are first computed for a circular orbit of radius $$a = 26{,}561.75$$ km, the value Ashby uses for GPS, and then for a small eccentricity. Real orbits are perturbed by Earth's shape, the Moon, the Sun and radiation pressure, and the real system estimates orbits and clocks continuously. None of that is modelled here.
- **Constants.** $$GM_E = 3.986004418 \times 10^{14}$$ m$$^3$$/s$$^2$$, $$c = 299792458$$ m/s, $$R_E = 6378137$$ m, and the geoid potential $$\Phi_0$$ as Ashby gives it, $$\Phi_0/c^2 = -6.9693 \times 10^{-10}$$. The interface specification IS-GPS-200 uses $$\mu = 3.986005 \times 10^{14}$$ m$$^3$$/s$$^2$$, and the two values are not mixed within a calculation.
- **Sources read.** The physics follows Ashby's 2003 review *Relativity in the Global Positioning System* (Living Reviews in Relativity 6, 1), all sections on frames, clock rates, the eccentricity correction and the evidence. The signal specification is the US interface specification IS-GPS-200 revision N, read for the frequency offset, the clock-correction equation and the notes on relativity. NIST's web article *Putting Einstein to the Test* supplies the headline numbers of 7, 45 and 38 microseconds per day.
- **Own calculations.** Every number labelled as computed here was produced in code and checked a second way, as listed in the section on checking. The four-satellite position fix uses invented geometry and is an illustration, not a model of the real system.

## How a position comes from four times

Take a pulse that leaves a satellite at a known time and arrives at a receiver at a measured time. The travel time multiplied by $$c$$ is a distance, so the receiver lies on a sphere around the satellite. Ashby states the principle in one line of algebra: four satellites send pulses from positions $$\mathbf r_j$$ at times $$t_j$$, and if they arrive at the receiver position $$\mathbf r$$ at the same instant $$t$$, the constancy of the speed of light gives

$$c^2 (t - t_j)^2 = \lvert \mathbf r - \mathbf r_j \rvert^2, \qquad j = 1, 2, 3, 4 .$$

Four equations, four unknowns: three position coordinates and the reception time $$t$$. The fourth unknown is there because the receiver's own clock is not synchronised with the satellites'. Every measured travel time is too long or too short by the same unknown offset $$b$$, so every sphere radius is wrong by $$c\,b$$. With only three satellites, the three wrong spheres meet nowhere in particular; the fourth equation fixes $$b$$ along with $$\mathbf r$$. A two-dimensional version shows the idea.

![Two panels in a plane. Left: three circles around three satellites, each larger than the true distance by the same amount, with no common point. Right: the same three circles with the common amount removed, all passing through the true receiver position.]({{ '/assets/pic/relativity-post-17-positioning.png' | relative_url }})
_Three satellites in a plane, with the receiver clock offset as a fourth unknown (here the third unknown of a 2D problem). Left, the circles built from raw travel times are too large by the same amount and do not meet. Right, once the common amount is solved for, they meet at the receiver. The geometry is invented, in arbitrary units._

Two consequences matter for what follows.

- **Clock errors translate into distance at $$c$$.** Ashby notes that "Timing errors of one ns will lead to positioning errors of the order of 30 cm." The exact figure is $$c \times 1\,\text{ns} = 0.2998$$ m, and the "order of" covers the geometry. A relativistic correction of tens of nanoseconds is therefore a correction of metres.
- **A clock offset common to all four satellites is invisible.** If every satellite clock is wrong by the same amount, every travel time is wrong by that amount, and the solution absorbs it into $$b$$. The position comes out right and only the time is off. What moves the position is a clock error that is *different* between satellites. This point is easy to miss, and the worked example below shows it with numbers.

## Which frame the equations hold in

The equation above holds if the speed of light is $$c$$ in the frame where the satellite and receiver positions are written, and if $$t_j$$ and $$t$$ are times of one synchronised system in that frame. Ashby adds the condition directly: "it is necessary to specify carefully the reference frame in which the transmitter clocks are synchronized, so that Eq. (1) is valid." In the rotating Earth frame the light does not travel at $$c$$ along straight lines in the broadcast coordinates, because the receiver is moving in the inertial frame while the signal is in flight. In the inertial frame it does. The system is therefore synchronised in the inertial frame, and the rotation is handled as a correction, discussed below under the Sagnac effect. This is the content of article 4's first principle applied to a real problem: the principle holds in an inertial frame, and everything done in a rotating frame is a bookkeeping step on top.

## How fast an orbiting clock runs

### The two effects

A clock in a circular orbit differs from a clock on the ground for two reasons, both met earlier in the series.

- **It is moving.** Orbital speed at $$a = 26{,}562$$ km is $$v = \sqrt{GM_E/a} = 3.874$$ km/s. By the time dilation of article 5 the clock runs slow by the fraction $$v^2/(2c^2)$$.
- **It is higher.** The gravitational potential at the satellite is less negative than at the surface. By article 13 a clock higher in the potential runs fast.

The two have opposite signs, and which wins depends on the orbit. The ground reference matters too: the clock on the geoid is itself moving with the rotating Earth and sits in the potential of a flattened Earth. Ashby folds all of this into one number, the effective potential on the geoid $$\Phi_0$$, which includes the mass term, the flattening and the centripetal term from Earth's rotation. The next part shows where it enters.

### Optional algebra: the rate of an orbiting clock

In the inertial frame, with a weak potential $$\Phi$$ (negative, $$\Phi = -GM_E/r$$ for a point mass), the metric in isotropic coordinates is

$$ds^2 = -\left(1 + \frac{2\Phi}{c^2}\right) c^2 dt^2 + \left(1 - \frac{2\Phi}{c^2}\right)\left(dx^2 + dy^2 + dz^2\right).$$

An ideal clock moving with speed $$v$$ records proper time $$d\tau$$ with $$-ds^2 = c^2 d\tau^2$$, which gives, to first order,

$$\frac{d\tau}{dt} = 1 + \frac{\Phi}{c^2} - \frac{v^2}{2c^2}.$$

For a clock fixed on the geoid, the effective potential is the constant $$\Phi_0$$ (the centripetal term of the rotation is folded in), so $$d\tau/dt = 1 + \Phi_0/c^2$$. Define a new coordinate time $$t'$$ whose rate matches the geoid clocks, $$dt' = (1 + \Phi_0/c^2)\,dt$$. This is the choice behind GPS time and the reason $$\Phi_0$$ appears. Then a satellite clock satisfies

$$\frac{d\tau}{dt'} = 1 + \frac{\Phi - \Phi_0}{c^2} - \frac{v^2}{2c^2}.$$

For a circular orbit, $$\Phi = -GM_E/a$$ and $$v^2 = GM_E/a$$, so

$$\frac{d\tau}{dt'} - 1 = -\frac{3\,GM_E}{2\,a\,c^2} - \frac{\Phi_0}{c^2}.$$

The first term belongs to the satellite, one third of it from the speed and two thirds from the potential at the satellite, and the second is the reference. With $$\Phi_0/c^2 = -6.9693 \times 10^{-10}$$ and $$3GM_E/(2ac^2) = 2.5046 \times 10^{-10}$$,

$$\frac{d\tau}{dt'} - 1 = -2.5046 \times 10^{-10} + 6.9693 \times 10^{-10} = +4.4647 \times 10^{-10}.$$

Over a day of 86400 s this accumulates to $$+38.58$$ microseconds. Split into the two physical effects, the speed term is $$-GM_E/(2ac^2) = -8.3485 \times 10^{-11}$$, or $$-7.21$$ microseconds per day, and the potential term is $$(-GM_E/a - \Phi_0)/c^2 = +5.2996 \times 10^{-10}$$, or $$+45.79$$ microseconds per day. NIST's article gives 7, 45 and 38; the computed values are consistent with these, with 45.79 shown by NIST as 45.

![Plot against orbit radius of three curves in microseconds per day: a rising gravitational curve, a negative special-relativistic curve and their sum, with marks at 400 km altitude, GPS and geostationary orbit, and the net curve crossing zero near 9,546 km.]({{ '/assets/pic/relativity-post-17-rate.png' | relative_url }})
_Orbiting clock minus a clock on the geoid, per day, for circular orbits. Close to Earth the speed effect wins and the clock runs slow (net minus 24.6 microseconds per day at 400 km altitude); at GPS height the potential effect wins (net plus 38.6); the two cancel near 9,546 km. Own calculation from the formulas above, with $$\Phi_0$$ from Ashby; Ashby's figure marks the crossing at about 9545 km._

Two limits of this calculation are worth stating. The formula gives a rate relative to coordinate time $$t'$$, which is defined by the geoid clocks and by synchronisation in the inertial frame. "Runs fast" is therefore a statement about a comparison made through a stated protocol, not a property of the satellite clock alone. And the result depends on the potential model; the number $$-6.9693 \times 10^{-10}$$ for $$\Phi_0/c^2$$ includes Earth's flattening, which contributes only a few parts in $$10^{13}$$ here but is kept.

## The factory offset, and what it does and does not prove

The orbit of a GPS satellite is chosen once, and the average rate offset of $$+4.4647 \times 10^{-10}$$ is the same for every satellite on it. The designers therefore set each satellite's clock before launch to run slow by exactly that fraction, so that once it is in orbit its signal is seen from the ground at the nominal rate. IS-GPS-200 states this in terms of an observer: "The nominal frequency of this source -- as it appears to an observer on the ground -- is 10.23 MHz," and the carrier frequency and clock rates "as they would appear to an observer located in the SV" are offset to compensate for relativistic effects. The offset is $$\Delta f/f = -4.4647 \times 10^{-10}$$, a change of $$-4.5674 \times 10^{-3}$$ Hz in the 10.23 MHz chipping rate, which gives 10.2299999954326 MHz. The computed value $$10.23 \times 10^6 \times (1 - 4.4647 \times 10^{-10})$$ Hz reproduces that figure.

What does this show? A common claim is that without it, GPS would be wrong by about 10 kilometres per day. The arithmetic of that claim is $$38.58\,\mu\text{s} \times c = 11.56$$ km per day of accumulated light-travel distance. But that is a claim about the clock *offset* growing without correction, and two things limit how far it carries.

- A clock-rate offset that is constant and known can be absorbed in a calibration. The navigation message carries a clock-correction polynomial, and Ashby notes that for rubidium clocks the practice is to measure the frequency in orbit and put "the actual frequency corrections needed" into that polynomial instead of applying a factory offset. Ashby describes the clock correction model as computed by a Kalman filter from ground observations, so the relevant question is not whether the number is known in advance but whether the system could be built and operated without it.
- A common offset on all satellites is absorbed by the receiver clock term, as shown above. What moves the position is the part that differs between satellites.

The relativistic calculation is therefore the *prediction* of a rate that a working system also measures. The calculation makes the offset known before launch, so that clocks start near the system time and the correction terms are small. Ashby's abstract takes the strong line: the shifts "are so large that, without carefully accounting for numerous relativistic effects, the system would not work." Read in context, that is a statement about the design as built, where clocks are compared across many satellites, to ground clocks and to UTC. It does not claim that a Newtonian engineer, who measured the rate in orbit and put it in a polynomial, would have been unable to build something that worked. The rate would have been found empirically instead of derived.

### The story of the first satellite clock

The history is a better test than the argument. NTS-2, launched on 23 June 1977, carried the first caesium clock put in orbit. Ashby recounts that "it was recognized that orbiting clocks would require a relativistic correction, but there was uncertainty as to its magnitude as well as its sign." The satellite had a built-in frequency synthesizer that could be switched on after launch, if the observed rate matched the prediction. The caesium clock ran for about 20 days before the synthesizer was turned on, and the measured rate was $$+442.5$$ parts in $$10^{12}$$ against the predicted $$+446.5$$. That is a difference of 0.9 per cent of the prediction, and Ashby's summary is: "This then gave about a 1% verification of the combined second-order Doppler and gravitational frequency shift effects for a clock at 4.2 earth radii." Ashby adds that "there were some who doubted that relativistic effects were truths that would need to be incorporated", so the built-in switch was a hedge against the theory being wrong.

The same section records an error. The early specification omitted the centripetal potential of Earth's rotation, and "eight years passed before system specifications were changed to reflect the correct calculation" after managers were told. The contribution is small in the numbers above (the centripetal term is $$1.2 \times 10^{-12}$$ of $$6.97 \times 10^{-10}$$), but the story shows that the offset is a calculation that can be done wrongly and checked against the clock.

## The term the satellite cannot absorb: eccentricity

A circular orbit has a constant rate offset. A real orbit has a small eccentricity $$e$$, so the distance from Earth and the speed vary around the orbit, and with them the rate. This part is periodic, with an average of zero, so a one-time factory offset cannot remove it. Its size can be found in a few lines.

### Optional algebra: the periodic term

For an elliptical orbit of semi-major axis $$a$$, the vis-viva relation gives $$v^2 = GM_E(2/r - 1/a)$$. Putting that into the clock rate of the previous section,

$$\frac{d\tau}{dt'} - 1 = -\frac{3\,GM_E}{2\,a\,c^2} - \frac{\Phi_0}{c^2} - \frac{2\,GM_E}{c^2}\left(\frac{1}{r} - \frac{1}{a}\right).$$

The first two terms are the circular-orbit result. The last term averages to zero over an orbit. Use the eccentric anomaly $$E$$: $$r = a(1 - e\cos E)$$, $$n t = E - e \sin E$$ with mean motion $$n = \sqrt{GM_E/a^3}$$, hence $$dt = (1 - e \cos E)\,dE/n$$. Then $$dt/r = dE/(na)$$, and

$$\int \left(\frac{1}{r} - \frac{1}{a}\right) dt = \frac{E - (E - e \sin E)}{n a} = \frac{e \sin E}{n a}.$$

With $$GM_E/(na) = \sqrt{GM_E\,a}$$, the accumulated clock offset from this term is

$$-\frac{2\sqrt{GM_E\,a}}{c^2}\, e \sin E .$$

Ashby integrates the same quantity and finds the correction that the receiver must apply to the transmitted time, $$\Delta t_r = +2\sqrt{GM_E\,a}\,e \sin E / c^2$$, which is the clock offset with the sign reversed, and which he writes in the alternative form $$2\,\mathbf r\cdot\mathbf v/c^2$$. IS-GPS-200 writes the same term as $$t_r = F e \sqrt{A}\,\sin E_k$$ with $$F = -2\sqrt{\mu}/c^2 = -4.442807633 \times 10^{-10}$$ s/$$\sqrt{\text{m}}$$, where $$A$$ is the square root of the semi-major axis in the specification's own notation, and the constant is the same quantity with the same size. The sign convention is the specification's: the term enters the user's clock equation with a minus sign, so a negative $$F$$ gives a positive correction.

For $$e = 0.01$$ and $$a = 26{,}561.75$$ km the amplitude is $$4.4428 \times 10^{-10} \times 0.01 \times \sqrt{a} = 22.9$$ ns, which is 6.86 m of range. Ashby gives "about 23 ns" for the same eccentricity, and 10.2 m for the satellite with the largest eccentricity in his data, $$e = 0.01486$$, which the formula reproduces (34.0 ns, 10.20 m).

Two points on who applies it. The specification says that "the user's equipment must determine the requisite relativistic correction", because the clock-correction coefficients the satellite broadcasts do not include it, so receivers apply the term. Ashby comments that "It is not at all necessary, in a navigation satellite system, that the eccentricity correction be applied by the receiver", that the GLONASS satellites appear to apply it before broadcast, and that in GPS the choice was historically dictated by the small computing power in early satellites. That comment is in the review's 2007 revision; later practice of other systems is not covered by the sources read.

## Earth rotates while the signal is in flight

A signal from an overhead GPS satellite takes $$20{,}184\ \text{km} / c = 67.3$$ ms to arrive. In that time a receiver on the equator, turning with Earth at $$\omega_E R_E = 465.1$$ m/s, moves 31.3 m. In the inertial frame, where the speed of light is $$c$$, the pulse travels in a straight line toward where the receiver *will be*. A receiver that computed the distance in the broadcast earth-fixed coordinates as if Earth did not rotate would aim at where the receiver *was* when the signal left.

![Top view of Earth with a satellite above it. A solid arrow runs from the satellite to the receiver position when the signal arrives. A dashed arrow runs to the receiver position when the signal left. A note says Earth rotates counter-clockwise seen from above the north pole.]({{ '/assets/pic/relativity-post-17-sagnac.png' | relative_url }})
_The same signal in the inertial frame. The receiver is carried eastward while the signal travels, so the straight line ends at the arrival position. The angle is exaggerated for the drawing; own arithmetic gives 31.3 m for an equatorial receiver and an overhead satellite._

This is the Sagnac effect in navigation. In the time language of the rotating frame, Ashby's formula for the extra propagation time is $$(2\omega_E/c^2)$$ times the area swept out in the equatorial plane by the vector from Earth's centre to the pulse, and for a path around the whole equator the area is $$\pi R_E^2$$ and the term is $$2\omega_E \pi R_E^2/c^2 = 207.4$$ ns, or 62.2 m. Ashby gives the same 207.4 ns as the amount by which the last clock in a synchronisation chain once around the equator lags the first. For a single link, rotating the receiver position through the small angle $$\omega_E \tau$$ about the polar axis, where $$\tau$$ is the flight time, changes the range to first order by

$$\Delta\rho \approx \frac{\omega_E}{c}\,\bigl(x_s\,y_r - x_r\,y_s\bigr),$$

where $$(x_s, y_s)$$ and $$(x_r, y_r)$$ are the equatorial-plane components of the satellite and receiver positions in the earth-fixed frame at the time of transmission. Half the absolute value of $$x_s y_r - x_r y_s$$ is the area of the triangle formed by Earth's centre, satellite and receiver, in the equatorial plane, which is why the formula agrees with the area form. The correction is large (tens of metres) and has a definite sign for each link, so a receiver has to apply it.

Ashby notes that the Sagnac effect "can amount to hundreds of nanoseconds, depending on the geometry" in comparisons of clocks through a satellite in common view, and that the system's synchronisation of ground-based and orbiting clocks is performed in the inertial frame.

## A worked example: which effects move the position

A four-satellite fix with invented geometry makes the distinction between position errors and time errors concrete. Four satellites at radius 26,561.75 km are placed at azimuth and elevation (20°, 70°), (110°, 30°), (200°, 45°), (290°, 20°) from a receiver at latitude 40° N on a spherical Earth. Their ranges are between 20,479 and 23,695 km. The receiver clock is 0.3 ms off. A Gauss-Newton solver for the four unknowns recovers the true position to better than $$10^{-8}$$ m from noise-free ranges. A one-metre error on a single satellite's range moves the position by 1.66, 1.38, 1.34 or 1.21 m, depending on which satellite it is; these factors reflect this geometry only.

| Case | Position error |
|---|---|
| All four satellite clocks off by the same 38.58 microseconds (one day of uncorrected net rate) | about $$3 \times 10^{-9}$$ m; the receiver clock estimate absorbs all 38.575 microseconds |
| One satellite clock off by 38.58 microseconds, three correct | 19.2 km |
| Eccentricity term left out on one satellite, maximum for $$e = 0.01$$ (6.86 m) | 11.4 m |
| Earth's rotation during the flight ignored | 27.3 m |
| Earth's rotation modelled | about $$2 \times 10^{-9}$$ m |

The Sagnac corrections on the four ranges in this geometry are $$-2.85$$, $$-22.04$$, $$+6.23$$ and $$+24.87$$ m, as the first-order formula above also gives. The table has to be read for what it is. The first row shows that a common timing error is invisible in position, which is why the question *what would an uncorrected constant rate do?* has two answers, depending on whether the offset is common and whether it is calibrated. The second row shows what an uncalibrated difference between satellites does: kilometres. The third and fourth rows show what needs a correction every second regardless of calibration: effects that depend on the orbit position of each satellite or on the geometry of the signal path.

## Smaller effects

Two further effects are described in Ashby's review and are below the level of the rest.

- **Signal propagation delay.** The extra delay from the curvature of spacetime, the Shapiro delay, has a logarithmic form in the transmitter and receiver distances from Earth's centre. In GPS it is partly cancelled by a term from the choice of coordinate time rate. In Ashby's words, "The net effect for a satellite to earth link is less than 2 cm and for most purposes can be neglected."
- **Proper and coordinate distance.** The distance computed from the equation of light propagation is a coordinate distance, and the difference from proper distance between Earth's surface and the GPS radius is approximately $$GM_E/c^2 \times \ln(a/R_E) = 4.435\ \text{mm} \times \ln 4.16 = 6.3$$ mm. Ashby estimates the same with 4.43 mm and $$\ln 4.2$$.

![Horizontal bars on a logarithmic axis of equivalent range error in metres: 11,560 for one day of uncorrected net clock rate, 62.2 for one equatorial lap of Sagnac effect, 6.86 for the eccentricity term at e equal to 0.01, less than 0.02 for the Shapiro delay, 0.0063 for proper versus coordinate distance, with a dashed line at 0.30 for one nanosecond.]({{ '/assets/pic/relativity-post-17-budget.png' | relative_url }})
_Sizes of the effects, each expressed as the distance light travels in the corresponding time. The first bar is a clock offset, not a position error, as explained above. The Sagnac bar is for a full lap of the equator and is an upper-end value. Numbers are from the calculations here and from Ashby's review as labelled in the figure._

## What the evidence is

Three experiments in Ashby's review test parts of this picture, each with its own scope.

- **NTS-2 (1977).** One caesium clock, 20 days of data before the synthesizer was switched on. The measured rate offset was $$+442.5 \times 10^{-12}$$ against a prediction of $$+446.5 \times 10^{-12}$$. This tests the *sum* of the speed and potential effects for a clock at 4.2 Earth radii, with a quoted verification of about 1 per cent. It does not separate the two terms.
- **TOPEX/POSEIDON (1995).** A GPS receiver on a satellite at orbit radius 7,714 km, tracked against 25 GPS satellites for two days, measured the eccentricity term. For the satellite with $$e = 0.01486$$ the effect has a maximum of 10.2 m and the rms deviation between theory and measurement is 22 cm, "which is about 2.2% of the maximum magnitude of the effect, 10.2 m". Ashby notes systematic bias during some passes, so the agreement is described as "fairly good" rather than perfect, and a 22 cm rms against 10.2 m is 2.2 per cent.
- **Around-the-world Sagnac (1984).** GPS satellites were used in simultaneous common view between three pairs of time-keeping centres (Boulder, Braunschweig and Tokyo) to close a loop around the world, with 90 independent circumnavigations. The Sagnac correction on the legs ranged from 240 to 350 ns, and the residual after adding the three time differences was a mean of 5 ns, "which was less than 2 percent of the magnitude of the calculated total Sagnac effect".

These support specific claims: that orbiting clocks run at the predicted combined rate to about 1 per cent in one case, that the eccentricity term has the predicted form and size to a few per cent, and that the Sagnac correction closes a loop to a few nanoseconds. Ashby himself keeps the scope narrow. He writes that "experimental tests of relativity can be performed with GPS, although generally speaking these are not at a level of precision any better than previously existing tests", and that, because the navigation message steers clocks toward the reference ensemble, "it would now be difficult to use GPS clocks to measure relativistic frequency shifts."

NIST's web article takes a wider view: "Though not designed as a test of Einstein", the satellites carry clocks subject to relativity, and "GPS could be seen as the longest-running test we have of Einstein's theories." That is a fair description of the system's working record, with a limit worth stating. A system whose clock corrections are continually fitted to measurements has a built-in route for hiding a small discrepancy, so a long working record is weaker evidence than a dedicated test. That reading is this article's own, not Ashby's or NIST's. The next article is about the dedicated ones.

## Analogies and where they fail

- **The claim that GPS would be off by 10 km a day without relativity.** The 11.56 km is the light-travel distance equivalent to one day of uncorrected net rate offset. It becomes a position error only for the part that differs between satellites, and a calibrated constant offset could be removed empirically. The statement is a correct picture of the size of the effect, and a wrong picture of how the failure would show up.
- **The claim that satellite clocks run fast.** Fast compared to what, and by which signals? The comparison is with coordinate time defined by clocks on the geoid, through a protocol that corrects for orbit, signal delay and rotation. A clock in orbit does not run fast in its own frame; its proper time per proper time is one. This is the same lesson as article 7 on the twin paradox: rates are compared between worldlines through a procedure.
- **The claim that special relativity slows the clock and general relativity speeds it up.** True for the split above, but the split depends on the choice of reference (here the geoid, which includes rotation and flattening) and on the orbit. For a 400 km orbit the net is negative, for GPS positive, and the sign flips near 9,546 km.
- **The claim that the satellite shows relativity is true.** Only the specific, tested statements above, at the stated precision, in the weak field of Earth. Nothing in satellite navigation tests strong fields, curvature beyond first order, or the field equations of article 14.
- **The claim that the blue dot on a phone depends on Einstein.** The system depends on a chain of corrections that includes relativistic terms. A phone receiver applies the eccentricity term and the Sagnac correction from the broadcast data, and the rest is handled by the satellite and the control segment. Which of these the phone's software performs is an implementation question not covered by the sources read.

## What this article does not settle

- **The full real error budget.** Ionospheric and tropospheric delay, multipath, receiver noise, orbit error and clock error each exceed some of the relativistic terms in a real fix. This article isolates the relativistic ones and does not rank them against the rest.
- **Present-day practice.** Ashby's review, revised in 2007, and IS-GPS-200 revision N of 2022 were read. How other systems (GLONASS, Galileo, BeiDou) treat these corrections today was not checked, and Ashby's description of them is a snapshot from the time of his revision.
- **Why the potential term is exactly as computed.** The value of $$\Phi_0$$ comes from geodesy and the reference ellipsoid. The article takes Ashby's value without rederiving the geoid.
- **Whether the weak-field first-order treatment is enough in general.** It is for these orbits, by a margin of many orders of magnitude, as the exact-orbit check shows; the statement is about Earth orbits only.

## Checking the calculations

- **Clock rate.** The circular-orbit rate $$+4.4647 \times 10^{-10}$$ (38.58 microseconds per day) was computed from the first-order formula with the three terms of $$\Phi_0$$ summed ($$-6.9535 \times 10^{-10}$$, $$-3.76 \times 10^{-13}$$, $$-1.20 \times 10^{-12}$$, total $$-6.9693 \times 10^{-10}$$), and separately from the exact circular-orbit rate $$\sqrt{1 - 3GM_E/(ac^2)}$$ divided by the geoid rate $$1 + \Phi_0/c^2$$, and from the unexpanded isotropic metric. All three give $$+4.4647 \times 10^{-10}$$. The same two routes give $$-24.58$$ microseconds per day at 400 km altitude and $$+46.58$$ at geostationary radius (42,164 km).
- **Cancellation radius.** Setting the net rate to zero gives 9,546 km, against Ashby's 9545 km.
- **Offset and frequency.** $$10.23 \times 10^6\,(1 - 4.4647 \times 10^{-10})$$ gives 10.2299999954326 MHz, and the offset is 4.5674 millihertz, matching IS-GPS-200N.
- **Eccentricity term.** The constant $$-2\sqrt{\mu}/c^2$$ reproduces $$-4.442807633 \times 10^{-10}$$ with the specification's $$\mu = 3.986005 \times 10^{14}$$. A numerical Kepler solution of a 200,001-point orbit with $$e = 0.01$$ integrated $$2GM_E(1/r - 1/a)/c^2$$ and matched the closed form $$2\sqrt{GM_E a}\,e \sin E/c^2$$ to $$2 \times 10^{-18}$$ s, and the position-velocity form $$2\mathbf r\cdot\mathbf v/c^2$$ matched it to $$10^{-21}$$ s, with a maximum of 22.90 ns. The amplitudes 22.90 ns (6.86 m) for $$e = 0.01$$ and 10.20 m for $$e = 0.01486$$ match Ashby's 23 ns and 10.2 m.
- **Sagnac.** $$2\omega_E\pi R_E^2/c^2 = 207.4$$ ns (62.2 m), and an independent argument, light chasing a point moving at $$\omega_E R_E$$ around a lap of the equator, gives 207.39 ns. The first-order single-link formula agrees with the exact range difference from a numerical iteration to better than a millimetre on all four links of the example. The flight time of 67.33 ms and displacement of 31.3 m are plain arithmetic.
- **Position fix.** The solver written for the example and an independent solution with a general least-squares routine (SciPy) agree on the position errors (11.37 m for the eccentricity case, 27.27 m for ignored rotation) and on the four sensitivity factors. The 19.2 km for a single-satellite clock offset equals 1.66 times 11.56 km, as it should.
- **Smaller effects and evidence figures.** $$GM_E/c^2 \ln(a/R_E) = 6.33$$ mm; the NTS-2 difference is 0.90 per cent of the prediction; 22 cm over 10.2 m is 2.16 per cent.

The scripts and their output are kept with the series working files. The shared constants are the same in both routes; only the method differs. Ashby's numbers were compared with, and not used to produce, the computed ones, and where this article rounds differently from NIST (45.79 against 45) it says so.

## What the sources support

- **The positioning principle and its frame conditions.** Ashby's introduction and section 2 give the four equations, the 30 cm per nanosecond statement, the need to specify the synchronisation frame and the earth-fixed broadcast frame.
- **The clock rate.** Ashby's sections on coordinate time and on clock offsets give the metric, the circular-orbit expression and the value $$-4.4647 \times 10^{-10}$$ with the cancellation near 9545 km; NIST gives the rounded 7, 45 and 38 microseconds.
- **The factory offset.** IS-GPS-200N, page 14 of the 1 August 2022 revision, gives the nominal frequency as seen from the ground, the offset and the resulting 10.2299999954326 MHz, and pages 98 and 99 (the user clock-correction equation) give the relativistic term, the statement that the user's equipment determines it, and the constant $$F$$.
- **The eccentricity term.** Ashby's section on the eccentricity correction gives the integration, the 23 ns for $$e = 0.01$$, the alternative vector form and the remark that the receiver need not apply it in principle.
- **The evidence.** Ashby reports NTS-2, the 1984 around-the-world Sagnac experiment and TOPEX, with the numbers used above, and states the scope of GPS as a test.
- **Not supported by these sources.** The four-satellite example, the reading of the 10-km claim as a statement about offsets, the cases of the table and the comments on what a phone does are this article's own reasoning and calculation, and are marked where they appear.

## Scope

This article covers the relativistic timing and frame corrections in satellite navigation as described in one review and one signal specification, with their first-order derivations and numbers. It does not cover the full error budget of a real receiver, the control-segment estimation of clocks and orbits, or the other navigation systems in detail. It does not claim that GPS proves general relativity; the evidence read here is consistent with the theory in Earth's weak field, to about 1 per cent for the clock rate and a few per cent for the eccentricity term. The next article turns from the technology to the tests: the clock, particle, light-deflection and interferometer experiments that were designed to check relativity, and the line between what they observed and what the theory idealises.

## Sources

- Ashby, N. (2003). [Relativity in the Global Positioning System](https://link.springer.com/article/10.12942/lrr-2003-1), Living Reviews in Relativity 6, 1 (revised 2007).
- GPS Directorate. [IS-GPS-200 revision N, Navstar GPS Space Segment/Navigation User Segment Interfaces](https://www.gps.gov/sites/default/files/2025-07/IS-GPS-200N.pdf) (1 August 2022).
- NIST. [Putting Einstein to the Test](https://www.nist.gov/atomic-clocks/a-powerful-tool-for-science/putting-einstein-test) (created April 2025, updated April 2025).
