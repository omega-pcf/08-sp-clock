# Handoff — Twistores, holografía y la quinta dirección

## 0. Qué es este documento

Es el traspaso de dos respuestas del chat del 11 de diciembre de 2026 sobre cómo se conecta el paper *The Lifetime of a Superposition as the Clock of a Level* con la teoría de twistores de Penrose y con la holografía. Este material no entra en ese paper. Reúne:

- el desarrollo de las dos respuestas, ordenado por tema;
- lo que ya está en el corpus (ART9 v199, CW6);
- el estatus de cada afirmación;
- lo que queda abierto;
- el código que comprueba lo verificable (T1–T10, todos OK) y su salida.

No dice en qué artículo ni dónde va cada pieza: eso lo decide un sprint.

## 1. Punto de partida en el corpus

- **ART9, toro de Clifford.** El toro cuadrado (τ = i) es el toro de Clifford en S³. Los toros que foliarizan S³, |z₁| = cos η y |z₂| = sin η, son planos de módulo τ = i·tan η. Con tan η\_n = φ^(−2n) son los toros ventana, y se cruzan con la torre solo en el nivel 0, donde el toro ventana es el de Clifford.
- **ART9, sobre la fibración.** «Nor does a fibration select»: la fibración de Hopf que usa la holografía es homogénea. Lo que escoge el toro es el espejo (η = π/4), y lo que escoge los niveles es φ.
- **ART9, Hopf y ABJM.** La secuencia de las cuatro fibraciones de Hopf, y ABJM: S⁷ → CP³ a lo largo de la fibra circular.
- **ART9, banda de Möbius.** En cada nivel, el diámetro de la fibra de módulo ½ gira media vuelta en el periodo τ(σ) y barre una banda de una sola cara; zτ = M\_PCF.
- **ART9, operador.** Los saltos del operador son φ² y φ⁻². La suma de los saltos es 3 (aridad) y el cociente φ⁻⁴ (exponente d = 4). La curva del toro y² = 4x³ − g₂x − g₃ tiene sus dos casos especiales en el toro cuadrado (g₃ = 0) y el hexagonal ℤ\[ω\] (g₂ = 0).
- **CW6.** Los toros no conmutativos A\_θ de Manin y Connes–Douglas–Schwarz (VU = e^(2πiθ)UV, θ irracional, multiplicación real). La cadena de Hopf S¹ → S⁵ → CP². La garganta en la esfera de Riemann, con el cero en un polo y el infinito en el otro: capas concéntricas y un centro sin fondo.

## 2. La esfera de Riemann común

La fibración de Hopf S³ → S² (S³ vive en ℝ⁴ y se proyecta estereográficamente a ℝ³) tiene como base la esfera de Riemann. Esa esfera es a la vez:

- la esfera celeste de un observador, donde Penrose pone los twistores (un punto del espaciotiempo es una recta CP¹ en el espacio de twistores);
- la esfera de Bloch de un qubit;
- la base de la fibración que usa la holografía.

La preimagen del ecuador es el toro de Clifford, τ = i, |z₁|² = |z₂|² = ½ (T1).

**Conexión con el paper.** El estado de pesos ½–½, el único que llega a ser ortogonal (Proposición 2), está en ese ecuador. La media vuelta del reloj de un nivel, ε(σ)τ(σ) = π, lo lleva a su antípoda, que es el estado ortogonal (T2). En el lenguaje de Penrose, el tiempo de vida es media vuelta sobre el ecuador de la esfera celeste, y el ½ del módulo es la latitud de ese ecuador. \[P\] las identidades; \[R\] la lectura.

## 3. Los niveles como círculos y el boost como Möbius

Los toros ventana tan η\_n = φ^(−2n) son los círculos |ζ| = φ^(−2n) de la esfera de Riemann, con latitud cos 2η = tanh(2n log φ) (T3). Son las capas concéntricas de CW6.

En la esfera celeste, el grupo de Lorentz actúa por transformaciones de Möbius, y un boost de rapidez ψ a lo largo de un eje es la dilatación ζ ↦ e^(±ψ)ζ (T4). El flujo de niveles es entonces un boost también por esta vía. Es la misma conclusión que §4.1 del paper obtiene con el corte plano de de Sitter, por una ruta independiente.

