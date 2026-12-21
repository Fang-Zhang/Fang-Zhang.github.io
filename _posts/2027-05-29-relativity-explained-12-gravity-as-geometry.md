---
title: "Relativity, Explained (12/20): Gravity as Geometry"
date: 2027-05-29 05:55:01 +1200
categories: [Science, Physics]
tags: [relativity, general-relativity, gravity, geometry, curvature, geodesics, metric, einstein, series]
math: true
description: "How the leftover tidal effect of article 11 becomes geometry: the metric as the rule for distances, why coordinates are only labels, geodesics as the straightest paths, curvature measured by triangle angles and by the way neighbouring geodesics drift apart, and how a weak-field spacetime metric turns Newton's falling ball and the 2 : -1 : -1 tidal pattern into geodesics and curvature. With exact worked examples on a sphere, a symbolic and numerical check of the weak-field curvature, and a careful account of where the rubber-sheet picture misleads. Twelfth of 20 articles, and the second of Part III."
---

**Where this sits:** Part III of IV - General relativity. This is article 12 of 20 in *Relativity, Explained*, and the second article of Part III. Article 11 ended with a split: a freely falling cabin removes the uniform part of gravity, so locally physics looks like special relativity, but it cannot remove the tidal difference between neighbouring falling paths, which grows with the size of the cabin and the duration of the experiment. This article gives that leftover a home. It introduces the metric, the geodesic and curvature on a surface where all three can be computed and checked, then carries them to spacetime, where free fall becomes a geodesic and the tidal pattern becomes curvature. It also says exactly where the popular rubber-sheet picture helps and where it misleads.

![The four parts of the series as a row of boxes, with Part III, General relativity, highlighted, above a strip of twenty numbered cells with cell 12 highlighted.]({{ '/assets/pic/relativity-post-12-stage.png' | relative_url }})
_The series in four parts and twenty articles. Part III, highlighted, covers articles 11 to 16; this is article 12. The grouping is this series' own._

Article 11 found that gravity has two parts. One part, the uniform pull, disappears when the observer falls freely. The other part, the tidal difference between two free-fall paths, does not disappear in any frame. A well-known mathematical situation behaves in exactly the same way. On a curved surface such as a sphere, a small enough patch is nearly indistinguishable from a flat one, yet no map of a large region is free of distortion. This article treats that parallel as more than a parallel. It shows what the sphere's version of each ingredient is, what the weak-field spacetime version is, and that the ingredients fit together in numbers that can be computed.

## The setting and its conditions

Everything below holds under these conditions.

- **Two kinds of example.** The geometry is first taught on a two-dimensional surface, a sphere of radius $$a$$, because every quantity can be computed and drawn there. Numbers for the sphere use $$a = 6371$$ km, the radius of article 11's Earth, as a pure geometry exercise on an ideal sphere. This is not a statement about the shape of the real Earth.
- **Spacetime in the weak-field regime.** The spacetime examples use a static, weak gravitational field of a point mass, with Newtonian potential $$\Phi = -GM/r$$ and $$GM = 3.986004418 \times 10^{14}$$ m$$^3$$/s$$^2$$, evaluated at $$r = R = 6.371 \times 10^{6}$$ m. At the surface $$|\Phi|/c^2 = 6.96 \times 10^{-10}$$. These are standard values, not re-sourced, and the weak-field metric used below is a working model whose derivation from Einstein's equations is article 14's subject.
- **Coordinates.** A coordinate system is a way of labelling events or points by numbers. Where a spacetime formula is written with $$x^0 = ct$$ the symbol $$c$$ keeps the units of length. The sign convention for the metric in this article is $$(-,+,+,+)$$, so a timelike separation has negative $$ds^2$$. Article 9's interval was $$t^2 - x^2$$; it is the same quantity up to an overall sign.
- **Test bodies.** A test body is small and light enough that its own gravity does not change the field. Spin, charge, drag and thrust are absent.
- **Local** has the sense of article 11: a small cabin and a short time, to the precision of the instruments.

## The metric: the rule that turns coordinates into distances

Einstein's 1916 popular book, in the Project Gutenberg translation, sections 24 and 25, builds the idea from a marble table. Lay a grid of little rods of equal length over the table. If everything goes smoothly, Einstein says, "the points of the marble slab constitute a Euclidean continuum with respect to the little rod." Then heat the middle of the table. Rods in the hot region expand and rods in the cool region do not, so the square-by-square construction fails, even though any two rods can still be laid against each other anywhere. Einstein's conclusion: "The method of Cartesian coordinates must then be discarded, and replaced by another which does not assume the validity of Euclidean geometry for rigid bodies."

