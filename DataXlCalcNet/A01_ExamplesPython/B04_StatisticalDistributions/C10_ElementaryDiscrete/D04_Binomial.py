
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    main_manual_tests()
    #main_manual_plots()
    #main_full_tests()

def main_manual_tests():
    print('<H1 Title="Manual Tests">')

    demo_manual_math53_pmf()
    demo_manual_math53_cdf()
    demo_manual_math53_qtf()

    demo_manual_pmf()
    demo_manual_cdf()
    demo_manual_sf()
    demo_manual_hf()
    demo_manual_chf()
    demo_manual_qtf()
    demo_manual_isf()

    demo_manual_mode()
    demo_manual_median()

    demo_manual_mean()
    demo_manual_variance()
    demo_manual_stdev()
    demo_manual_skewness()
    demo_manual_kurtosis()
    demo_manual_kurtosis_excess()

    demo_manual_support_lower_endpoint()
    demo_manual_support_upper_endpoint()
    demo_manual_range_lower_endpoint()
    demo_manual_range_upper_endpoint()

    demo_manual_c_x()
    demo_manual_m_x()
    demo_manual_k_x()

    demo_manual_raw_moments()
    demo_manual_cumulants()

    print('</H1>')


def main_manual_plots():
    print('<H1 Title="Plot Tests">')
    demo_manual_plot_pmf()
    demo_manual_plot_cdf()
    demo_manual_plot_sf()
    demo_manual_plot_hf()
    demo_manual_plot_chf()
    demo_manual_plot_qtf()
    demo_manual_plot_isf()
    demo_manual_plot_c_x()
    demo_manual_plot_m_x()
    demo_manual_plot_k_x()
    print('</H1>')


def main_full_tests():
    print('<H1 Title="Full Tests">')

    demo_full_pmf()
    demo_full_cdf()
    demo_full_sf()
    demo_full_hf()
    demo_full_chf()
    demo_full_qtf()
    demo_full_isf()

    demo_full_mode()
    demo_full_median()
    demo_full_mean()
    demo_full_variance()
    demo_full_stdev()
    demo_full_skewness()
    demo_full_kurtosis()
    demo_full_kurtosis_excess()

    demo_full_c_x()
    demo_full_m_x()
    demo_full_k_x()

    demo_full_raw_moments()
    demo_full_cumulants()

    print('</H1>')





''' Start of demos in manual '''
def demo_manual_math53_pmf():
    print('<H2 Title="demo_manual_math53_pmf()">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 8
    print('math53:', math53.binomial_pmf(n, p, x))
    print(' dreal:', dreal.dist_binomial(n, p).pmf(x))
    print('   fpm:', fpm.dist_binomial(n, p).pmf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 8
    print('math53:', math53.binomial_cdf(n, p, x))
    print(' dreal:', dreal.dist_binomial(n, p).cdf(x))
    print('   fpm:', fpm.dist_binomial(n, p).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    n = 10; p=0.75; q = 0.9;
    print('math53:', math53.binomial_qtf(n, p, q))
    print(' dreal:', dreal.dist_binomial(n, p).qtf(q))
    print('   fpm:', fpm.dist_binomial(n, p).qtf(q))
    print('</H2>')



def demo_manual_pmf():
    print('<H2 Title="demo_manual_pmf">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 0.6; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).pmf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 0.6; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 0.6; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 0.6; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    n = 10; p=0.75; x = 0.6; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).chf(x)))
    print('</H2>')




def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    n = 10; p=0.75; q = 0.9; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    n = 10; p=0.75; q = 0.9; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    n = 10; p=0.75; gui.setdps(90)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    n = 10; p=0.75; t = 0.9; gui.setdps(40)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_binomial(n, p).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    n = 10; p=0.75; t = 0.9; gui.setdps(90)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    n = 10; p=0.75; t = -0.9; gui.setdps(90)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    n = 10; p=0.75; k=4; gui.setdps(90)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            mu = ctx.dist_binomial(n, p).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    n = 10; p=0.75; k=4; gui.setdps(90)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            kappa = ctx.dist_binomial(n, p).cumulants(k)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')









''' Start of distribution plots shown in manual '''
def demo_manual_plot_pmf():
    print('<H2 Title="demo_manual_plot_pmf()">')
    gui_plot(ctx = dreal, target = 'pmf', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 40])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 40])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 40])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 40])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 40])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', markersize = 1.5, n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 1])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', markersize = 1.5, n = [20, 30, 40],  p = [0.3, 0.5, 0.7], xlim = [0.0, 1])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', n = [20], p = [0.7], tlim = [-1.25, 1.25])
    print('</H2>')


def demo_manual_plot_m_x():
    print('<H2 Title="demo_manual_plot_m_x()">')
    gui_plot(ctx = fpm, target = 'm_x', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], tlim = [-0.5, 0.11], ylim = [0, 2])
    print('</H2>')


