---
title: "Relativity, Explained (10/20): Mass, Energy and Momentum"
date: 2027-04-06 05:55:02 +1200
categories: [Science, Physics]
tags: [relativity, special-relativity, energy, momentum, mass, emc2, einstein, series]
math: true
description: "How the spacetime picture of article 9 becomes dynamics: why Newtonian momentum fails when velocities are added the relativistic way, how energy and momentum are defined from proper time so that they form a vector like (t, x), why a body at rest still carries the energy mc^2, why the mass of a system is not the sum of the masses of its parts, and what changes for light. With exact worked examples, the 1905 emission argument, an independent numerical check, and a careful account of what the formula does and does not say. Tenth of 20 articles, and the last of Part II."
---

**Where this sits:** Part II of IV - Special relativity. This is article 10 of 20 in *Relativity, Explained*, and the last article of Part II. Article 9 found one number for a pair of events, the interval $$t^2 - x^2$$, that every inertial frame agrees on. This article asks what the same structure says about motion: which quantities of a moving body transform like the pair $$(t, x)$$, what the frame-independent number built from them is, and why it leads to a rest energy, to a mass that is not simply additive, and to a separate rule for light. Part III starts with gravity in article 11.

![The four parts of the series as a row of boxes, with Part II, Special relativity, highlighted, above a strip of twenty numbered cells with cell 10 highlighted.]({{ '/assets/pic/relativity-post-10-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part II, highlighted, covers articles 5 to 10; this is article 10. The grouping is this series' own._

Two lumps of clay of equal mass meet head-on at equal speeds and stick together. In the frame where they meet, the total momentum is zero before and after, and nothing seems to be at stake. Now describe the same collision from a frame that moves along with one of the lumps. The velocities are no longer opposite and equal: article 8 gave the rule for transforming them, and it is not the Newtonian subtraction. Does the momentum still balance? If the Newtonian definition $$p = m v$$ is kept, it does not, as the next sections compute. The fix is not an arbitrary patch. Define energy and momentum from the proper time of article 7 and the spacetime picture of article 9, and conservation holds in every inertial frame at once. What else comes with that definition is the content of this article.

## The setting and its conditions

Everything below holds under these conditions.

- Inertial frames in the standard configuration of article 8: frame S', moving at velocity $$u$$ along the $$x$$ axis of frame S, parallel axes, coinciding origins. The letter $$u$$ is used for the frame velocity so that $$v$$ can be a body's velocity. Clocks and rods are as in article 3.
- Flat spacetime, no gravity. Gravity enters from article 11.
- Isolated systems: collisions and decays in which no outside force acts during the process, so that total energy and total momentum are conserved. That these two totals are conserved is a law of nature assumed here. It is not derived from the geometry, and experiments, not algebra, decide whether it is right.
- **Mass** in this article means the **invariant mass** $$m$$, the one number for a body or system that every frame agrees on, equal to what a scale at rest with respect to it would show. It does not depend on speed. Some texts also use a "relativistic mass" that grows with speed; it amounts to the energy divided by $$c^2$$ rather than a separate quantity, and this series does not use it. How that usage arose was not examined. Einstein's own 1905 paper on the motion of the electron, discussed below, defines "longitudinal" and "transverse" masses of a moving electron, and states that those values depend on how force and acceleration are defined: "With a different definition of force and acceleration we should naturally obtain other values for the masses." So a statement about "the mass of a moving body" needs its definition stated, and the invariant mass avoids that.
- Units with $$c = 1$$ in the derivations: times in years and distances in light-years, or equivalently masses, energies and momenta all measured in the same unit. The factor $$c$$ is restored where numbers in kilograms or joules appear. In particle physics, energy is in electron-volts, momentum in eV/$$c$$ and mass in eV/$$c^2$$.
- The algebra is in one space dimension, with $$\gamma = 1/\sqrt{1 - v^2}$$ as in article 5. In three dimensions momentum is a vector with three components and $$p^2$$ means the sum of squares of the components. Everything below carries over, because the transverse coordinates are untouched by the boost.

## Why the Newtonian definition fails

Take the clay collision with numbers. In frame S, lump A moves at $$+0.6\,c$$ and lump B at $$-0.6\,c$$, each of rest mass $$m$$. They stick together and the combined lump is at rest.

Now go to S', moving at $$u = +0.6\,c$$ relative to S. A is at rest in S'. For B, the velocity transformation gives

$$v_B' = \frac{v_B - u}{1 - u\,v_B} = \frac{-0.6 - 0.6}{1 + 0.36} = -\frac{15}{17} \approx -0.882,$$

and the combined lump, at rest in S, moves at $$-0.6$$ in S'.

With the Newtonian definition, the momentum in S' before the collision is $$m \cdot 0 + m \cdot (-15/17) = -0.882\,m$$. After the collision it is $$2m \cdot (-3/5) = -1.2\,m$$. The totals differ, so a law that holds in S fails in S'. The principle of relativity of article 4 says the same law must hold in both. The Newtonian $$p = m v$$ is therefore not a quantity that can be conserved in every inertial frame when velocities add the relativistic way.

## Energy and momentum from proper time

The repair uses the idea of article 7 that every body has a clock, and of article 9 that every event pair has an invariant interval. Take a body of invariant mass $$m$$ moving at velocity $$v$$ along $$x$$ in frame S. In a short interval, its own clock advances by the proper time $$d\tau$$ while frame S's coordinates advance by $$dt$$ and $$dx$$. From article 9, $$d\tau^2 = dt^2 - dx^2$$, so $$d\tau = dt/\gamma$$ and

$$\frac{dt}{d\tau} = \gamma, \qquad \frac{dx}{d\tau} = \gamma\,v, \qquad \left(\frac{dt}{d\tau}\right)^2 - \left(\frac{dx}{d\tau}\right)^2 = \gamma^2(1 - v^2) = 1.$$

The pair $$(dt/d\tau,\ dx/d\tau)$$ is the displacement pair $$(dt, dx)$$ divided by the invariant number $$d\tau$$, so it transforms under a boost exactly as $$(t, x)$$ does. Multiplying by the invariant mass $$m$$ keeps that property. Define

$$E = \gamma\,m, \qquad p = \gamma\,m\,v \qquad (c = 1).$$

Restoring $$c$$, $$E = \gamma\,m\,c^2$$ and $$p = \gamma\,m\,v$$. Three consequences follow at once.

1. **They transform like $$(t, x)$$.** Going from S to S', $$E' = \gamma_u\,(E - u\,p)$$ and $$p' = \gamma_u\,(p - u\,E)$$. These are the Lorentz transformation of article 8 with $$t \to E$$ and $$x \to p$$.
2. **Their invariant combination is the mass.** The relation $$(dt/d\tau)^2 - (dx/d\tau)^2 = 1$$ becomes
   $$E^2 - p^2 = m^2, \qquad\text{with } c \text{ restored: } E^2 = (p\,c)^2 + (m\,c^2)^2.$$
   Every frame gets different $$E$$ and $$p$$ for the same body and the same $$E^2 - p^2$$. This is the interval of article 9 with the same minus sign, applied to motion instead of to event pairs.
3. **Conservation in one frame is conservation in all.** Suppose the totals of $$E$$ and of $$p$$ over the particles are the same before and after a collision in S. The transformation to S' is linear, so the totals in S' are the same combinations of the totals in S, and they are equal before and after as well. That is what the Newtonian $$p = m v$$ could not do.

Whether nature conserves these totals is the empirical part of the claim. The definition makes the conservation law consistent with the principle of relativity; experiments are what show that it is the one real systems obey.

### The collision, redone

With $$v = 0.6$$ and $$\gamma = 5/4$$, particle A has $$(E, p) = (1.25\,m,\ +0.75\,m)$$ and B has $$(1.25\,m,\ -0.75\,m)$$ in S. The totals are $$E = 2.5\,m$$ and $$p = 0$$. After the collision the lump is at rest, so its energy is its mass and $$M = 2.5\,m$$ by conservation of energy.

![Two rows. Top, frame S: two equal lumps of rest mass m approach each other at 0.6 c, A with energy 1.25 and momentum +0.75 and B with energy 1.25 and momentum -0.75, and after the collision one lump at rest with energy 2.5, momentum 0 and mass 2.5. Bottom, frame S' moving at +0.6 c: A at rest with energy 1 and momentum 0, B moving left at 15/17 c with energy 17/8 and momentum -15/8, and afterwards a lump moving left at 0.6 c with energy 25/8, momentum -15/8 and mass 2.5. Totals before and after are equal in each frame.]({{ '/assets/pic/relativity-post-10-collision.png' | relative_url }})
_The same collision in two frames, with exact values in units where the rest mass of each lump is 1 and c = 1. Totals of energy and of momentum match before and after in both frames. The numbers are this series' own illustration, computed with exact fractions._

In S', A is at rest, so its $$(E, p)$$ is $$(1,\ 0)$$. B at $$15/17\,c$$ has $$\gamma = 17/8$$, so $$(E, p) = (17/8,\ -15/8)$$. The totals are $$E = 25/8$$ and $$p = -15/8$$. The final lump, mass $$5/2$$ at velocity $$-3/5$$, has $$\gamma = 5/4$$, so $$E = 25/8$$ and $$p = -15/8$$. Both balance. The momentum that was missing in the Newtonian account, $$-1.2$$ against $$-0.882$$, is made up by the larger relativistic momentum: before $$-15/8 = -1.875$$ and after $$(25/8)(-3/5) = -1.875$$. Transforming the S numbers to S' by the two formulas above gives the same S' values; the code checked that equality exactly.

Notice what happened to the mass. Two lumps of mass 1 each produced one lump of mass 2.5, not 2. **Mass is not conserved and is not additive.** The extra 0.5 is the kinetic energy of the incoming lumps, $$2 \times (1.25 - 1) = 0.5$$, which stayed in the combined lump as internal energy (heat, in a real clay collision). Energy and momentum are the conserved totals. The invariant mass of a system is defined by $$M^2 = E_{\text{total}}^2 - p_{\text{total}}^2$$, built from the totals, and it can exceed the sum of the parts' masses.

![The energy-momentum plane with momentum on the horizontal axis and energy on the vertical axis. Two green lines at 45 degrees through the origin mark massless particles. A blue dashed hyperbola with minimum at energy 1 marks all points of mass 1, and an orange dashed hyperbola with minimum at 2.5 marks mass 2.5. Red arrows from the origin to the points (E, p) = (1.25, +0.75) and (1.25, -0.75) lie on the blue hyperbola; the gray arrows complete the vector sum to the point (2.5, 0) on the orange hyperbola, shown with a thick navy arrow.]({{ '/assets/pic/relativity-post-10-shell.png' | relative_url }})
_The energy-momentum plane for the collision of S. A point's distance from the origin along the hyperbola it sits on is not what matters; the hyperbola it sits on is. The sum of two points of mass 1 lies on the hyperbola of mass 2.5. The diagram is this series' own._

This is the geometry of article 9 moved to a new plane. A body of mass $$m$$ lies on the hyperbola $$E^2 - p^2 = m^2$$, inside the cone formed by the lines $$E = \pm p$$, and a boost slides it along the hyperbola. Adding two such vectors lands on the hyperbola of a larger mass unless both point the same way along the cone's edge, as the section on light shows.

## Low speeds and the rest energy

At small speeds, expand $$\gamma = (1 - v^2)^{-1/2} = 1 + \tfrac12 v^2 + \tfrac38 v^4 + \cdots$$ This is the standard binomial series. The energy becomes

$$E = m\,c^2 + \tfrac12\,m\,v^2 + \tfrac38\,m\,\frac{v^4}{c^2} + \cdots$$

The second term is the Newtonian kinetic energy and the third is the first correction. The first term does not depend on speed at all. A body at rest, with $$v = 0$$, has

$$E_0 = m\,c^2,$$

its **rest energy**. For the series' numerical check, $$\gamma - 1$$ at $$v = 0.1$$ is 0.0050378, against $$v^2/2 = 0.005$$ and $$v^2/2 + 3v^4/8 = 0.0050375$$.

The **kinetic energy** is what is left over after subtracting the rest energy, $$K = (\gamma - 1)\,m\,c^2$$. The next figure compares it with the Newtonian $$\tfrac12 m v^2$$.

![Plot of kinetic energy in units of m c squared against speed as a fraction of c. A red curve for the relativistic formula rises slowly at first, matching a blue dashed Newtonian parabola at low speed, then climbs steeply and goes to infinity at the green vertical line v = c. Annotated points: at 0.6 c the relativistic value is 0.25 against 0.18 Newtonian, at 0.9 c 1.29 against 0.41, and at 0.99 c 6.09 against 0.49.]({{ '/assets/pic/relativity-post-10-energy.png' | relative_url }})
_Relativistic and Newtonian kinetic energy as a function of speed, in units of the rest energy. The curves agree below about 0.1 c and separate quickly; the relativistic curve has no finite value at c. The plot is this series' own._

The value of $$K$$ is not just stated; it was also computed a second way. The work done on a body is the integral of force times distance, which is $$\int v\,dp$$ with $$p = \gamma\,m\,v$$. Integrating numerically with 200,000 steps gives 0.25000000 for $$v = 0.6$$ and 6.08881205 for $$v = 0.99$$, equal to $$\gamma - 1$$ at the printed precision. That check uses only the momentum definition, not the energy formula.

Two consequences:

- **There is no speed limit imposed by hand.** The energy needed to reach $$v$$ grows without bound as $$v \to c$$: 6.09 rest energies at $$0.99\,c$$ and 21.4 at $$0.999\,c$$. Einstein's 1905 paper on the electrodynamics of moving bodies, in the section on the dynamics of the slowly accelerated electron, reaches the same limit: the prose states that the energy of motion becomes infinite when $$v = c$$, and that velocities greater than that of light have "no possibility of existence", the passage article 9 also cited. The equations in the extraction read for this article were images, so this article gives its own derivation above and does not check Einstein's printed formula for the energy of motion line by line.
- **Newtonian estimates fail loudly.** An electron given 1 MeV of kinetic energy has rest energy $$m c^2 = 0.511$$ MeV (CODATA 2022: 0.51099895069 MeV). Then $$\gamma = 1 + 1/0.511 = 2.957$$, $$v = 0.9411\,c$$, $$E = 1.511$$ MeV and $$p c = 1.422$$ MeV. Setting $$\tfrac12 m v^2 = 1$$ MeV instead gives $$v = 1.98\,c$$, which is impossible. The relation $$E^2 - (p c)^2 = (m c^2)^2$$ checks out: $$1.511^2 - 1.422^2 = 0.2611 = 0.511^2$$ to the printed precision.

## The rest energy in everyday units

With $$c = 299\,792\,458$$ m/s, exactly, $$c^2 = 8.98755 \times 10^{16}$$ J/kg. One kilogram of rest mass corresponds to $$8.99 \times 10^{16}$$ J, and one gram to $$8.99 \times 10^{13}$$ J, about $$2.5 \times 10^{7}$$ kilowatt-hours. That is the rest energy, a bookkeeping number. It is not the energy that can be released in any particular process, and the next sections explain why: what a process can release is limited by what changes in the mass of the system, which is almost always a tiny fraction.

## Where $$E = mc^2$$ comes from: Einstein's emission argument

Einstein's follow-up paper of September 1905, "Does the Inertia of a Body Depend upon its Energy-Content?" (*Annalen der Physik* 18, 639; the English translation read here is dated 27 September 1905 and is derived from the 1923 collection *The Principle of Relativity*), derives the connection from a simple thought experiment. This is a modern restatement of its structure, with the arithmetic checked in code.

A body at rest in frame S has energy $$E_0$$. It emits two equal pulses of light in opposite directions along $$x$$, each of energy $$L/2$$, and afterwards has energy $$E_1$$. In S, conservation of energy gives $$E_0 = E_1 + L$$. The momenta of the pulses cancel, so the body stays at rest.

Now view the process from S', moving at velocity $$u$$ along $$x$$. The paper uses the transformation of the energy of a light wave derived in its electrodynamics paper (section 8 there), which for light moving along $$+x$$ or $$-x$$ multiplies the energy by $$\gamma\,(1 \mp u)$$. This article takes that result from the paper and does not re-derive it. The two pulses then carry $$\tfrac{L}{2}\gamma(1 - u)$$ and $$\tfrac{L}{2}\gamma(1 + u)$$, which add to $$\gamma L$$. In S', the body's energies are $$H_0$$ and $$H_1$$ and conservation gives $$H_0 = H_1 + \gamma L$$. Subtract the S equation:

$$(H_0 - E_0) - (H_1 - E_1) = (\gamma - 1)\,L.$$

Each difference $$H - E$$ is the body's energy in S' minus its energy at rest, which is its kinetic energy $$K$$ in S' apart from an additive constant that cancels between before and after. So the kinetic energy of the body in S' decreased by $$(\gamma - 1)L$$, and the body did not change its velocity. For small $$u$$ this is $$\tfrac12\,(L/c^2)\,u^2$$. Since kinetic energy at low speed is $$\tfrac12 M u^2$$, the mass of the body decreased by $$L/c^2$$.

The numbers confirm the arithmetic: for $$L = 1$$ and $$u = 0.6$$, the pulses have energy 0.25 and 1.00 in S', the sum 1.25 equals $$\gamma L$$, and $$(\gamma - 1) L = 0.25$$; at $$u = 0.1$$ the difference is 0.005038 against $$L u^2/2 = 0.005$$.

Einstein's own conclusion, in the translation read, is: "The mass of a body is a measure of its energy-content; if the energy changes by L, the mass changes in the same sense by" $$L/(9 \times 10^{20})$$, with the energy in ergs and the mass in grams. The factor $$9 \times 10^{20}$$ is $$c^2$$ in CGS units; its precise value is $$8.98755 \times 10^{20}$$ cm$$^2$$/s$$^2$$. The paper then suggests how the claim might be checked: "It is not impossible that with bodies whose energy-content is variable to a high degree (e.g. with radium salts) the theory may be successfully put to the test." And it adds a consequence: "If the theory corresponds to the facts, radiation conveys inertia between the emitting and absorbing bodies."

Three limits of this derivation should be named. It deals with small energy changes and uses the low-speed limit of the kinetic energy. It relies on the paper's transformation of light energy, which comes from Maxwell's equations. And it shows that a body that emits energy $$L$$ loses mass $$L/c^2$$, not by itself that all of a body's mass is energy. The general statement, that rest energy is $$m c^2$$ for a body of any composition, is what the definition in the previous sections gives and what experiments test.

## What a test looks like

A test needs both sides of $$\Delta E = \Delta m\,c^2$$ measured independently. Rainville and colleagues in *Nature* 438, 1096 (21 December 2005) did that for nuclear binding energies. According to the abstract, they combined "very accurate measurements of atomic-mass difference" with measurements of gamma-ray wavelengths, to determine $$E$$, the nuclear binding energy, for isotopes of silicon and sulphur. Their abstract reports a combined result for $$1 - \Delta m c^2/E$$ of $$(-1.4 \pm 4.4) \times 10^{-7}$$, which "holds to a level of at least 0.00004%", and states: "To our knowledge, this is the most precise direct test of the famous equation yet described." The conversion is $$4.4 \times 10^{-7} \times 100 = 0.000044\%$$.

Only the abstract of that paper was read for this article. Details such as which isotope pairs, how the two measurements were calibrated and what the stated uncertainty includes were not examined, and the post makes no claim about them. Other tests, such as electron beams at high energy or collisions in particle accelerators, were not read for this article and are not described. A later article, on how relativity is tested, returns to the experimental record.

## Light and the massless case

For a particle with no mass, $$m = 0$$, the relation $$E^2 - p^2 = m^2$$ becomes $$E = p\,c$$. Then $$E$$ and $$p$$ are not tied to a speed through $$\gamma$$, which is $$0 \times \infty$$ here, but the relation itself fixes the motion: $$p/E = v/c^2$$ holds for any particle, and with $$E = p c$$ it gives $$v = c$$. A massless particle travels at $$c$$ in every frame. This matches the second principle of article 4, and such a particle lies on the cone's edge in the energy-momentum plane, on the green lines of the figure above. It has no rest frame, so there is no frame in which its energy is zero or in which it is at rest.

This does not say that light has mass, and it does not say that light has no energy. It has energy and momentum and no invariant mass.

Two examples show how mass relates to its parts. Take two light pulses of energy $$E$$ each:

- Moving in **opposite** directions, the total energy is $$2E$$ and the total momentum is zero. The system has invariant mass $$2E/c^2$$, even though neither pulse has any mass.
- Moving in the **same** direction, the total momentum is $$2E/c$$ and the total energy is $$2E$$, so the invariant mass is zero. The pair behaves as one massless pulse.

The mass of a system depends on how its parts move, not only on what they are. This is the same fact as the clay collision, in the limit where the parts are massless.

An electron and a positron at rest that annihilate into two gamma rays show it with real numbers: their total rest energy is $$2 \times 0.511 = 1.022$$ MeV, taken here from the CODATA value of the electron's mass energy, and for a pair at rest the two photons leave in opposite directions with $$0.511$$ MeV each. The calculation is the series' own application of the conservation laws; this article did not read an experiment on annihilation.

## Where the analogies stop

**"Mass turns into energy" is a misleading phrase.** What the formulas say is that a system's energy at rest equals its mass times $$c^2$$, so a change of the system's energy is a change of its mass. In the clay collision the kinetic energy of the two lumps became internal energy and the mass of the system went up. In Einstein's emission argument the mass of the body went down by the energy carried away. In each case total energy is conserved. Nothing vanishes; energy moves between forms and between a system and its surroundings, and mass is the name for the energy that stays in the system when it is at rest.

**The mass of a bound system is not the sum of the masses of its parts.** A bound system has a rest energy lower than the rest energies of its separated parts by the binding energy, which is why binding energies show up as mass differences. This is the content of the experiment above, but the series does not give a number for any particular nucleus because none was read.

**The plane picture is Euclid with a sign.** The figure draws energy up and momentum across, with Euclidean angles on the page. The hyperbola, not the length of a drawn arrow, carries the mass. A longer drawn arrow can have a smaller invariant mass than a shorter one.

**The formula is not a statement about how to release the energy.** Having a rest energy of $$8.99 \times 10^{13}$$ J per gram does not mean that it can be released; a mechanism that converts the rest energy of a particular composition is a different question, belonging to nuclear or particle physics, and the formula by itself does not supply one.

## What this does not mean

**It does not mean a moving body gets heavier in the sense that its invariant mass grows.** The invariant mass is the same in every frame. What grows with speed is the energy, and with it the resistance to further acceleration. The 1905 electron paper, as the quotation above says, defines masses by choice of force and acceleration, and the invariant mass needs neither.

**It does not mean $$E = m c^2$$ is the whole relation.** It is the special case $$p = 0$$ of $$E^2 = (p c)^2 + (m c^2)^2$$. A moving body has more energy than $$m c^2$$, and a massless body has $$E = p c$$ and no $$m c^2$$ term.

**It does not mean the theory describes forces or interactions.** The argument used conservation in collisions and decays. Forces, fields and acceleration were not treated here, and the relation between force and momentum in relativity, $$F = dp/dt$$ with the corrections the 1905 paper discusses, was not developed.

**It does not apply unchanged in curved spacetime.** In general relativity the conserved energy and momentum of an isolated system need a more careful definition, and article 14 returns to the source of gravity.

## Checking the numbers

Every number was computed in code and checked a second way.

1. **Invariant.** For 200,000 random masses and speeds, $$E^2 - p^2 = m^2$$ held to within a relative $$10^{-9}$$, and transforming $$(E, p)$$ by a random boost gave the same values as computing $$\gamma$$ and $$p$$ directly from the velocity-addition formula, in all cases to within $$10^{-8}$$. No mismatches.
2. **Collision.** Exact fractions: in S the totals are $$(5/2, 0)$$ and mass $$5/2$$; transforming both particles and the final lump to S' gives totals $$(25/8, -15/8)$$ before and after, with each particle's mass squared equal to 1 and the lump's equal to 25/4. B's velocity in S' from the velocity-addition formula is $$-15/17$$, and an independent calculation with one particle at rest and one at $$15/17\,c$$ gives the same total $$(25/8, 15/8)$$ and $$M = 2.5$$. The Newtonian totals in S' are $$-15/17$$ and $$-6/5$$ in units of $$m c$$, which differ.
3. **Kinetic energy.** The work integral $$\int v\,dp$$ over 200,000 steps agrees with $$\gamma - 1$$ at $$v = 0.1$$, $$0.6$$ and $$0.99$$ (0.00503782, 0.25000000, 6.08881205).
4. **Low-speed expansion.** At $$v = 0.01$$: $$\gamma - 1 = 5.0003750 \times 10^{-5}$$ against $$v^2/2 + 3v^4/8 = 5.0003750 \times 10^{-5}$$.
5. **Electron at 1 MeV.** $$\gamma = 2.9570$$, $$v = 0.94108\,c$$, $$E = 1.5110$$ MeV, $$p c = 1.4220$$ MeV; Newtonian speed 1.9784 $$c$$.
6. **Emission argument.** For $$L = 1$$ and $$u = 0.1, 0.6, 0.9$$ the pulse energies sum to $$\gamma L$$ (1.005038, 1.25, 2.294157) and the kinetic-energy change is $$(\gamma - 1)L$$.
7. **Units.** $$c^2 = 8.987552 \times 10^{16}$$ J/kg; one gram is $$8.987552 \times 10^{13}$$ J, $$2.4965 \times 10^7$$ kWh at 3.6 MJ per kWh; $$2 \times 0.51099895 = 1.02200$$ MeV; $$c^2$$ in CGS is $$8.987552 \times 10^{20}$$ cm$$^2$$/s$$^2$$.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein's 1905 paper on the inertia of a body, in the English translation on Fourmilab, read in full, supports the emission thought experiment's structure, the statement that the mass of a body is a measure of its energy-content, the unit conversion in CGS, the suggestion about radium salts and the remark about radiation carrying inertia. The equations in that extraction were images and could not be read as text, so the formulas given here for the transformation of light energy and for the steps are this article's reconstruction, with arithmetic checked in code.
2. Einstein's 1905 paper on the electrodynamics of moving bodies, section on the dynamics of the slowly accelerated electron, as read in the English translation on Fourmilab, supports the statements that "longitudinal" and "transverse" masses are defined by the choice of force and acceleration, and that the energy of motion becomes infinite at the speed of light. Its equations were not extracted as text.
3. The abstract of Rainville and colleagues in *Nature* 438, 1096 (2005) supports the description of the test and the quoted result. Nothing beyond the abstract was read.
4. The CODATA 2022 values on the NIST constants pages support the speed of light and the electron mass energy used in the examples.
5. The definition from proper time, the proof of conservation in all frames, the clay collision, the Newtonian failure, the energy-momentum figure, the massless pulse examples and all checks are this series' own.

## Scope

All sources were read on 22 December 2026. For Einstein's two 1905 papers, the Fourmilab translations were read as text, with the equation images not available; the paper on the inertia of a body is short and was read from beginning to end apart from the equations, and for the electrodynamics paper only the section on the dynamics of the slowly accelerated electron was re-read for this article. Every quotation from a source was checked against the extracted text; terms in scare quotes are not quotations. Rainville and colleagues was read at abstract depth only. Later developments, including relativistic energy-momentum in collider physics, the history of the term "relativistic mass", textbook derivations by other routes, the definition of force in relativity and any experiment other than the one cited, were not examined and are not described. The calculations were run in code in the ways listed above.

The sources linked above are [Einstein's 1905 paper on the inertia of a body](https://www.fourmilab.ch/etexts/einstein/E_mc2/www/), [Einstein's 1905 electrodynamics paper](https://www.fourmilab.ch/etexts/einstein/specrel/www/), both in English translation, [Rainville and colleagues in Nature](https://www.nature.com/articles/4381096a), and the NIST CODATA pages for [the electron mass energy equivalent in MeV](https://physics.nist.gov/cgi-bin/cuu/Value?mec2mev) and [the speed of light](https://physics.nist.gov/cgi-bin/cuu/Value?c).

Energy and momentum, defined from proper time, form a pair that transforms like time and position and has one number all frames share, the mass. That makes conservation frame-independent, gives every body a rest energy $$m c^2$$, lets a system weigh more than its parts, and leaves light on the edge of the cone with energy and momentum but no mass. With this, the special theory has its kinematics, its spacetime geometry and its dynamics. Article 11 turns to gravity, where the local equivalence between free fall and an inertial frame begins the move to general relativity.