The replacement, in section 25, is due to Gauss. Draw an arbitrary family of numbered curves on the surface, call the numbers $$(u, v)$$, and give every point its two numbers. Einstein stresses what these are: "Gauss co-ordinates are nothing more than an association of two sets of numbers with the points of the surface considered." They are labels. What carries the geometry is a rule for the distance $$ds$$ between neighbouring labels, as measured with a little rod:

$$ds^2 = g_{uu}\,du^2 + 2\,g_{uv}\,du\,dv + g_{vv}\,dv^2,$$

where the three numbers $$g_{uu}, g_{uv}, g_{vv}$$ depend on position. This rule is the **metric**. The same section extends it to four dimensions with ten such numbers, and adds a condition that matters later: the method works only when "small parts of the continuum under consideration behave more nearly like a Euclidean system, the smaller the part of the continuum under our notice." That is the mathematical form of article 11's local equivalence.

Two examples show what the metric does and does not tell.

**A flat plane in polar coordinates.** Label points of an ordinary plane by distance $$r$$ from a centre and angle $$\varphi$$. The metric is $$ds^2 = dr^2 + r^2\,d\varphi^2$$. A cell of fixed coordinate size, say $$\Delta\varphi = 30$$ degrees and $$\Delta r = 0.2$$, has a true size that grows with $$r$$, as the left panel of the next figure shows. The metric components depend on position, but this is still a flat plane: a change of labels, from polar to Cartesian, turns the metric into $$dx^2 + dy^2$$. Symbolic computation confirmed that every component of the curvature of this metric is exactly zero.

**A sphere.** On a sphere of radius $$a$$ with colatitude $$\theta$$ (angle from the north pole) and longitude $$\varphi$$, the metric is $$ds^2 = a^2\left(d\theta^2 + \sin^2\theta\,d\varphi^2\right)$$. A step in longitude covers less ground the closer to a pole, and no choice of labels makes this metric equal $$dx^2 + dy^2$$ over a whole region. Computing the curvature symbolically gave a Ricci scalar of $$2/a^2$$, so the Gaussian curvature is $$K = 1/a^2$$, the same at every point.

So a position-dependent metric does not by itself mean curvature, and curvature is what no relabelling removes. Einstein's section 27 says what the labels mean in spacetime: the four coordinates "have not the least direct physical significance, but only serve the purpose of numbering the points of the continuum in a definite but arbitrary manner." What is physical, he argues, is coincidence: "The only statements having regard to these points which can claim a physical existence are in reality the statements about their encounters." Two worldlines either pass through the same event or they do not, whatever the labels. His own phrase for the situation is that "the space-time continuum cannot be regarded as a Euclidean one", which is the general case, corresponding to the heated marble slab. In the same section he notes that in general relativity one cannot "build up a system (reference-body) from rigid bodies and clocks" that indicates position and time directly, the construction used in the early articles of this series.

![Left: a flat plane drawn with polar coordinates, with two coloured cells of the same coordinate size at different radii, the outer one clearly larger. Right: a longitude-latitude chart on which a dashed straight line at 45 degrees north joins two points 90 degrees of longitude apart, and a solid red great-circle arc bulges northward to 55 degrees between the same points.]({{ '/assets/pic/relativity-post-12-chart.png' | relative_url }})
_Left: the metric of a flat plane depends on position in polar coordinates, yet the plane is flat. Right: on a longitude-latitude chart the straight line between two points is not the shortest path on the sphere. The great circle between the same endpoints looks curved on the chart. Both panels are this series' own drawings; the numbers in the right panel are computed below._

## Straightest paths: geodesics

On a plane, a straight line is the shortest path between two points. Sean Carroll's lecture notes on general relativity, read here as the arXiv text, give a second definition that survives curvature: "a straight line is a path which parallel transports its own tangent vector." In words, a path whose direction of travel never turns relative to the surface itself. The path is called a **geodesic**. In any coordinates the condition becomes the **geodesic equation**,

$$\frac{d^2x^\mu}{d\lambda^2} + \Gamma^\mu_{\rho\sigma}\,\frac{dx^\rho}{d\lambda}\frac{dx^\sigma}{d\lambda} = 0,$$

where $$\lambda$$ labels points along the path and the symbols $$\Gamma^\mu_{\rho\sigma}$$, the Christoffel symbols, are built from the first derivatives of the metric. In Cartesian coordinates on a flat plane every $$\Gamma$$ vanishes, and the equation says the second derivative is zero, a straight line. In other coordinates the $$\Gamma$$ terms are what keep a straight path straight. Einstein Online's account, by Markus Pössel, puts the same idea in physical terms: "The closest we can get to the notion of a straight line is a geodesic, a spacetime curve that is as straight as possible."