**Discrepancia.** Por unidad de rapidez, la esfera celeste da un paso de 1.039 niveles y el corte plano del paper da 4.156: factor 4 (T5).

- Candidato: 4 = 2/(½). Los círculos van con el exponente 2 de los saltos φ^(±2); el corte plano, con el exponente ½ del radio, ϱ ∝ φ^(σ/2). Y 4 es el exponente del cociente de saltos φ⁻²/φ² = φ⁻⁴ de la medida de ART9, d = 4 (T9).
- Es una candidatura. Falta fijar si el índice n de los toros ventana y el nivel σ se relacionan exactamente así.

## 4. La quinta dirección

El grupo de los twistores, SU(2,2), es a la vez el cubrimiento del grupo conforme de Minkowski en 4 dimensiones y el grupo de isometrías de AdS₅ (Bandos et al., arXiv:1807.08318). En la teoría de twistores la escala es una simetría: la dilatación es parte del grupo conforme y no hay dirección de escala. Para incluir la coordenada radial de AdS₅ hace falta un par de twistores (Claus, Rahmfeld y Zunger, hep-th/9906118).

En el objeto esa dirección es la torre. La escala es un eje con niveles, y cada nivel es un corte; la torre completa es un objeto de cinco dimensiones (la garganta AdS₅). Esa es la diferencia con Penrose: en su formulación conforme, y en su cosmología conforme cíclica, la escala se pierde; en el objeto se cuenta, con S(σ) bits por nivel. \[L\] el grupo; \[R\] la lectura.

**Un punto a muchas escalas.** En AdS, un punto de la frontera corresponde a toda una línea radial del bulk. En ART9, los niveles por debajo de σ\_obs son los diamantes anidados de la línea de mundo del observador. La localización del observador es la pila de sus niveles:

- el nivel 0 es una celda, del orden de Planck;
- la saturación, a media celda (σ\_sat = −1.44), es el piso físico, donde la ley de área deja de sostener los bits;
- matemáticamente la torre sigue hasta el centro, a distancia infinita: el superpunto sin métrica.

**El movimiento que Penrose no considera.** En §4.1 del paper el boost es el flujo de niveles: un cambio de marco en el espaciotiempo es un desplazamiento a lo largo de σ. En la esfera celeste ese boost es una transformación de Möbius; en la torre es movimiento a lo largo de la quinta dirección. El movimiento relativo tiene una componente de escala que la formulación conforme absorbe como simetría.

## 5. La banda de Möbius en cada nivel

La media vuelta del reloj de cada nivel barre una banda de una sola cara (ART9). En la esfera de Riemann, esa media vuelta lleva el estado ½–½ a su antípoda en el ecuador (T2). En el lenguaje de Penrose, la media vuelta es el signo −1 de un espinor tras una rotación de 2π. Los twistores se construyen con espinores, así que la banda de cada nivel es el lugar donde la estructura espinorial entra nivel por nivel. Lo que Penrose tiene como una sola esfera celeste, el objeto lo tiene como una banda de Möbius por corte de la torre, con periodo que se acorta al crecer el anillo (zτ = M\_PCF). \[R\]

## 6. Holografía: el toro en τ = i y el espacio CP³

- **El toro en τ = i.** En AdS₃/CFT₂, el toro de frontera de AdS térmico y el del agujero negro BTZ están relacionados por τ ↦ −1/τ, y la transición de Hawking–Page ocurre donde coinciden, en el punto fijo τ = i (T6; arXiv:1312.7017). El objeto pone su toro ahí. Lectura \[R\]: el toro está en la frontera entre «sin agujero negro» y «agujero negro», coherente con lo que ART9 dice del fondo de la garganta (geométricamente como un agujero negro, más como un agujero de gusano).
- **CP³.** El CP³ de ABJM (S⁷ → CP³) es el espacio de twistores proyectivo de Penrose. La fibración de Hopf cuaterniónica S⁷ → S⁴, que ART9 incluye en su secuencia, pasa por CP³: S⁷ → CP³ → S⁴, con fibra CP¹ (la fibración de twistores). El mismo CP³ es el espacio interno de ABJM y el espacio de twistores. \[L\]; lo nuevo es ponerlo en el hilo de ART9.

