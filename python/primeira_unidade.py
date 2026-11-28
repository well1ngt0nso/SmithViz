
import scipy.constants as const
import math 
import cmath
#Calculo da velocidade de uma onda: 1/raiz(e * m) ou c/raiz(e0 *m0)
def vel_prop(mi_r  = 1, eps_r = 1):
    velocidade = 1 /math.sqrt(const.epsilon_0 * eps_r *mi_r *const.mu_0)
    return velocidade 

def freq_1(t = 1):
        f =  1 / t
        return f
def freq_2(velo_pro, comp_onda):
     f = velo_pro / comp_onda
     return f
     
def tang_perdas(condu, freq, permi):
     tang_p = (condu + (2 * math.pi * freq * permi.imag * const.epsilon_0)) / (2 * math.pi * freq * permi.real * const.epsilon_0)
     return tang_p
def constant_prop(m_r,  e_r, cond_, f):
     mi = const.mu_0 * m_r
     ep = const.epsilon_0 * e_r
     w = 2 * math.pi * f 
     alfa =  w * math.sqrt(((mi * ep)/2 ) * (math.sqrt(1 + (cond_/(w*ep))**2) - 1 ) )
     beta =  w * math.sqrt(((mi * ep)/2 ) * (math.sqrt(1 + (cond_/(w*ep))**2) + 1 ) )
     return alfa, beta

def n( permeab_r, permissi_r, con, freq):
     w  = 2 * math.pi * freq
     mu = const.mu_0 *  permeab_r
     esp = const.epsilon_0 * permissi_r
     z =   cmath.sqrt((1j * w *mu) / (con + (1j * w * esp)))
     return z

def velo_2(f, lamb):
     vel  = f * lamb
     return vel
def vel_3(f, beta ):
     vel = (2 * math.pi * f)/ beta
     return vel

def v_cabo_coaxial(v_0, a, b, p):
     return (v_0/math.log(b/a)) * math.log(b/p)

def e_t(v_0, a, b, p):
     return v_0/(p * math.log(b/a))


def p_d_cabocoaxial(a, b, ep, mi, qc, qd, f):
     r = (1/(2 * math.pi)) * (1/a + 1/b) * math.sqrt((math.pi*f*mi)/qc)
     l = (mi / 2 * math.pi) * math.log(b/a)
     g = (2 * math.pi * qd)/(math.log(b/a))
     c = (2 * math.pi * ep)/(math.log(b/a))
     return r, l, g, c

def p_d_linhabifilar(a, d, ep, mi, qc, qd, f):
     r =  (1/a) * math.sqrt((f*mi)/qc)
     l = (mi / math.pi) * math.cosh(d/(2*a))
     g = (math.pi * qd)/math.cosh(d/(2*a))
     c = (math.pi * ep)//math.cosh(d/(2*a))
     return r, l, g, c
def cont_prop_geral(r, l, g, c, f):
     w =  2 * math.pi * f 
     return cmath.sqrt((r + (1j * w* l))*( g + (1j * w* c)))
def cont_prop_sp( l, c, f):
     return 1j * 2 * math.pi * f * math.sqrt(l * c)

def cont_prop_sd(r, l, g, c, f):
     return math.sqrt(r*g ) + (1j * 2 * math.pi * f * math.sqrt(l * c))


def z0_geral(r, l, g, c, f):
     w =  2 * math.pi * f 
     return cmath.sqrt((r + (1j * w* l)) / ( g + (1j * w* c)))
def z0_spd( l, c):
     return math.sqrt(l / c)
def z0_cabocoaxial_dnmag(er, a, b):
     return (60/math.sqrt(er)) * math.log(b / a)

#Calcula o coeficinete de reflexão na carga (ZL - Z0) / (ZL + Z0)
def coef_refl():
    print("Insira ZL: ", end = "")
    Z_L = complex(input()) #Inpedância da carga
    print("Insira Z0: ", end = "")
    Z_0 = complex(input()) #Inpedâancia caracteristica da linh
    return (Z_L - Z_0) / (Z_L + Z_0)