**Example on the sphere.** On a sphere the geodesics are great circles, such as the equator. Take two points at latitude 45 degrees north, one at longitude 0 and one at 90 degrees east. On a longitude-latitude chart the obvious path between them is the horizontal line along the 45-degree parallel. On the unit sphere its length is $$\cos 45^\circ \times \pi/2 = 1.110721$$. The great circle between the same two points has length $$\arccos(\mathbf{A}\cdot\mathbf{B}) = 1.047198$$, which is exactly $$\pi/3$$. On a sphere of radius 6371 km that is 7076.4 km along the parallel against 6671.7 km along the great circle, a difference of 404.7 km. Both lengths were also computed by integrating $$ds$$ from the sphere's metric along each path, and the integrals agreed to the printed digits. On the chart the great circle bows north to 54.7 degrees latitude, which is why its shape on the chart looks like a detour.

The lesson is about coordinates. The parallel is a straight line on the chart and not a geodesic. The great circle is a geodesic and a curve on the chart. Geodesic status belongs to the geometry, not to how the path looks in one set of labels.

The geodesic equation was also integrated numerically on the unit sphere in $$(\theta,\varphi)$$ labels, starting at 45 degrees north heading 30 degrees north of east, and compared point by point against the great circle built from rotating vectors. Over an arc length of 3.0, close to a half circle, with steps of $$10^{-4}$$, the largest difference was $$1.5 \times 10^{-14}$$. The path stays at least 37.8 degrees from the pole, away from the labels' coordinate singularity.

**In spacetime.** Carroll's chapter 4 states what the equivalence principle implies: "According to the EEP, exactly this equation should hold in curved space", where EEP is Einstein's equivalence principle, stated there as: "In small enough regions of spacetime, the laws of physics reduce to those of special relativity; it is impossible to detect the existence of a gravitational field." The conclusion is "In general relativity, therefore, free particles move along geodesics." Pössel says the same thing in words: "Gravity does not reflect them from their straight lines". Gravity is not a force bending a straight path; it changes what a straightest path is. A freely falling cabin and everything in it follow geodesics of spacetime, which is why article 11's cabin sees no gravity.

For a particle with mass, Carroll shows that the geodesic is a path found by extremising the proper time of article 7, and that "they will turn out to be curves of maximum proper time". On a sphere the geodesic is typically the shortest length; in spacetime a timelike geodesic is the path of maximum elapsed proper time between two events. That is the same fact as the twin paradox's result, that the twin who stays inertial records more time.

## Curvature: what flat patches cannot hide

Picture a small region of a sphere and a small region of a plane. Pössel's text makes the point that a city map treats a part of the Earth's surface as if it were flat, "although, in reality, the city region is part not of a gigantic plane, but of the surface of a gigantic sphere." Only on larger regions does it show. The sphere has two measurable signs.

**Triangle angles.** On a plane the angles of a triangle add to 180 degrees. Take the triangle with one vertex at the north pole and the other two on the equator at longitudes 0 and 90 degrees east. Each side is a geodesic, and all three angles are 90 degrees, so the sum is 270 degrees. The excess, $$\pi/2$$ radians, equals the triangle's area divided by $$a^2$$: the area was computed with the Van Oosterom-Strackee formula, independently of the angle calculation, and also equals one eighth of the sphere's area $$4\pi a^2$$ divided by $$a^2$$, $$1.570796327$$. Pössel describes a triangle of this kind, one side on the equator and two along meridians, and says that "the surplus can, in fact, be used to define a measure for the sphere's curvature". The relation excess $$=$$ area $$/\,a^2$$ is exactly that measure, normalised.

A small triangle shows how well the curvature hides. Take legs of 100 km, one along the equator and one along a meridian from its end, so the right angle is at the corner. The other two angles come out at 45.00352911 degrees each, and the angle sum exceeds 180 degrees by 25.410 arcseconds, matching area$$/a^2$$ from the independent formula, 25.410 arcseconds, for an area of 5000.21 km$$^2$$. The flat-plane estimate, half of 100 km times 100 km, gives 5000 km$$^2$$ and 25.409 arcseconds, so the effect is 25 arcseconds at a scale of 100 km. Small regions are nearly flat. Large regions are not.

**Geodesics that start parallel do not stay parallel.** Carroll's notes remark that "the notion of "parallel" does not extend naturally from flat to curved spaces" and that "on a sphere, certainly, initially parallel geodesics will eventually cross". To measure how fast, he builds a family of neighbouring geodesics and defines the vector $$S^\mu$$ that points from one geodesic to the next. The result, the **geodesic deviation equation**, is