def demo_manual_plot_k_x():
    print('<H2 Title="demo_manual_plot_k_x()">')
    gui_plot(ctx = fpm, target = 'k_x', n = [20, 30, 40],  p = [0.3, 0.5, 0.7], tlim = [-0.5, 0.3])
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pmf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Binomial distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-5, 5]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-10, 0.5]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    n = kwargs['n'] if 'n' in kwargs else [3, 7, 5]
    p = kwargs['p'] if 'p' in kwargs else [0.3, 0.7, 0.9]
    markersize = kwargs['markersize'] if 'markersize' in kwargs else 3
    funcname = 'dist_binomial'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'pdf'


    if (target != 'c_x') and (target != 'm_x') and (target != 'k_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D08_DistPlotDiscrete;
        DistPlot = D08_DistPlotDiscrete.DistPlotDiscrete
        dlist = []
        ltext = []
        for j in range(len(n)):
            dlist.append(ctx.dist_binomial(n[j], p[j]))
            ltext.append('n=' + str(n[j]) + ', p=' + str(p[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, 
            target = target, ltext = ltext, lattice=True, marker='o', 
            markersize=markersize, vertical_lines=True, FileName=FileName, OutputMode=OutputMode)
    else:
        if (target == 'c_x'):
            from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
                import D09_FuncPlot2d;
            DistPlot = D09_FuncPlot2d.FuncPlot2d
            Title += ', characteristic function \n ' + ctx.name + '.' + funcname + '(n = ' + str(n[0]) + ', p = ' + str(p[0])  + ')'
            DistPlot(ctx = ctx, f = ctx.dist_binomial(n[0], p[0]).c_x , Title = Title, xlim = tlim,  ylim = ylim,
                target = target, ShiftZero=0.0001, IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)
        else:
            from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
                import D07_DistPlotContinuous;
            DistPlot = D07_DistPlotContinuous.DistPlotContinuous
            dlist = []
            ltext = []
            for j in range(len(n)):
                dlist.append(ctx.dist_binomial(n[j], p[j]))
                ltext.append('n=' + str(n[j]) + ', p=' + str(p[j]))
            DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
                target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)



''' Start of full demos with parameter lists '''
def demo_full_pmf():
    print('<H2 Title="demo_full_pmf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_binomial(n, p).pmf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).pmf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_binomial(n, p).cdf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).cdf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_binomial(n, p).sf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).sf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_binomial(n, p).hf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).hf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_binomial(n, p).chf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).chf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    nulist = [3, 33]
    qlist = [0.001, 0.5, 0.999]
    for n in nulist:
        for q in qlist:
            print('<H3 Title="dist_binomial(n, p).qtf(x); n=' + str(n) + ', q=' + str(q) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).qtf(q)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    nulist = [3, 33]
    qlist = [0.001, 0.5, 0.999]
    for n in nulist:
        for q in qlist:
            print('<H3 Title="dist_binomial(n, p).isf(x); n=' + str(n) + ', q=' + str(q) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).isf(q)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).mode(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).mode()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).median(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).median()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).mean(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).mean()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).variance(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).variance()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).stdev(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).stdev()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).skewness(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).skewness()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).kurtosis(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).kurtosis()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_binomial(n, p).kurtosis_excess(); n=' + str(n) +  '">')
        for ctx in gui.ctxlist_dist:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).kurtosis_excess()))
        print('</H3>')
        print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    nulist = [3, 33]
    tlist = [0.001, 0.5, 0.999]
    for n in nulist:
        for t in tlist:
            print('<H3 Title="dist_binomial(n, p).c_x(t); n=' + str(n) + ', t=' + str(t) + '">')
            for ctx in gui.ctxlist_pm:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).c_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    nulist = [3, 33]
    tlist = [-10, -2.5, 0.1]
    for n in nulist:
        for t in tlist:
            print('<H3 Title="dist_binomial(n, p).m_x(t); n=' + str(n) + ', t=' + str(t) + '">')
            for ctx in gui.ctxlist_pm:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).m_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    nulist = [3, 33]
    tlist = [-10, -2.5, 0.1]
    for n in nulist:
        for t in tlist:
            print('<H3 Title="dist_binomial(n, p).k_x(t); n=' + str(n) + ', t=' + str(t) + '">')
            for ctx in gui.ctxlist_pm:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_binomial(n, p).k_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="ctx.dist_binomial(n, p).moments(i); n=' + str(n) +  '; i=1,..,' + str(k) + '">')
        for i in range(1, k+1):
            #for ctx in gui.ctxlist_pm:
            for ctx in [mpm]:
                n = ctx.dist_binomial(n, p).moments(i)
                print(ctx.fmtname + ', n['+ str(i) + ']:', ctx.fmt(n[i]))
            print()
        print('</H3>')
        print()
    print('</H2>')


def demo_full_cumulants():
    print('<H2 Title="demo_full_cumulants()">')
    gui.setdps(90)
    k = 4
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="ctx.dist_binomial(n, p).cumulants(i); n=' + str(n) +  '; i=1,..,' + str(k) + '">')
        for i in range(1, k+1):
            #for ctx in gui.ctxlist_pm:
            for ctx in [mpm]:
                kappa = ctx.dist_binomial(n, p).cumulants(i)
                print(ctx.fmtname + ', n['+ str(i) + ']:', ctx.fmt(kappa[i]))
            print()
        print('</H3>')
        print()
    print('</H2>')





try:
    if __name__ == '__main__':
        start0 = time.time()
        main_tests()
        end0 = time.time()
        print('Elapsed time:', format(end0 - start0, '.4g'), 'seconds' )

except Exception:
    import traceback
    print(traceback.format_exc())











