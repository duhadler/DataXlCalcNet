
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    #main_extra_tests()
    #mgf_from_pdf_chi2()
    #mgf_from_pdf_nakagami()
    mgf_from_pdf_maxwell()


def mgf_from_pdf_maxwell():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    mpm.dps = 15
    a = mpm.t(0.5)
    dist = mpm.dist_maxwell(a)
    pdf = dist.pdf
    t = mpm.t(0.4)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.m_x(t)
    print('res2:', res2)



def mgf_from_pdf_nakagami():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx
    m = mpm.t(5)
    w = mpm.t(10)

    dist = mpm.dist_nakagami(m, w)
    pdf = dist.pdf
    t = mpm.t(0.1)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.m_x(t)
    print('res2:', res2)




def mgf_from_pdf_chi2():
    def f(x):
        fx = dist.pdf(x) * mpm.exp(t*x)
        #print('x:', x, 'f(x)',  fx)
        return fx

    mpm.dps = 15
    nu = mpm.t(30)
    dist = mpm.dist_chi2(nu)
    pdf = dist.pdf
    t = mpm.t(0.4)
    res1 = mpm.quad(lambda x: f(x), [0, mpm.inf])
    print('res1:', res1)
    res2 = dist.m_x(t)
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