$$\frac{D^2 S^\mu}{dt^2} = R^\mu{}_{\nu\rho\sigma}\,T^\nu T^\rho S^\sigma,$$

with $$T^\mu$$ the tangent to the geodesics and $$R$$ the **Riemann curvature tensor**, built from derivatives of the $$\Gamma$$ symbols. His summary: "the relative acceleration between two neighboring geodesics is proportional to the curvature." And then the sentence that links this article to the last: "Physically, of course, the acceleration of neighboring geodesics is interpreted as a manifestation of gravitational tidal forces."

On a sphere this takes a simple form. Take two meridians that start 1 km apart at the equator, both leaving perpendicular to it. Their separation after a distance $$s$$ along the geodesics is $$\xi(s) = \xi_0\cos(s/a)$$, the solution of $$\xi'' = -\xi/a^2$$ with $$\xi'(0) = 0$$.

| distance travelled $$s$$ | exact great-circle distance between the meridians | $$\xi_0\cos(s/a)$$ |
|---|---|---|
| 0 km | 1.000000 km | 1.000000 km |
| 1000 km | 0.987707 km | 0.987707 km |
| 3000 km | 0.891168 km | 0.891168 km |
| 5000 km | 0.707525 km | 0.707525 km |

The first column of results was computed as the exact distance between the two meridians' points; the second from the formula. A step-by-step numerical solution of $$\xi'' = -\xi/a^2$$ gave the same 0.987707 km and 0.891168 km. The separation reaches zero at $$s = \pi a/2 = 10007.5$$ km, which is the pole.

![Left: an orthographic view of a sphere showing a triangle with vertices A and B on the equator and C at the north pole, shaded, with a 90 degree angle marked at each vertex. Right: a plot of separation divided by starting separation against distance travelled along two meridians, showing a flat dashed line at 1 for the plane and a falling red cosine curve for the sphere, reaching zero at the pole, with blue dots from exact distances lying on the curve.]({{ '/assets/pic/relativity-post-12-sphere.png' | relative_url }})
_Two measurements of the sphere's curvature. Left: a triangle of three geodesics with angle sum 270 degrees. Right: two meridians that start parallel and converge at the pole, with the exact separations (dots) lying on the cosine curve. The drawing is this series' own._

Both signs say the same thing. Curvature is a property of the geometry that shows only over a finite region, grows with the size of the region, and cannot be removed by relabelling. That description of curvature is word for word what article 11 said about the tidal effect.

## Putting gravity in

The step from the sphere to spacetime is to use a metric for spacetime that has the Newtonian field built in. Carroll's Newtonian-limit argument defines the regime by three requirements, "the particles are moving slowly (with respect to the speed of light), the gravitational field is weak (can be considered a perturbation of flat space), and the field is also static (unchanging with time)", and then takes the metric as the flat one plus a small perturbation. For a slowly moving particle the geodesic equation reduces to $$d^2x^i/dt^2 = \tfrac12\,\partial_i h_{00}$$ in his units, which is Newton's equation if $$h_{00} = -2\Phi$$, that is, $$g_{00} = -(1 + 2\Phi)$$ with $$c = 1$$. His conclusion: "we have shown that the curvature of spacetime is indeed sufficient to describe gravity in the Newtonian limit, as long as the metric takes the form" above. He adds that "it remains, of course, to find field equations for the metric" which imply that form. That is the subject of article 14.

The metric used for the numbers below is

$$ds^2 = -\left(1 + \frac{2\Phi}{c^2}\right)c^2\,dt^2 + \left(1 - \frac{2\Phi}{c^2}\right)\left(dx^2 + dy^2 + dz^2\right), \qquad \Phi = -\frac{GM}{r}.$$

The time part is the one Carroll's argument needs. The spatial part, with the opposite sign of $$\Phi$$, is the standard weak-field form and is used here as a working model; it does not appear in the slow-motion derivation. The following checks used it exactly, not linearised.

**Which part moves a slow ball?** Radial free fall in this metric is governed by the geodesic equation with two sources of acceleration: the time part, through $$\Gamma^r_{00}$$, and the space part, through $$\Gamma^r_{rr}$$. At the surface $$c^2\,\Gamma^r_{00} = 9.820250$$ m/s$$^2$$, which is $$GM/R^2$$, the Newtonian value. For a ball moving at 19.819 m/s, the speed after the 20 m drop of article 11, the term from the space part is $$4.37 \times 10^{-15}$$ times as large, which is $$(v/c)^2$$ to the printed digits, about $$4.3 \times 10^{-14}$$ m/s$$^2$$. For a radial light ray the two terms have the same size. So for slow bodies gravity acts almost entirely through the time part of the metric, the factor $$1 + 2\Phi/c^2$$ in front of $$c^2dt^2$$. Why that factor changes clock rates is article 13. Why light responds to both parts, and so bends by a different amount than a slow body, is beyond this article.