## 7. Twistores palaciegos y el toro no conmutativo

La referencia es Penrose, *Palatial twistor theory and the twistor googly problem*, Phil. Trans. R. Soc. A 373 (2015) 20140237, doi:10.1098/rsta.2014.0237. El nombre viene de Buckingham Palace, de una conversación con Atiyah. Los twistores se cuantizan, Z y Z̄ como operadores con \[Z^α, Z̄\_β\] = ħδ. Para el espacio curvo se pegan las álgebras de Heisenberg de twistores en lugar de las gavillas holomorfas: una geometría de twistores no conmutativa. Marcolli y Penrose desarrollaron el pegado (*Gluing non-commutative twistor spaces*, Quart. J. Math. 2021, arXiv:2012.02823).

**Puente.** La relación de Heisenberg exponenciada sobre fases, que es lo que vive en un toro, da la relación de Weyl UV = e^(2πiθ)VU: el toro no conmutativo A\_θ que CW6 ya tiene. Con θ = 1/φ, el ángulo de la cadena de Fibonacci de la ventana de ART9, es el caso de multiplicación real de Manin; sus convergentes de Fibonacci cumplen la relación exacta con matrices de reloj y desplazamiento (T7). \[P\] las relaciones; \[R\] que A\_θ sea el álgebra palaciega.

**Qué ángulo.** Desde la relación bulk–boundary del operador de ART9, los dos ángulos no compiten:

- lo cuadrático son los saltos φ^(±2), del campo ℚ(√5);
- θ = 1/φ es el parámetro del toro no conmutativo (multiplicación real);
- log φ es el regulador de ℚ(√5), el logaritmo de la unidad φ. La matriz de Fibonacci \[\[1,1\],\[1,0\]\] tiene autovalor φ y su acción de Möbius fija θ = 1/φ (T10). Entonces log φ es la tasa a la que la unidad mueve el toro: el reloj por nivel. La fase de los niveles, e^(iσ log φ), tiene ángulo irracional no cuadrático (T8), y es ese regulador;
- lo cúbico (τ = i, ω³ = 1, ℤ\[ω\]) son puntos de multiplicación compleja.

El objeto se sitúa donde se encuentran la multiplicación real (cuadrática) y la compleja (cúbica). \[R\] como candidatura.

## 8. El observador como fluido y la matriz de densidad

Penrose duda de que la matriz de densidad describa la realidad: es una descripción provisional, FAPP, porque la misma matriz describe una mezcla por ignorancia y una por entrelazamiento (arXiv:quant-ph/0508207, que cita *The Road to Reality*).

En el objeto, el estado de todo es uno solo y puro: el microestado de módulo ½. El estado reducido de cada nivel es mezclado, con entropía S(σ). La Proposición 9 del paper (Page) da el estado máximamente mezclado del sistema menor a partir de un solo estado puro, y por la soldadura esa entropía es la cuenta de bits acumulados. Lo puro y lo mezclado son dos lecturas, el todo y el nivel, de un mismo aumento de entropía. El fluido es la distribución de las acumulaciones localizadas a través de los niveles; CW6 ya lee los puentes, cuando se condensan, como un fluido. \[R\]

**Grassmanniano positivo.** Por la correspondencia de Klein, los puntos del espaciotiempo son rectas en CP³, es decir, puntos de Gr(2,4). El hilo común es la positividad:

- las matrices de densidad son operadores positivos;
- el grassmanniano positivo exige coordenadas de Plücker positivas;
- ART9 tiene la positividad de reflexión (W3).

No está desarrollado. Enlaza con la línea icosaedro/dodecaedro–grassmanniano positivo–amplituedro que ART9 deja para trabajo futuro.

## 9. Estatus y lo abierto

