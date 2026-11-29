
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    main_extra_tests()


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