**A fall, as a geodesic.** The exact geodesic equation of the radial $$(t, r)$$ part of the metric was integrated for a ball released at rest 20 m above the surface. The coordinate time to fall 20 m was 2.018226145 s. Newton's equation in the same $$1/r^2$$ field, integrated separately, gave 2.018226144 s, a relative difference of $$6.96 \times 10^{-10}$$, which equals $$|\Phi|/c^2$$ at the surface to the printed digits. The constant-gravity formula $$\sqrt{2h/g}$$ gives 2.018221 s. A geodesic of the weak-field metric reproduces the Newtonian drop, to the accuracy that article 11's numbers needed and beyond.

**The tidal pattern, as curvature.** For this metric the curvature components that govern slow neighbours are $$R^i{}_{00j}$$. Computed symbolically from the exact metric and evaluated at the surface, they came out as

$$R^i{}_{00j} = \begin{pmatrix} +3.4301 & 0 & 0 \\ 0 & -1.7150 & 0 \\ 0 & 0 & -1.7150 \end{pmatrix} \times 10^{-23}\ \text{m}^{-2},$$

with the first row and column radial. The Newtonian expectation, $$-\partial_i\partial_j\Phi/c^2$$, evaluated separately from the Hessian of $$\Phi$$, matched to $$1.4 \times 10^{-9}$$ in the radial entry and $$2.1 \times 10^{-9}$$ in the transverse ones, which is the order of the neglected terms. Insert this into the geodesic deviation equation and, for slow neighbours, with $$T^0 \approx 1$$ in units of $$ct$$,

$$\frac{d^2 S^i}{dt^2} = -\,\partial_i\partial_j\Phi\;S^j.$$

For the point mass at the surface the matrix $$-\partial_i\partial_j\Phi$$ is $$\text{diag}(+2,\,-1,\,-1)\times GM/R^3 = \text{diag}(3.082797,\,-1.541399,\,-1.541399)\times 10^{-6}\ \text{s}^{-2}$$ with trace zero. These are exactly article 11's numbers: vertical stretch of $$2GM\,h/R^3$$, which gave 6.17 micrometres per second squared across a 2 m cabin, and horizontal squeeze of $$GM\,L/R^3$$. The tidal effect of article 11 and the curvature of this article are one quantity seen from two sides: the first describes the motion of nearby free-fall bodies, the second the geometry that determines it.

![Left: a ring of free-fall points around a central point above an Earth; red arrows show stretching along the vertical and blue arrows show squeezing along the horizontal. Right: a log-scale horizontal bar chart of term sizes in the radial geodesic equation at the surface: the time part is 9.82 m/s squared for a slow ball and for light, the space part is 4.29e-14 for the slow ball and 9.82 for light.]({{ '/assets/pic/relativity-post-12-weakfield.png' | relative_url }})
_Left: the pattern of relative accelerations around a free-fall point near Earth, in the ratio 2 : -1 : -1 from the calculation; arrow sizes not to scale. Right: the sizes of the two terms of the radial geodesic equation at Earth's surface for a slow ball (19.8 m/s) and a radial light ray. The numbers are this series' own computations in the weak-field metric above._

The size of the curvature explains why nobody notices it. The radial component $$2GM/(c^2R^3) = 3.43 \times 10^{-23}$$ m$$^{-2}$$ corresponds to a length $$1/\sqrt{3.43 \times 10^{-23}\ \text{m}^{-2}} = 1.71 \times 10^{11}$$ m, about 1.14 astronomical units. A 2 m cabin is $$1.2 \times 10^{-11}$$ of that length, so the departures from flat geometry within it are tiny. This conversion of a curvature component into a length is this article's own device to give a sense of scale, not a standard named quantity.

**A uniform field has no such curvature.** The same metric with $$\Phi = g z$$, a uniform field of $$g = 9.8203$$ m/s$$^2$$, gives $$R^z{}_{00z} = 0$$ exactly at $$z = 0$$ in the symbolic computation, even though $$g_{00}$$ is not constant there. A time-time metric component that varies in space is therefore not by itself curvature. This is article 11's uniform-field statement in the new language: the uniform field is accounted for by the labels, the cabin's free-fall frame removes it, and curvature is the part that remains. Only this one component was evaluated for the uniform field.