| Pieza | Estatus |
| --- | --- |
| Clifford en el ecuador, estado ½–½ y antípoda, círculos de nivel, boost como Möbius | \[P\], T1–T4 |
| τ = i punto fijo; Hawking–Page en AdS₃ | \[P\] T6; \[L\] |
| SU(2,2) grupo conforme e isometría de AdS₅; CP³ de ABJM y de twistores | \[L\] |
| Relaciones de Weyl; multiplicación real (θ = 1/φ, regulador log φ) | \[P\], T7, T10 |
| Factor 4 como cociente de exponentes | \[P\] la aritmética, T9; \[R\] la identificación |
| La escala como dirección que la teoría conforme trata como simetría | \[R\] |
| Media vuelta como signo de espinor; banda de Möbius por nivel | \[R\] |
| Puro y mezclado como un aumento de entropía | \[R\] |
| θ del álgebra palaciega | \[R\] candidatura |

Abierto:

- el factor 4 como identidad entre el índice de los toros ventana y σ;
- el grassmanniano positivo y el fluido de observadores;
- el problema googly (codificar la quiralidad derecha).

**Primer sprint sugerido:** el factor 4 y θ desde el operador de ART9, que es lo que se puede cerrar con código.

## 10. Código

Archivo `puente_twistor.py`. Requiere numpy.

```python
import numpy as np
phi=(1+5**.5)/2; ok={}
# T1. Hopf: (z1,z2) en S^3 -> punto de la esfera de Riemann/Bloch; el toro de Clifford |z1|^2=|z2|^2=1/2 cae en el ecuador
def hopf(z1,z2): return np.array([2*(z1*np.conj(z2)).real, 2*(z1*np.conj(z2)).imag, abs(z1)**2-abs(z2)**2])
a,b=np.random.rand(2,200)*2*np.pi
pts=np.array([hopf(np.exp(1j*x)/2**.5, np.exp(1j*y)/2**.5) for x,y in zip(a,b)])
ok['T1']=np.allclose(pts[:,2],0) and np.allclose(np.linalg.norm(pts,axis=1),1)
# T2. Estado de pesos 1/2-1/2: en el ecuador; fase relativa pi -> antipoda y ortogonal (Prop. 2 del paper)
s0=np.array([1,1])/2**.5; s1=np.array([1,np.exp(1j*np.pi)])/2**.5
ok['T2']=np.allclose(hopf(*s0),-hopf(*s1)) and abs(np.vdot(s0,s1))<1e-12
# T3. Toros ventana tan(eta_n)=phi^(-2n): circulos |zeta|=phi^(-2n) en la esfera de Riemann (zeta=z2/z1), latitud cos(2 eta)=tanh(2n log phi)
n=np.arange(-3,4); eta=np.arctan(phi**(-2.0*n))
ok['T3']=np.allclose(np.cos(2*eta),np.tanh(2*n*np.log(phi)))
# T4. Un boost de rapidez psi a lo largo de z actua en la esfera celeste como zeta -> e^(-psi) zeta (o e^psi segun orientacion): Mobius
def celeste(k): t,x,y,z=k; return (x+1j*y)/(t-z)
psi=0.37; B=np.array([[np.cosh(psi),0,0,np.sinh(psi)],[0,1,0,0],[0,0,1,0],[np.sinh(psi),0,0,np.cosh(psi)]])
th,ph=1.1,0.4; k=np.array([1,np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
r=celeste(B@k)/celeste(k); ok['T4']=np.isclose(abs(r),np.exp(-psi)) or np.isclose(abs(r),np.exp(psi))
# T5. Paso de nivel por unidad de rapidez: esfera celeste (|zeta|=phi^-2n) vs corte plano del paper (sigma -> sigma + 2 psi/log phi)
step_cel=1/(2*np.log(phi)); step_plano=2/np.log(phi); ok['T5']=np.isclose(step_plano/step_cel,4)
# T6. tau=i es el punto fijo de S: tau -> -1/tau (punto de Hawking-Page en AdS3)
ok['T6']=np.isclose(-1/1j,1j)
# T7. Toro no conmutativo: matrices reloj-desplazamiento con theta=p/q (convergentes de Fibonacci de 1/phi) cumplen UV=e^(2 pi i theta)VU
F=[1,1];[F.append(F[-1]+F[-2]) for _ in range(12)]
good=True
for p,q in [(F[i],F[i+1]) for i in range(3,9)]:
    w=np.exp(2j*np.pi*p/q); U=np.diag(w**np.arange(q)); V=np.roll(np.eye(q),1,axis=0)
    good&=np.allclose(U@V, w*V@U)
ok['T7']=good and abs(F[12]/F[13]-1/phi)<1e-5
# T8. log(phi)/pi es irracional en la practica: no hay p/q pequeno cerca (justificacion: e^pi trascendente, Gelfond)
x=np.log(phi)/np.pi; ok['T8']=min(abs(x-p/q) for q in range(1,200) for p in range(0,q))>1e-6
for k_,v in ok.items(): print(k_, 'OK' if v else 'FALLA')
print('paso de nivel por rapidez: esfera celeste', round(step_cel,4), '; corte plano del paper', round(step_plano,4))
# T9. Factor 4 = cociente de exponentes: |zeta| ~ phi^(-2n) (exponente 2, el de los saltos phi^{+-2}) frente a rho ~ phi^(sigma/2) (exponente 1/2);
#     es el exponente del cociente de saltos phi^-2/phi^2 = phi^-4 de la medida de ART9 (d = 4)
ok9 = np.isclose(2/(1/2), 4) and np.isclose(np.log(phi**-2/phi**2)/np.log(phi), -4) and np.isclose(phi**2+phi**-2, 3)
print('T9', 'OK' if ok9 else 'FALLA')
# T10. Multiplicacion real: la matriz de Fibonacci [[1,1],[1,0]] tiene autovalor phi (unidad de Q(sqrt5)); su accion de Mobius
#      theta -> 1/(1+theta) fija theta = 1/phi; log phi es el regulador de Q(sqrt5): la tasa del reloj por nivel
Mf=np.array([[1,1],[1,0]]); ev=max(np.linalg.eigvals(Mf).real); th=1/phi
print('T10', 'OK' if np.isclose(ev,phi) and np.isclose(1/(1+th),th) else 'FALLA', '; regulador log phi =', round(np.log(phi),6))
```

