n_T = 100
grille = [Tinf * (i / (N_T - 1))**3 for i in range(n_T)]
# Maillage pour afficher le champ de vecteurs
maillage = ot.IntervalMesher([12]*2).build(ot.Interval([0.0] * 2, [1.0] * 2))
points = maillage.getVertices()
champ = ot.Field(maillage, Phi(points))
ot.ResourceMap.SetAsScalar("Field-ArrowScaling", 1.0)
g = champ.draw()
g.setTitle("Trajectoires Lotka-Volterra")
g.setXTitle(r'$u$')
g.setYTitle(r'$v$')
g.setLegendPosition("topleft")
nuage = ot.Cloud(points)
nuage.setColor("black")
g.add(nuage)
# Un ensemble de trajectoires
palette = ot.Drawable.BuildDefaultPalette(10)
for i in range(10):
    v_0 = 0.1 + 0.1 * i
    uv = ...
    trajectoire = ot.Curve(uv)
    trajectoire.setLineWidth(2)
    trajectoire.setColor(palette[i])
    trajectoire.setLegend(rf"$v_0=${v_0:<.1g}")
    g.add(trajectoire)
view = otv.View(g, (800, 600), square_axes=True)
view.save("Figures/ODELotkaVolterra.pdf")
view.close()
# Pour afficher la figure dans une cellule de notebook
g
# Pour produire le fichier PDF contenant la figure
# view=otv.View(g,(800,600),square_axes=True)
# view.save("ODELotkaVolterra.pdf")
# view.close()