## The rubber-sheet picture, with its limits

A familiar picture of gravity is a stretched rubber sheet with a heavy ball making a dent, and a marble rolling around the dent. It does get something right: mass is associated with a dent in geometry, and the marble's path is what the dent makes natural. The analysis above shows four places where it misleads.

- **It uses gravity to explain gravity.** The marble rolls into the dent because the real Earth pulls it down. In general relativity the geodesic itself, with nothing pulling, is the explanation.
- **It shows space, and the weak-field calculation says time does the work.** The sheet is a curved two-dimensional space. For a slow body, the calculation above found the space part of the metric contributing about $$(v/c)^2$$ of the time part, $$4 \times 10^{-15}$$ for the 20 m drop. A picture that curves only space, and then asks the marble to follow it at ordinary speeds, leaves out the part that carries nearly all of the effect for such motions. The sheet's depth is best read, by this article's own reading, as the potential $$\Phi$$ in $$g_{00}$$, which makes it a picture of Newton's potential, not of a curved space.
- **It has no tidal pattern.** The ring of free-fall points of the figure above stretches in one direction and squeezes in two, with ratio $$2 : -1 : -1$$. A sheet shows a dent, not this three-direction pattern or the fact that it sums to zero in empty space.
- **It is two dimensional and static.** Spacetime has four dimensions, geodesics go through time, and Pössel's phrase for the dynamic side, which this article does not treat, is that matter and spacetime geometry are in "an ever-ongoing cosmic dance".

What survives is the central idea: free bodies follow the straightest available paths, and mass changes which paths those are.

## Optional algebra

**The sphere's geodesics.** For the metric $$ds^2 = a^2(d\theta^2 + \sin^2\theta\,d\varphi^2)$$ the nonzero Christoffel symbols are $$\Gamma^\theta_{\varphi\varphi} = -\sin\theta\cos\theta$$ and $$\Gamma^\varphi_{\theta\varphi} = \cot\theta$$, as the symbolic computation returned. The geodesic equation becomes

$$\ddot\theta = \sin\theta\cos\theta\,\dot\varphi^2, \qquad \ddot\varphi = -2\cot\theta\,\dot\theta\,\dot\varphi.$$

The second equation says $$\sin^2\theta\,\dot\varphi$$ is constant along a geodesic, the sphere's version of conserved angular momentum, and the integration of these two equations is what the check above compared with great circles. The flat plane in polar coordinates has $$\Gamma^r_{\varphi\varphi} = -r$$ and $$\Gamma^\varphi_{r\varphi} = 1/r$$: nonzero symbols, zero curvature.

**The curvature of the sphere.** The component $$R^\theta{}_{\varphi\theta\varphi} = \sin^2\theta$$ in these coordinates, with the Ricci scalar $$2/a^2$$, so $$K = 1/a^2$$. For geodesics that start parallel at the equator, the deviation equation reduces to $$\xi'' = -K\xi$$, with the solution $$\xi_0\cos(s/a)$$ above. A positive $$K$$ makes geodesics converge. A negative $$K$$, the saddle shape, would make them diverge. Carroll notes that a positively curved space "curves away from them in the same way in any direction, while in a negatively curved space it curves away in opposite directions", the saddle case.

**The weak-field step.** For a static slowly moving particle, $$\Gamma^i_{00} = -\tfrac12\,g^{ij}\partial_j g_{00}$$. With $$g_{00} = -(1 + 2\Phi/c^2)$$ and $$g^{ij} \approx \delta^{ij}$$, $$\Gamma^i_{00} \approx \partial_i\Phi/c^2$$. In the geodesic equation with $$x^0 = ct$$ and $$dt/d\tau \approx 1$$ this gives $$d^2x^i/dt^2 = -\partial_i\Phi$$. In the code the exact Christoffel symbol $$\Gamma^r_{00}$$ of the metric, with the factor $$1/(1 + 2GM/(rc^2))$$ left in, gave $$1.09265 \times 10^{-16}$$ m$$^{-1}$$ at the surface, and $$c^2$$ times it is $$9.820250$$ m/s$$^2$$.

**The curvature step.** Differentiating $$\Gamma^i_{00}$$ once more, $$R^i{}_{00j} \approx \partial_j\Gamma^i_{00} - \dots$$ at first order gives $$R^i{}_{00j} \approx -\partial_i\partial_j\Phi/c^2$$, since the terms made of two $$\Gamma$$s are of second order in $$\Phi/c^2$$. This is the relation the symbolic computation confirmed at the surface for the point mass, to a few parts in $$10^{9}$$. Its trace is $$-\nabla^2\Phi/c^2$$, which is zero outside the mass for a $$1/r$$ potential, the property article 11 noted as the sum $$2 - 1 - 1 = 0$$ and which article 14 returns to. The sign conventions here are Carroll's, which the code uses.

