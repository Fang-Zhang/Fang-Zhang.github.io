---
title: "Relativity, Explained (14/20): Einstein's Field Equations"
date: 2027-04-08 05:55:00 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, field-equations, einstein-tensor, stress-energy, bianchi-identity, newtonian-limit, poisson-equation, einstein, series]
math: true
description: "What Einstein's field equations say, what each side contains, and why the left side is the Einstein tensor. The right side is the stress-energy of matter, including pressure; the left side is a measure of curvature built from the metric. A first guess, setting the Ricci tensor proportional to the stress-energy, is shown to fail on conservation of energy and momentum; the Einstein tensor passes because of the contracted Bianchi identity. The Newtonian limit is derived step by step, so that the Poisson equation, the inverse-square law and the value 8 pi G / c^4 all come out, with a uniform-density Earth as a worked example. Symbolic and numerical checks cover the weak-field tensors, the Bianchi identity for a general spherical metric, the Schwarzschild vacuum solution and the size of the pressure term. The article states what the equations do not follow from, namely the equivalence principle alone, and what they leave open. Fourteenth of 20 articles, and the fourth of Part III."
---

**Where this sits:** Part III of IV - General relativity. This is article 14 of 20 in *Relativity, Explained*, and the fourth article of Part III. Article 11 showed that a freely falling frame removes uniform gravity, article 12 moved what is left into the geometry of spacetime and its curvature, and article 13 showed that the time part of that geometry changes clock rates. All three describe how matter and light respond to a given geometry. None says where the geometry comes from. This article gives the law that does: Einstein's field equations, which say how the energy, momentum and pressure of matter fix the curvature. It reads the two sides of the equations, shows why the left side takes the form it does, and then recovers Newton's law of gravity from them in the weak-field limit and checks the arithmetic.

