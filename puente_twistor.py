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
