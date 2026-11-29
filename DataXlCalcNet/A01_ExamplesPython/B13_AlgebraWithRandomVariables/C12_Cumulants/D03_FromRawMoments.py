
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    #dist_chi2_tests_cumulants_rawmoments()
    dist_arcsine_tests_cumulants_rawmoments()




def rawmoments_from_pdf(ctx, dist, k):
    mu = [ctx.t(0)] * (k+1)
    for i in range(k+1):
        mu[i] = ctx.quad(lambda x: dist.pdf(x) * x**i, dist.range())
    return mu


def dist_arcsine_tests_cumulants_rawmoments():
    print('Extra')
    a = -11.5
    b = 22.125
    x = 0.9
    k = 4
    mpm.dps = 30
    dist = mpm.dist_arcsine(a, b)
    print('range:', dist.range())
    cdf = dist.cdf(x)
    print('cdf:', cdf)
    print()


    print('rawmoments_from_pdf')
    mu_from_pdf = rawmoments_from_pdf(mpm, dist, 4)
    for i in range(len(mu_from_pdf)):
        print(mu_from_pdf[i])
    print()

    mu = dist.moments(k)
    print('mu: \n', mu)
    print()

    kappa = dist.cumulants(k)
    print('kappa: \n', kappa)
    print()

    mu2 = mpm.rawmoments_from_cumulants_list(kappa)
    print('mu from kappa: \n', mu2)
    print()

    kappa1 = mpm.cumulants_from_rawmoments_list(mu)
    print('kappa1 from mu: \n', kappa1)
    print()



def dist_chi2_tests_cumulants_rawmoments():
    print('Extra')
    nu = 10
    x = 10
    k = 4
    dist = mpm.dist_chi2(nu)
    cdf = dist.cdf(x)
    print('cdf:', cdf)
    print()


    print('rawmoments_from_pdf')
    mu_from_pdf = rawmoments_from_pdf(mpm, dist, 4)
    print(mu_from_pdf)
    print()

    kappa = dist.cumulants(k)
    print('kappa: \n', kappa)
    print()

    mu = dist.moments(k)
    print('mu: \n', mu)
    print()

    mu2 = mpm.rawmoments_from_cumulants_list(kappa)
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