![The four parts of the series as a row of boxes, with Part III, General relativity, highlighted, above a strip of twenty numbered cells with cell 14 highlighted.]({{ '/assets/pic/relativity-post-14-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part III, highlighted, covers articles 11 to 16; this is article 14. The grouping is this series' own._

Newtonian gravity has a two-step structure that is easy to overlook because it is so familiar. First, matter determines a potential $$\Phi$$, through the Poisson equation $$\nabla^2\Phi = 4\pi G\rho$$. Second, the potential determines motion, through $$\mathbf{a} = -\nabla\Phi$$. Article 12 rewrote the second step: a freely falling body follows a geodesic of a metric, and in the weak-field limit that metric carries $$\Phi$$ in its time part. What remains is a new first step. It has to say how matter determines the metric, and it has to reduce to the Poisson equation when the field is weak. That is the content of the field equations, and the rest of this article is about what they say and why they are not an arbitrary choice.

## The setting and its conditions

- **Signature and units.** The metric has signature $$(-,+,+,+)$$, the coordinates are $$x^0 = ct$$ and the three space coordinates, and indices run over 0 to 3. Equations that follow are written in these coordinates, so curvature has units of inverse length squared and energy density has units of joules per cubic metre.
- **Classical, not quantum.** Matter is described by classical fields and fluids. Nothing below is a statement about quantum gravity, which article 20 meets.
- **Any coordinates.** The field equations are tensor equations. If they hold in one coordinate system they hold in every one, which is the content of the general principle of relativity. Section 28 of Einstein's book states it as "All Gaussian co-ordinate systems are essentially equivalent for the formulation of the general laws of nature." A specific coordinate system is chosen only to compute, never to define a physical claim.
- **Matter described by its stress-energy.** The source is described by the tensor $$T_{\mu\nu}$$ defined in the next section. Its energy density, as measured by an observer who is at rest relative to the matter, is the component written $$\rho c^2$$ below, with $$\rho$$ the mass density.
- **Weak, static, slow.** The Newtonian limit below assumes $$|\Phi|/c^2 \ll 1$$, a field that does not change with time, and matter whose speeds and pressures are small compared with $$c$$ and $$\rho c^2$$. These are the same conditions as in articles 12 and 13.
- **Constants.** $$G = 6.67430 \times 10^{-11}$$ m$$^3$$ kg$$^{-1}$$ s$$^{-2}$$ and $$c = 299792458$$ m/s are standard values and were not re-sourced. $$GM$$ and $$R$$ for Earth are the values of article 13.
- **Own calculations.** Every number labelled as computed here was produced in code and checked a second way, as listed in the section Checking the calculations.

## What the equations connect

The field equations connect two things. On one side is the content of spacetime: the energy, momentum, pressure and stresses of matter and fields. On the other is the curvature of the metric. A compact form, in the conventions of Carroll's lecture notes, is

$$G_{\mu\nu} = \kappa\,T_{\mu\nu}, \qquad G_{\mu\nu} \equiv R_{\mu\nu} - \tfrac{1}{2} R\,g_{\mu\nu}, \qquad \kappa = \frac{8\pi G}{c^4}.$$

Here $$G_{\mu\nu}$$ is the Einstein tensor, built from the metric and its first and second derivatives; $$R_{\mu\nu}$$ and $$R$$ are the Ricci tensor and Ricci scalar, which come from the curvature of article 12 by averaging; and $$T_{\mu\nu}$$ is the stress-energy tensor. The constant $$\kappa$$ is fixed below by comparison with Newton. Because both sides are symmetric, there are ten equations, not one.

![Left: a four-by-four table of the components of the stress-energy tensor, with the energy density in the top-left cell, energy flux and momentum density in the top row and left column, and pressures on the diagonal. Right: a loop in which matter and fields determine the curvature of the metric through the field equations, curvature determines free-fall paths, and the resulting motion changes the matter.]({{ '/assets/pic/relativity-post-14-loop.png' | relative_url }})
_Left: the ten independent components of the stress-energy tensor. Right: what the equations tie together. The loop is a reading aid; the equations hold at every event at once, not one step after another._

Einstein Online describes this loop in words: "A given configuration of matter distorts spacetime geometry (not only because of mass, but also with its energy, inner tensions or pressure) and this distorted geometry makes matter move in certain ways." The parenthesis matters. In Newtonian gravity the source of the field is mass density alone. In the field equations the source is the full tensor, and the two parts that Newton lacks, momentum and pressure, are exactly what the next section examines.

## The right side: stress-energy

The stress-energy tensor $$T_{\mu\nu}$$ collects, at each event, how much energy, momentum and stress the matter and fields carry. Its components have the meanings drawn in the figure. For an observer moving with the matter:

- $$T_{00}$$ is the energy density. For slow matter it is almost entirely rest energy, $$\rho c^2$$, which ties it to article 10's statement that mass is a form of energy.
- $$T_{0i}$$ and $$T_{i0}$$ are the momentum density and the energy flux, which are equal up to factors of $$c$$.
- $$T_{ij}$$ are the stresses, the flow of the $$i$$-th component of momentum across a surface perpendicular to direction $$j$$. The diagonal entries are pressures and the off-diagonal entries are shears.

Two simple cases show the range. A cloud of dust, particles at rest with no pressure, has only $$T_{00} = \rho c^2$$. A perfect fluid at rest, which is a good model for gas inside a star, has $$T_{00} = \rho c^2$$ and equal pressures $$T_{xx} = T_{yy} = T_{zz} = p$$, with no shears. This form is a standard definition, not a result of this article, and it is used below only as a model.

Article 10 also said that a light beam carries energy and momentum even though it has no rest mass. Because the source is the tensor and not the mass, light and other fields gravitate too. That is the reason Newton's picture, in which only a quantity called mass attracts, is replaced by something wider.

## The left side: a measure of curvature

Article 12 introduced the Riemann tensor, the complete local description of curvature, and showed that it governs the tidal acceleration between neighbouring free-falling bodies. In the weak-field metric, the tidal tensor $$R^i{}_{0j0}$$ equals the second derivative $$\partial_i\partial_j\Phi/c^2$$. This was checked symbolically for this article: for the metric $$ds^2 = -(1+2\Phi/c^2)\,c^2dt^2 + (1-2\Phi/c^2)(dx^2+dy^2+dz^2)$$ with an arbitrary function $$\Phi(x,y,z)$$, the tidal components, expanded to first order in $$\Phi$$, are $$\partial_i\partial_j\Phi/c^2$$.

The Ricci tensor is built from Riemann by adding up, or contracting, some of its components. The time-time component is the sum of the three diagonal tidal entries:

$$R_{00} = \sum_i R^i{}_{0i0} = \frac{\nabla^2\Phi}{c^2}.$$

This has a direct physical reading. Take a small ball of dust particles at rest relative to one another and let them fall freely. To first order, the initial fractional acceleration of the ball's volume is $$-c^2 R_{00} = -\nabla^2\Phi$$. The Ricci tensor measures how a volume of freely falling matter is squeezed or stretched. Carroll's notes describe the same split: "The Ricci tensor and the Ricci scalar contain information about 'traces' of the Riemann tensor," and the Weyl tensor is the part "which the Ricci tensor doesn't tell us about." The trace is what matter's energy density produces directly. The rest of the Riemann tensor describes tides that change a ball's shape without changing its volume, and is not fixed algebraically by the matter at the same point.

This split explains the content of the equations. The right side is a few numbers per event. The left side is ten combinations of curvature components, in which the second derivatives of the metric appear. Together the equations are second-order differential equations for the metric, much as the Poisson equation is a second-order differential equation for $$\Phi$$.

## Finding the left side: Newton's equation as a guide

How can one find the left side? Einstein's own route was long, and the paper at the end of it is read below. A shorter and standard route is the informal argument in Carroll's notes. It starts from the aim: "we would like to find an equation which supersedes the Poisson equation for the Newtonian potential". The Poisson equation has the second derivative of the potential on the left and the mass density on the right. A relativistic version should have second derivatives of the metric on the left and the stress-energy on the right, and both sides should be tensors, so that the equation holds in every coordinate system.

The first guess is the simplest one. The weak-field calculation above gave $$R_{00}$$ in terms of $$\nabla^2\Phi$$, so try

$$R_{\mu\nu} = \kappa\,T_{\mu\nu}.$$

**It fails.** Carroll states the reason as a problem with conservation of energy. The argument has three steps, and the left side of the figure below displays them.

![Two columns of reasoning steps. The left column, headed First guess, R mu nu equals kappa T mu nu, has three steps from the contracted Bianchi identity and matter conservation to the conclusion that T would be constant everywhere, ending in a red box saying that it fails because T is zero in vacuum and not zero in matter. The right column, headed Replacement, G mu nu equals kappa T mu nu, has three steps ending in a green box saying that it works with no new condition on T.]({{ '/assets/pic/relativity-post-14-conservation.png' | relative_url }})
_Why the Ricci tensor alone cannot be the left side, and why the Einstein tensor can. The steps are Carroll's argument, shown here in a figure drawn for this series._

1. **Geometry gives an identity.** For any metric, the curvature obeys the contracted Bianchi identity, $$\nabla^\mu R_{\mu\nu} = \tfrac{1}{2}\nabla_\nu R$$. It is a fact about geometry, true whatever matter is present.
2. **Matter gives a conservation law.** Energy and momentum conservation, in a curved spacetime, is $$\nabla^\mu T_{\mu\nu} = 0$$. If $$R_{\mu\nu} = \kappa T_{\mu\nu}$$, this says $$\nabla^\mu R_{\mu\nu} = 0$$.
3. **The two collide.** Putting 1 and 2 together gives $$\nabla_\nu R = 0$$. Taking the trace of the guess gives $$R = \kappa T$$, so $$\nabla_\nu T = 0$$, and the scalar $$T$$ would have to be the same everywhere. Carroll's comment: "This is highly implausible, since T = 0 in vacuum while T > 0 in matter." And then: "We have to try harder."

The repair uses the identity instead of fighting it. Move the troublesome half-term to the left side and define

$$G_{\mu\nu} = R_{\mu\nu} - \tfrac{1}{2}R\,g_{\mu\nu}.$$

The contracted Bianchi identity says exactly that this combination has zero divergence, $$\nabla^\mu G_{\mu\nu} = 0$$, for every metric. The equation $$G_{\mu\nu} = \kappa T_{\mu\nu}$$ is then consistent with $$\nabla^\mu T_{\mu\nu} = 0$$ instead of forcing it to be false, because the divergence of the left side vanishes automatically and the same must hold on the right. The equation takes the matter conservation law as a consequence of the geometry. In this sense it is the Bianchi identity, and not a separate postulate, that makes energy and momentum conservation work in a curved spacetime. Carroll sums up the check: the right side is "a symmetric and conserved (0, 2) tensor" and the left is one "constructed from the metric and its first and second derivatives."

**Both facts checked symbolically.** For this article, the divergence $$\nabla_\mu G^\mu{}_\nu$$ was computed for the general static spherical metric $$ds^2 = -A(r)\,dt^2 + B(r)\,dr^2 + r^2 d\Omega^2$$ with $$A$$ and $$B$$ left as arbitrary functions, and it simplified to zero in all four components. The same code found that $$\nabla_\mu R^\mu{}_\nu$$ is not zero in general: its radial component is a long expression in derivatives of $$A$$ and $$B$$ that vanishes only for special choices. So the Ricci tensor alone is not conserved, and the Einstein tensor is.

## How Einstein reached it

Einstein did not take the route above. His paper "The Field Equations of Gravitation" in the 1915 Sitzungsberichte of the Prussian Academy, read here in an English translation on Wikisource, opens by recalling two earlier reports on the same subject, cited as pages 778 and 799 of the 1915 volume. It describes his line of development: first equations that contained Newton's theory as an approximation, then a version that corresponded to generally covariant equations only with the coordinates specialised so that $$\sqrt{-g} = 1$$ and with the added hypothesis that the scalar of the energy tensor of matter vanishes. The paper then says: "Recently I find now, that one is able to dispense with hypothesis concerning the energy tensor of matter". It adds that "The field equations for vacuum, upon which I based the explanation of the perihelion motion of mercury, remain untouched by this modification." The change is to include a term with the trace $$T$$ on the right side. Equation (2a) of the paper has the form $$G_{im} = -\varkappa\,(T_{im} - \tfrac{1}{2}g_{im}T)$$ in the translation, with his sign conventions and his own symbols. That is the trace-reversed form $$R_{\mu\nu} = \kappa(T_{\mu\nu} - \tfrac{1}{2}T g_{\mu\nu})$$, which is algebraically the same equation as $$G_{\mu\nu} = \kappa T_{\mu\nu}$$ because taking the trace of one gives the other; Carroll writes this form as equation 4.45.

The paper also states the role of conservation. Multiplying his equation (6) by a derivative of the inverse metric and summing gives, in his words, "the conservation law for matter and the gravitational field together". His version of the conservation law includes a quantity $$t_\sigma{}^\lambda$$, which he calls, in quotation marks, the "energy tensor" of the gravitational field. The covariant form used today, $$\nabla^\mu T_{\mu\nu} = 0$$, puts the gravitational part into the covariant derivative. The two statements are different ways of writing the same exchange of energy between matter and the field. His equation (10) shows that, with the added term, differentiating the trace equation yields no new condition on the matter beyond the momentum-energy theorem, which is the same point as the Bianchi-identity argument above. The paper closes with a claim of finality: "By that, the general theory of relativity as a logical building is eventually finished." The same paragraph says that the relativity postulate "is directed with stringent necessity to a very specific theory of gravitation that explains the perihelion motion of mercury." And it contains a retraction: "My opinion regarding this issue, recently expressed at this place, was erroneous."

Carroll's notes add a different historical point, which this article reports as his and has not checked against the primary papers: "In fact the equations were first derived by Hilbert, not Einstein, and Hilbert did it using the action principle." He adds that Hilbert had been inspired by Einstein's previous papers and that Einstein derived the equations independently, so the equations are named after Einstein and the action after Hilbert. The action route is a second way to the same equations. Carroll argues that the Ricci scalar is the only independent scalar that can be built from the metric with no more than second derivatives, so that Hilbert "figured that this was therefore the simplest possible choice for a Lagrangian."

## What the field equations do not follow from

A tempting summary is that the field equations follow from the equivalence principle. They do not. The equivalence principle, as article 11 stated it, is a local statement: in a small enough freely falling frame the physics is that of special relativity. It supports the idea that gravity is geometry and it gives the clock-rate result of article 13, but it says nothing about how matter sources curvature. That needs more.

Einstein's own account in section 29 of his book lists what more. After describing how the behaviour of rods, clocks and free bodies follows from a transformation of coordinates, he says that the general law of the field of gravitation requires a generalisation, which "can be obtained without caprice" if it meets three demands. The first is that the generalisation must satisfy the general postulate of relativity: "The required generalisation must likewise satisfy the general postulate of relativity." The second is that, for matter in the domain, only its inertial mass, and so only its energy, matters for exciting the field. The third is: "Gravitational field and matter together must satisfy the law of the conservation of energy (and of impulse)."

These demands are strong, and they have already done a lot: the tensor form, the energy source, and the conservation law gave the argument above. Even so, they do not single out one equation. Carroll's notes show a freedom that the three demands allow, a cosmological term. Adding $$\Lambda g_{\mu\nu}$$ to the left side gives $$R_{\mu\nu} - \tfrac{1}{2}R g_{\mu\nu} + \Lambda g_{\mu\nu}$$, and Carroll notes that the extra piece "is automatically conserved by metric compatibility." So the conservation requirement alone cannot exclude it, and the value of $$\Lambda$$ has to be decided by measurement. The notes tell the history: the term "was originally introduced by Einstein after it became clear that there were no solutions to his equations representing a static cosmology," and "George Gamow has quoted Einstein as calling this the biggest mistake of his life." Whether the term is there, and what it means as the energy density of the vacuum, belongs to later articles; the point here is that the field equations rest on three inputs, not on the equivalence principle alone. Those inputs are general covariance, a stress-energy source, and local conservation. Simplicity, as in the Hilbert action, and the check against Newton, which fixes $$\kappa$$, complete the choice.

## The Newtonian limit

The check against Newton is the central test of the argument so far. Here are the steps, using only the weak-field, static and slow-matter conditions.

**Step 1: the source.** For slow matter, the rest energy dominates, so $$T_{00} = \rho c^2$$ and the other components are smaller by factors of $$v^2/c^2$$ or $$p/\rho c^2$$. The trace is $$T = g^{00}T_{00} = -\rho c^2$$ to lowest order.

**Step 2: use the trace-reversed form.** The equation $$R_{\mu\nu} = \kappa(T_{\mu\nu} - \tfrac{1}{2}T g_{\mu\nu})$$, with $$g_{00} = -1$$, gives the time-time component

$$R_{00} = \kappa\left(\rho c^2 - \tfrac{1}{2}\rho c^2\right) = \tfrac{1}{2}\kappa\,\rho c^2.$$

**Step 3: the geometry.** The weak-field result above gives $$R_{00} = \nabla^2\Phi/c^2$$.

**Step 4: equate.**

$$\frac{\nabla^2\Phi}{c^2} = \tfrac{1}{2}\kappa\,\rho c^2 \quad\Longrightarrow\quad \nabla^2\Phi = \tfrac{1}{2}\kappa c^4\,\rho.$$

This is the Poisson equation if $$\tfrac{1}{2}\kappa c^4 = 4\pi G$$, that is, if $$\kappa = 8\pi G/c^4$$. Carroll's notes make the same comparison and conclude "But this is exactly (4.36), if we set $$\kappa = 8\pi G$$" in units with $$c = 1$$. The constant is therefore fixed by Newton's law, not predicted: the structure of the equation comes from conservation and the Bianchi identity, and the number $$8\pi G/c^4$$ comes from matching the weak-field limit. Its value is $$2.0766 \times 10^{-43}$$ s$$^2$$ kg$$^{-1}$$ m$$^{-1}$$.

Einstein's book states the result, without the steps, in section 29: "If we confine the application of the theory to the case where the gravitational fields can be regarded as being weak, and in which all masses move with respect to the coordinate system with velocities which are small compared with the velocity of light, we then obtain as a first approximation the Newtonian theory." He adds that "the latter theory is obtained here without any particular assumption, whereas Newton had to introduce the hypothesis that the force of attraction between mutually attracting material points is inversely proportional to the square of the distance between them." Read in context, this is a statement about what remains once the field equations are accepted. It is not a derivation from nothing: the equation's form and the constant $$\kappa$$ were chosen with the Newtonian answer in view.

**The inverse square law.** The remark about the inverse square is worth making concrete. Outside a spherically symmetric source, $$\rho = 0$$ and the equation becomes $$\nabla^2\Phi = 0$$. For a function of the distance $$r$$ alone this reads $$\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{d\Phi}{dr}\right) = 0$$, so $$r^2\,d\Phi/dr$$ is constant, $$\Phi = -GM/r$$ plus a constant, and the acceleration $$-d\Phi/dr = -GM/r^2$$ falls off as $$1/r^2$$. The power is the one the Laplace operator in three space dimensions gives. It comes out of the equation and was not put into it.

![Left: the Newtonian potential of a uniform-density ball in units of GM over R, a parabola inside the surface joining smoothly to minus GM over r outside. Right: the spherical Laplacian of that potential, computed by finite differences of the plotted curve, which matches a step function equal to 4 pi G rho inside and zero outside.]({{ '/assets/pic/relativity-post-14-newtonian.png' | relative_url }})
_A uniform-density ball with Earth's mass and radius. Left: its Newtonian potential. Right: the Laplacian of that potential, found by finite differences of the plotted curve, against the source $$4\pi G\rho$$. They agree to within the finite-difference error away from the surface. This is a check of the Poisson equation on a known potential, drawn for this series._

## A worked example: a ball of dust inside the Earth

To see the equations at work, take an Earth model with uniform density and a small ball of dust particles, initially at rest, falling inside it. The model is the simplest one and is not the real Earth, whose density increases toward the centre. With the values of article 13, $$GM = 3.986004418 \times 10^{14}$$ m$$^3$$/s$$^2$$ and $$R = 6.371 \times 10^6$$ m, the following numbers were computed for this article.

- **Mean density.** $$M = GM/G = 5.97217 \times 10^{24}$$ kg, so $$\rho = M/(\tfrac{4}{3}\pi R^3) = 5513.4$$ kg/m$$^3$$.
- **The source.** $$4\pi G\rho = 4.6242 \times 10^{-6}$$ s$$^{-2}$$. The same number follows from $$3GM/R^3$$, because $$M = \tfrac{4}{3}\pi R^3\rho$$.
- **The potential inside.** For uniform density, $$\Phi = GM(r^2 - 3R^2)/(2R^3)$$ inside and $$-GM/r$$ outside. They match in value and slope at $$r = R$$. A symbolic check gave $$\nabla^2\Phi = 3GM/R^3$$ inside, equal to $$4\pi G\rho$$, and $$0$$ outside.
- **The tidal tensor inside.** $$\partial_i\partial_j\Phi = (GM/R^3)\,\delta_{ij}$$, which is $$1.5414 \times 10^{-6}$$ s$$^{-2}$$ in each direction. Each dust particle's separation from the ball's centre therefore obeys $$\ddot x = -(GM/R^3)\,x$$ along every axis, and the ball's volume goes as $$\cos^3(\omega t)$$ with $$\omega^2 = GM/R^3$$.
- **The volume.** The initial fractional acceleration of the volume is $$-3\omega^2 = -4.6242 \times 10^{-6}$$ s$$^{-2}$$, which is $$-4\pi G\rho$$, as the reading of $$R_{00}$$ above requires. A numerical second difference of $$\cos^3(\omega t)$$ gave the same value. The characteristic time $$1/\sqrt{4\pi G\rho}$$ is 465.0 s, or 7.75 minutes.

Now translate to curvature. Dividing by $$c^2$$ gives $$R_{00} = 5.1451 \times 10^{-23}$$ m$$^{-2}$$, and the other route, $$\tfrac{1}{2}\kappa\rho c^2$$, gives the same number. A length can be made from it: $$1/\sqrt{R_{00}} = 1.394 \times 10^{11}$$ m, which is 0.932 astronomical units. Earth's radius is only $$4.6 \times 10^{-5}$$ of that length. Earth's interior is curved in the sense of article 12, and the curvature is tiny on the scale of the planet. The reason lies in the size of $$\kappa$$. Its inverse, $$c^4/(8\pi G) = 4.815 \times 10^{42}$$ J/m$$^3$$, is the energy density per unit of curvature in inverse square metres. Earth's own energy density, $$\rho c^2 = 5.0 \times 10^{20}$$ J/m$$^3$$, is about 22 orders of magnitude short of what is needed for one unit. In that sense the field equations describe an extremely stiff medium: it takes an enormous energy density to curve spacetime noticeably.

## Pressure gravitates

Newton's source is $$\rho$$. The field equations have a further term, shown by the same trace-reversed form but with pressure kept. For a perfect fluid at rest, with $$T_{00} = \rho c^2$$ and $$T_{ii} = p$$, the trace is $$T = -\rho c^2 + 3p$$ and the time-time equation becomes

$$R_{00} = \tfrac{1}{2}\kappa\left(\rho c^2 + 3p\right).$$

This was confirmed with symbolic algebra. The combination $$\rho + 3p/c^2$$ is the effective source of the Newtonian-like field: pressure adds to the pull of gravity, and does not relieve it. The reason is the one stated above, that the source is the whole stress-energy tensor and not a mass. Einstein Online's wording, "not only because of mass, but also with its energy, inner tensions or pressure", describes the same fact.

For ordinary matter the term is small. In the uniform-density Earth model, Newtonian hydrostatic balance gives a central pressure $$p_c = \tfrac{2\pi}{3}G\rho^2R^2 = 1.7247 \times 10^{11}$$ Pa, and the ratio to the energy density is $$p_c/(\rho c^2) = GM/(2Rc^2) = 3.48 \times 10^{-10}$$. The pressure term, three times that, adds about $$1.0 \times 10^{-9}$$ of the leading source at the centre. This is an estimate from a Newtonian model, not a GR calculation of Earth's structure, but it shows the order. The term is negligible for planets and matters where pressure approaches the energy density, which article 15 and the compact objects of later articles reach.

## What fixes the space part of the metric

The weak-field metric of article 12 had two potentials-worth of freedom. A static metric could in principle have the form $$-(1+2\Phi/c^2)\,c^2dt^2 + (1-2\Psi/c^2)\,d\mathbf{x}^2$$, with the time part and the space part set by different functions. Newtonian gravity alone says only that the time part holds the Newtonian potential. What fixes the space part?

The field equations do. The first-order Einstein tensor for this metric, computed symbolically for this article with $$\Phi$$ and $$\Psi$$ independent, has these relevant results.

- $$G_{00} = 2\nabla^2\Psi/c^2$$. The energy density sets the spatial potential $$\Psi$$ through a Poisson equation.
- The off-diagonal spatial components are $$G_{xy} = -\partial_x\partial_y(\Phi - \Psi)/c^2$$, and the diagonal ones are built from the same difference.
- The time-space components are zero for a static field.

For dust or any matter whose pressures are negligible, the spatial components of $$T_{\mu\nu}$$ are negligible at this order, so the spatial equations require $$\partial_i\partial_j(\Phi - \Psi) = 0$$ and its traces. With the potentials vanishing at large distance, that means $$\Psi = \Phi$$. This is the factor $$1 - 2\Phi/c^2$$ that article 12 wrote in front of the space part of the metric, and here the field equations supply it. A calculation with $$\Psi = \Phi$$ confirmed that all first-order spatial components of $$G_{\mu\nu}$$ then vanish and that $$G_{00} = 2\nabla^2\Phi/c^2$$ is the only nonzero one, which is what the Newtonian limit above used.

This is more than Newton's theory contains. Newtonian gravity has a potential for the time part and no statement about space. The field equations predict that space is curved by a matching amount, and the matter of light travel makes the point practical. A light ray satisfies $$ds^2 = 0$$, which involves both parts of the metric. In this metric, the coordinate speed of light is $$c\sqrt{(1+2\Phi/c^2)/(1-2\Psi/c^2)}$$, which is about $$c(1 + (\Phi + \Psi)/c^2)$$. With only the time part, the correction would be half as large, so a measurement of how light bends tests the spatial factor that the equations fix. The calculation of the deflection angle is not done here, and the measurements belong to article 18.

## Properties of the equations

**Ten equations, six independent.** $$G_{\mu\nu}$$ and $$T_{\mu\nu}$$ are symmetric, so there are ten equations for the ten independent components of the metric. The Bianchi identity $$\nabla^\mu G_{\mu\nu} = 0$$ is four relations among the equations, leaving six truly independent ones. Carroll reads this as appropriate: a solution in one coordinate system is a solution in every other, so four of the metric's functions are not physical, and the equations constrain the other six.

**Nonlinear.** Carroll's notes: "The equations are also nonlinear, so that two known solutions cannot be superposed to find a third." In Newtonian gravity the potential of two masses is the sum of the potentials of each. This fails outside the weak-field limit, because the gravitational field itself carries energy and so acts as a source. Einstein Online makes the same point from another side, listing among the effects Newton's description lacks "the way in which gravity can, in a well-defined way, sometimes be 'its own source'". The notes add: "It is therefore very difficult to solve Einstein's equations in any sort of generality". Exact solutions generally come from assumed symmetries.

**Empty space need not be flat.** In vacuum, with $$T_{\mu\nu} = 0$$, the trace-reversed form gives $$R_{\mu\nu} = 0$$. This says the Ricci tensor vanishes. It does not say the whole Riemann tensor vanishes, because the Weyl part is not a trace and is not constrained algebraically. The Schwarzschild metric, which article 15 studies, is the standard example. A symbolic calculation for this article showed that all components of the Ricci tensor of $$ds^2 = -(1-2m/r)\,dt^2 + (1-2m/r)^{-1}dr^2 + r^2d\Omega^2$$ vanish, with $$m = GM/c^2$$ in units where $$c = 1$$. The same code showed that changing one function, $$B(r) = 1$$ instead of $$1/(1-2m/r)$$, gives a nonzero $$R_{tt} = m^2/(r^3(2m-r))$$, so the equations do constrain the metric. This check is of the vacuum equation and is not a calculation of the black hole itself.

**The metric is not determined by the source alone.** Solving the equations needs boundary or initial conditions as well as $$T_{\mu\nu}$$, and since the source's motion depends on the geometry, which depends on the source, the equations must be solved together with the matter's own equations of motion. That coupled structure is the loop of the first figure.

## Evidence: what the equations have and have not been checked against

This article is a theoretical one, and its checks are mostly internal. It is worth separating the kinds.

- **Consistency checks made here.** The Newtonian limit is recovered, with the inverse-square law and the value of $$\kappa$$ fixed by matching. The spatial potential is predicted. The Bianchi identity makes the equations compatible with conservation. These show that the equations hold together. They do not show that nature obeys them.
- **What Einstein claimed.** The 1915 paper says the theory "explains the perihelion motion of mercury". The book states that the theory gives a rotation of Mercury's orbit of "43 seconds of arc per century", "a result which is strictly in agreement with observation", and lists two more tests: the bending of light by the Sun, and the shift of spectral lines. Its footnotes credit the light-bending observation to Eddington and others in 1919 and the spectral shift to Adams in 1924. These are Einstein's statements in a popular book. The observations themselves were not examined for this article, and the book is not a substitute for the observational papers.
- **What the earlier articles tested.** Article 13's clock comparisons test the equivalence principle, not the field equations. As that article stated, any theory obeying the equivalence principle predicts the gravitational redshift. The field equations are tested by effects that depend on how the metric responds to a source: the advance of planetary orbits, the bending of light, and the waves of article 16.

Article 18 returns to the tests with the actual measurements. Until then, the correct summary is that the field equations are the simplest equations that satisfy the structural demands above, that they reproduce Newton where Newton works, and that their remaining predictions are the subject of observation, not of this derivation.

## Checking the calculations

The symbolic checks used sympy 1.14.0 and the numbers were checked by a second program using decimal arithmetic. The two programs are kept with the draft.

1. **Weak-field tensors.** For $$ds^2 = -(1+2\epsilon\phi)\,dx_0^2 + (1-2\epsilon\phi)\,d\mathbf{x}^2$$ with $$\phi = \Phi/c^2$$ an arbitrary function, the first-order Einstein tensor has $$G_{00} = 2\nabla^2\phi$$, $$G_{0i} = 0$$ and $$G_{ij} = 0$$; the first-order Ricci component is $$R_{00} = \nabla^2\phi$$; the tidal components are $$R^i{}_{0j0} = \partial_i\partial_j\phi$$; and their trace equals $$R_{00}$$.
2. **Independent spatial potential.** With $$-(1+2\epsilon\phi)dx_0^2 + (1-2\epsilon\psi)d\mathbf{x}^2$$: $$G_{00} = 2\nabla^2\psi$$ and $$G_{xy} = -\partial_x\partial_y(\phi - \psi)$$.
3. **Uniform ball.** $$\nabla^2\Phi = 3GM/R^3$$ inside, $$= 4\pi G\rho$$ when $$GM = \tfrac{4}{3}\pi G\rho R^3$$; $$0$$ outside; value and slope continuous at $$R$$. A finite-difference Laplacian of the plotted curve matched the step source with a maximum relative deviation of $$3.3 \times 10^{-5}$$ inside, excluding points within one percent of the surface.
4. **Bianchi identity.** $$\nabla_\mu G^\mu{}_\nu = 0$$ for all four $$\nu$$ in the general static spherical metric, and $$\nabla_\mu R^\mu{}_\nu - \tfrac{1}{2}\partial_\nu R = 0$$ for all four $$\nu$$; $$\nabla_\mu R^\mu{}_r$$ alone is nonzero.
5. **Schwarzschild.** All Ricci components are zero for $$A = 1-2m/r$$, $$B = 1/A$$.
6. **Pressure term.** $$T = -\rho c^2 + 3p$$, $$R_{00} = \tfrac{1}{2}\kappa(\rho c^2 + 3p)$$ and $$R_{xx} = \tfrac{1}{2}\kappa(\rho c^2 - p)$$ for a perfect fluid at rest in flat coordinates.
7. **Numbers.** $$\kappa = 2.0766474 \times 10^{-43}$$; $$c^4/(8\pi G) = 4.8154539 \times 10^{42}$$; $$M = 5.97217 \times 10^{24}$$ kg; $$\rho = 5513.41$$ kg/m$$^3$$; $$4\pi G\rho = 4.6242 \times 10^{-6}$$ s$$^{-2}$$ by two routes, density and $$3GM/R^3$$; $$GM/R^3 = 1.5414 \times 10^{-6}$$; 465.03 s; $$R_{00} = 5.14511 \times 10^{-23}$$ m$$^{-2}$$ by two routes, $$4\pi G\rho/c^2$$ and $$\tfrac{1}{2}\kappa\rho c^2$$; length $$1.39413 \times 10^{11}$$ m, 0.9319 AU, ratio of Earth's radius to it $$4.56988 \times 10^{-5}$$; $$p_c = 1.72473 \times 10^{11}$$ Pa, $$p_c/(\rho c^2) = 3.48064 \times 10^{-10}$$ by two routes, hydrostatic integration and $$GM/(2Rc^2)$$; three times that, $$1.04419 \times 10^{-9}$$. The number of orders of magnitude, 22, is the logarithm of $$4.8 \times 10^{42}/5.0 \times 10^{20}$$, which is $$9.6 \times 10^{21}$$.
8. **Volume of the dust ball.** A numerical second difference of $$\cos^3(\omega t)$$ at $$t = 0$$ gave $$-4.6242 \times 10^{-6}$$ s$$^{-2}$$, equal to $$-3\omega^2$$.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein, "The Field Equations of Gravitation" (1915), read in full in the English translation on Wikisource. The translation is a community translation, and the original Sitzungsberichte text was not read. It supports the summary of Einstein's route, the equation in its trace-reversed form with his conventions, the conservation statement, and the quoted sentences. The article does not give a date for the paper, because the translated text read does not state one.
2. Einstein, *Relativity: The Special and General Theory*, section 29, in the Project Gutenberg text, read in full. It supports the three demands, the statement of the Newtonian limit, and the statements about Mercury, light bending and spectral shifts, which are Einstein's claims in a popular book. Section 28, on the exact formulation of the general principle, was read for the statement that all Gaussian coordinate systems are equivalent for formulating the laws. The book is a popular exposition, not a research paper.
3. Carroll, *Lecture Notes on General Relativity*, arXiv:gr-qc/9712019, read as extracted text in these places: the Einstein tensor and Weyl tensor passage of the curvature chapter, the field equations by informal argument, the Newtonian limit, the remarks on the number of independent equations and on nonlinearity, the Hilbert action introduction, and the cosmological constant. The extraction garbles some formulas, so equations were checked by recomputation. These are lecture notes, not a peer-reviewed paper, and the Hilbert priority statement is Carroll's.
4. Einstein Online, "General relativity / Elementary Tour part 2: The cosmic dance", and its dictionary entry on Einstein's equation, both read in full. They support the plain-language description and the quotations.
5. The symbolic and numerical checks, the dust-ball and Earth-model examples, the pressure estimate, the spatial-potential result and the vacuum checks are this series' own and are labelled so above.

## Scope

All sources were read on 22 December 2026. Every quotation from a source was checked against the extracted text. Not examined: Einstein's original German papers of November 1915, Hilbert's paper, any primary account of the priority question, the observational papers for Mercury's perihelion, the 1919 eclipse and Adams's 1924 measurement, and any proof that the field equations are the unique equations satisfying given requirements. The cosmological term was read only in Carroll's notes. The stress-energy of a perfect fluid and the definition of the stress-energy components by observer are standard forms used as definitions, not re-sourced. The pressure estimate uses a Newtonian uniform-density model and is an order-of-magnitude illustration, not a structure model of Earth.

The sources are [Einstein's 1915 paper in translation](https://en.wikisource.org/wiki/Translation:The_Field_Equations_of_Gravitation), [Einstein's Relativity, section 29](https://www.gutenberg.org/files/5001/old/5001-h/files/ch29.htm) and [section 28](https://www.gutenberg.org/files/5001/old/5001-h/files/ch28.htm), [Carroll's lecture notes on general relativity](https://arxiv.org/abs/gr-qc/9712019), [Einstein Online's cosmic dance page](https://www.einstein-online.info/en/cosmicDance/) and [its entry on Einstein's equation](https://www.einstein-online.info/en/explandict/einsteins-equation/).

The field equations say that the energy, momentum and pressure of matter set the curvature of the metric, and that the metric in turn tells matter how to fall. The left side is the Einstein tensor because it is the curvature tensor with zero divergence, which makes the equations compatible with conservation of energy and momentum. The constant is fixed by Newton's law, which the weak-field limit returns together with a prediction Newton lacks, the curvature of space. What the equations do not fix on their own are the solutions: they need symmetries, sources and boundary conditions. The most important solution outside a spherical mass is the vacuum geometry that the checks above only touched. Article 15 takes it as far as the horizon, the tides and the limits of the classical description.
