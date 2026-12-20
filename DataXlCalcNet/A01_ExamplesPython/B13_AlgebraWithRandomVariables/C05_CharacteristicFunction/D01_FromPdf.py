
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    #main_extra_tests()
    #cf_from_pdf_chi2()
    #cf_from_pdf_arcsine()
    #cf_from_pdf_chi()
    #cf_from_pdf_nakagami()
    #cf_from_pdf_maxwell()
    #cf_from_pdf_inverse_gamma()
    #cf_from_pdf_inverse_chi2()
    #cf_from_pdf_gamma()
    cf_from_pdf_student_t()
    #cf_from_pdf_beta()
    #cf_from_pdf_fisher_f()  # takes about 40 s


def cf_from_pdf_fisher_f():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    mpm.dps = 15
    m = mpm.t(5)
    n = mpm.t(4)

    dist = mpm.dist_fisher_f(m, n)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)



def cf_from_pdf_beta():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    mpm.dps = 15
    a = mpm.t(5)
    b = mpm.t(4)

    dist = mpm.dist_beta(a, b)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [0, 1])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)



def cf_from_pdf_student_t():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    nu = mpm.t(10)
    dist = mpm.dist_student_t(nu)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [-mpm.inf, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)




def cf_from_pdf_gamma():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    mpm.dps = 15
    a = mpm.t(5)
    b = mpm.t(4)

    dist = mpm.dist_gamma(a, b)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)



def cf_from_pdf_inverse_chi2():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    mpm.dps = 15
    a = mpm.t(5)
    b = mpm.t(4)

    dist = mpm.dist_inverse_chi2(a, b)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)


def cf_from_pdf_inverse_gamma():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    mpm.dps = 15
    a = mpm.t(5)
    b = mpm.t(4)

    dist = mpm.dist_inverse_gamma(a, b)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quadsubdiv(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)



def cf_from_pdf_chi():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    nu = mpm.t(10)
    dist = mpm.dist_chi(nu)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)

def cf_from_pdf_maxwell():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    a = mpm.t(10)
    dist = mpm.dist_maxwell(a)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)


def cf_from_pdf_nakagami():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    m = mpm.t(5)
    w = mpm.t(10)

    dist = mpm.dist_nakagami(m, w)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)


def cf_from_pdf_chi2():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        print('x:', x, 'f(x)',  fx)
        return fx

    nu = mpm.t(10)
    dist = mpm.dist_chi2(nu)
    pdf = dist.pdf
    t = mpm.t(0.5)
    #res = ctx.quad(lambda x: dist.pdf(x) * mpm.exp(mpm.j*t*x), [0, ctx.inf])
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)



def cf_from_pdf_kumaraswamy():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    a = mpm.t(5)
    b = mpm.t(10)

    dist = mpm.dist_kumaraswamy(a, b)
    pdf = dist.pdf
    t = mpm.t(0.5)
    res1 = mpm.quad(lambda x: f(x), [0, 1])
    print('res1:', res1)


def cf_from_pdf_arcsine():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(mpm.j*t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    mpm.dps = 30

    a = mpm.t(-1)
    b = mpm.t(2)
    
    dist = mpm.dist_arcsine(a, b)
    pdf = dist.pdf
    t = mpm.t(1.5)
    #res = ctx.quad(lambda x: dist.pdf(x) * mpm.exp(mpm.j*t*x), [0, ctx.inf])
    res1 = mpm.quad(lambda x: f(x), [a, b])
    print('res1:', res1)
    res2 = dist.c_x(t)
    print('res2:', res2)
 

def main_extra_tests():
    print('Extra')
    nu = 10
    x = 10
    k = 4
    dist = mpm.dist_chi2(nu)
    cdf = dist.cdf(x)
    print('cdf:', cdf)
    print()

    kappa = dist.cumulants(k)
    print('kappa: \n', kappa)
    print()

    mu = dist.moments(k)
    print('mu: \n', mu)
    print()

    mu2 = mpm.rawmoments_from_cumulants(kappa)
    print('mu: \n', mu2)
    print()

    kappa1 = mpm.cumulants_from_rawmoments_list(mu)
    print('kappa1: \n', kappa1)
    print()




try:
    if __name__ == '__main__':
        start0 = time.time()
        main_tests()
        end0 = time.time()
        print('Elapsed time:', format(end0 - start0, '.4g'), 'seconds' )

except Exception:
    import traceback
    print(traceback.format_exc())