## What this does not mean

**It does not mean space is a literal stretched fabric, or that the geometry is a sheet in a higher-dimensional space.** The metric and curvature are defined from inside, from distances and clock readings among events, as Gauss's method does for a surface without reference to a surrounding space. The marble-table argument of Einstein's section 24 depends on rods, not on a third dimension.

**It does not mean the weak-field metric above is the whole theory.** It is a working form for a static weak field, justified here by its reproduction of the Newtonian limit and its internal consistency, not derived. Where the field equations come from and what they say is the work of article 14.

**It does not mean all coordinate systems are physically equivalent in the sense of equal convenience.** Coordinates are labels and the geometry does not depend on them, but whether a calculation is easy, and whether a pathology such as the pole labels is real or a labelling artefact, depends on the choice. Article 15 meets this with black holes.

**It does not mean geodesic motion is a new force law.** Free bodies move on geodesics. Electric charges, thrust and drag are outside that statement, as in article 11.

**It does not claim the geometric picture is proved by these calculations.** The calculations show that the geometric description reproduces the Newtonian limit and the tidal numbers. That is consistency, and the evidence for general relativity beyond the Newtonian limit comes from the tests treated in article 18 and elsewhere.

## Checking the numbers

Every number was computed in code, and most were checked a second way.

1. **Flat plane in polar coordinates.** Symbolic Christoffel symbols $$\Gamma^r_{\varphi\varphi} = -r$$ and $$\Gamma^\varphi_{r\varphi} = 1/r$$; every Riemann component simplifies to zero.
2. **Sphere.** Symbolic metric $$a^2(d\theta^2 + \sin^2\theta\,d\varphi^2)$$ gave $$R^\theta{}_{\varphi\theta\varphi} = \sin^2\theta$$, Ricci scalar $$2/a^2$$, $$K = a^{-2}$$.
3. **Geodesic equation.** Fourth-order Runge-Kutta integration of the two geodesic equations on the unit sphere, 30000 steps of $$10^{-4}$$, against the great circle $$\cos s\,\mathbf{p} + \sin s\,\mathbf{t}$$: maximum difference $$1.54 \times 10^{-14}$$; closest approach to the pole 37.76 degrees.
4. **Parallel versus great circle.** 45 degrees north from 0 to 90 degrees east: parallel $$1.110721$$ (formula) and $$1.110721$$ (integrated $$ds$$); great circle $$1.047198$$ (arccos formula) and $$1.047198$$ (integrated $$ds$$ along it). For $$a = 6371$$ km, 7076.4 km, 6671.7 km, difference 404.7 km.
5. **Triangles.** The octant: angles 90, 90, 90 degrees, excess $$1.570796327$$ rad, area from the Van Oosterom-Strackee formula $$1.570796327$$. The 100 km triangle: angles 45.00352911, 90, 45.00352911 degrees, excess 25.410 arcseconds, area-based value 25.410 arcseconds, area 5000.21 km$$^2$$; the flat estimate 5000 km$$^2$$ gives 25.409 arcseconds.
6. **Geodesic deviation on the sphere.** Exact distances against $$\xi_0\cos(s/a)$$ at 0, 1000, 3000, 5000 km, listed above and agreeing to six decimals; numerical integration of $$\xi'' = -\xi/a^2$$ gave 0.987707 and 0.891168 km at 1000 and 3000 km; first zero at 10007.5 km. A fifth point at 9997.5 km gave 0.001571 km both ways.
7. **Weak-field curvature.** Symbolic $$R^i{}_{00j}$$ of the exact metric at $$(R, 0, 0)$$, evaluated with 25-digit arithmetic: $$+3.4300745 \times 10^{-23}$$, $$-1.7150372 \times 10^{-23}$$, $$-1.7150372 \times 10^{-23}$$ m$$^{-2}$$. $$-\partial_i\partial_j\Phi/c^2$$ from the Hessian of $$\Phi$$: the same digits; relative differences $$1.39 \times 10^{-9}$$ and $$2.09 \times 10^{-9}$$. The tidal matrix in s$$^{-2}$$: $$3.082797 \times 10^{-6}$$, $$-1.541399 \times 10^{-6}$$, $$-1.541399 \times 10^{-6}$$, trace zero, equal to $$2GM/R^3$$ and $$GM/R^3$$. Across 2 m and 100 m: $$6.1656 \times 10^{-6}$$ and $$3.0828 \times 10^{-4}$$ m/s$$^2$$, as in article 11.
8. **Curvature length.** $$2GM/(c^2R^3) = 3.4301 \times 10^{-23}$$ m$$^{-2}$$; $$1/\sqrt{\ } = 1.7075 \times 10^{11}$$ m $$= 1.14$$ au; 2 m over that is $$1.17 \times 10^{-11}$$.
9. **Which metric part.** $$\Gamma^r_{00} = 1.092650224 \times 10^{-16}$$ m$$^{-1}$$ and $$c^2\Gamma^r_{00} = 9.820250473$$ m/s$$^2$$. Space-part to time-part ratio at 19.819 m/s: $$4.37041 \times 10^{-15}$$, against $$(v/c)^2 = 4.370 \times 10^{-15}$$. For the radial null condition: 1.0.
10. **Geodesic fall.** Radial $$(t, r)$$ geodesic in the exact metric, 20 m from rest: 2.018226145 s. Independent Newtonian integration in the $$1/r^2$$ field: 2.018226144 s. Relative difference $$6.961 \times 10^{-10}$$ against $$|\Phi|/c^2 = 6.961 \times 10^{-10}$$. Constant-$$g$$ formula 2.018221 s.
11. **Uniform field.** $$R^z{}_{00z}$$ at $$z = 0$$ for $$\Phi = gz$$, exact symbolic: 0.