Salida de la corrida del 11 de diciembre de 2026:

```text
T1 OK
T2 OK
T3 OK
T4 OK
T5 OK
T6 OK
T7 OK
T8 OK
paso de nivel por rapidez: esfera celeste 1.039 ; corte plano del paper 4.1562
T9 OK
T10 OK ; regulador log phi = 0.481212
```

Límites del código: T4 comprueba un boost y una dirección; T8 es una comprobación numérica, y la irracionalidad de log φ/π se justifica porque e^π es trascendente (Gelfond); T9 comprueba la aritmética del factor 4, no la identificación.

## 11. Fuentes y búsquedas

Búsquedas registradas (WebSearch):

- `Penrose palatial twistor theory googly problem non-commutative quantized twistor algebra`
- `Clifford torus Hopf fibration preimage of equator square flat torus modulus tau = i`
- `AdS3 Hawking-Page transition self-dual point tau = i modular boundary torus thermal AdS BTZ`
- `Penrose Road to Reality density matrix ambiguity proper improper mixture FAPP decoherence criticism`
- `twistor group SU(2,2) conformal group isometry of AdS5 twistors AdS/CFT radial direction scale`

Referencias:

- R. Penrose, Palatial twistor theory and the twistor googly problem, Phil. Trans. R. Soc. A 373 (2015) 20140237.
- M. Marcolli and R. Penrose, Gluing non-commutative twistor spaces, Quart. J. Math. (2021), arXiv:2012.02823.
- P. Claus, J. Rahmfeld and Y. Zunger, A simple particle action from a twistor parametrization of AdS5, hep-th/9906118.
- Supertwistor formulation for massless superparticle in AdS5×S5 superspace, arXiv:1807.08318.
- Phase structure of higher spin black holes, arXiv:1312.7017 (Hawking–Page en τ = i).
- Equivariant harmonic tori in the 3-sphere, arXiv:2001.09790 (preimagen del ecuador = toro de Clifford).
- Density matrix in quantum mechanics and distinctness of ensembles, arXiv:quant-ph/0508207 (cita de Penrose sobre FAPP).