## What the sources support

This is this article's own reading, one statement per source.

1. Einstein, *Relativity: The Special and General Theory*, sections 24, 25 and 27, in the Project Gutenberg translation, read in full. They support the marble-table construction, the Gaussian coordinates and the metric as a distance rule, the requirement that small parts behave nearly like Euclidean ones, the statement that spacetime coordinates are arbitrary labels, and the claim that coincidences are what carry physical content. It is a popular exposition, not his 1916 research paper, which was not read. The metric formulas here are written out independently, not quoted from it. Sections 26 and 28 were not read.
2. Carroll, *Lecture Notes on General Relativity*, arXiv:gr-qc/9712019, read as extracted text: the section on geodesics (parallel transport and the proper-time definition), the geodesic deviation section including its derivation and the sentences quoted, the opening of chapter 4 on the equivalence principles, and the Newtonian-limit derivation with its conclusion. The remainder of the 500,000-character text was not read, and the extraction contains some garbled formulas, so equations were checked by recomputation, not copied. These are graduate lecture notes from 1997, not a peer-reviewed paper; the claims used are standard, and each calculation in this article was verified independently.
3. Markus Pössel, "Gravity: from weightlessness to curvature," *Einstein Online* (2005), read in full. It supports the sphere and triangle account, the city-map point, the definition of the geodesic as a path as straight as possible, and the claim that gravity changes what a straightest path is. The phrases "relative gravity" and "intrinsic gravity" are the page's own labels for the two parts of gravity and are used here only as quoted.
4. The metric and Christoffel computations, all numerical integrations, triangle and deviation checks, the weak-field curvature, the uniform-field result, the length-scale conversion and every comparison are this series' own and are labelled so above.

## Scope

All sources were read on 22 December 2026. Einstein was read in English translation. Every quotation from a source was checked against the extracted text; the page text of Carroll's notes was compared allowing for its formula-extraction noise. Not examined: Gauss's and Riemann's original papers, Einstein's 1915 and 1916 research papers, the definition and properties of parallel transport and the Riemann tensor beyond what the quoted passages state, the Einstein field equations, spatial curvature and Flamm's paraboloid, tests of light bending, and any measurement of curvature. The standard Earth values were not re-sourced. Calculations were run in code in the ways listed above.

The sources linked above are [Einstein's Relativity, section 24](https://www.gutenberg.org/files/5001/old/5001-h/files/ch24.htm), [section 25](https://www.gutenberg.org/files/5001/old/5001-h/files/ch25.htm) and [section 27](https://www.gutenberg.org/files/5001/old/5001-h/files/ch27.htm), [Carroll's lecture notes on general relativity](https://arxiv.org/abs/gr-qc/9712019) and [Pössel's Einstein Online article](https://www.einstein-online.info/en/spotlight/geometry_force/).

The metric is the rule that turns coordinate labels into distances and times. Geodesics are the straightest paths that rule allows, and free bodies follow them. Curvature is what remains when a patch is as flat as labels can make it: it shows in triangle angles on a sphere, in neighbouring geodesics drifting together or apart, and in spacetime as the tidal pattern of article 11. Gravity enters the slow-motion world mainly through the time part of the metric. Article 13 follows that thread: what a time-dependent clock rate in the metric means, how it is measured, and what gravitational redshift tests.
