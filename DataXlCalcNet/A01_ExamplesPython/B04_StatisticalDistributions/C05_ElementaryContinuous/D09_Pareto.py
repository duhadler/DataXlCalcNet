
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    main_manual_tests()
    #main_plot_tests() # start the Output monitor before running this! 
    #main_full_tests()

def main_manual_tests():
    print('<H1 Title="Manual Tests">')

    demo_manual_math53_pdf()
    demo_manual_math53_cdf()
    demo_manual_math53_qtf()

    demo_manual_pdf()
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


def main_plot_tests():
    print('<H1 Title="Plot Tests">')
    demo_manual_plot_pdf()
    demo_manual_plot_cdf()
    demo_manual_plot_sf()
    demo_manual_plot_hf()
    demo_manual_plot_chf()
    demo_manual_plot_qtf()
    demo_manual_plot_isf()
    demo_manual_plot_c_x()
    print('</H1>')


def main_full_tests():
    print('<H1 Title="Full Tests">')

    demo_full_pdf()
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



''' Start of tests in manual'''
def demo_manual_math53_pdf():
    print('<H2 Title="demo_manual_math53_pdf()">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6
    print('math53:', math53.pareto_pdf(k, a, x))
    print(' dreal:', dreal.dist_pareto(k, a).pdf(x))
    print('   fpm:', fpm.dist_pareto(k, a).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6;
    print('math53:', math53.pareto_cdf(k, a, x))
    print(' dreal:', dreal.dist_pareto(k, a).cdf(x))
    print('   fpm:', fpm.dist_pareto(k, a).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    k = 2; a = 5; q = 0.9;
    print('math53:', math53.pareto_qtf(k, a, q))
    print(' dreal:', dreal.dist_pareto(k, a).qtf(q))
    print('   fpm:', fpm.dist_pareto(k, a).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    k = 2; a = 5; x = 8.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    k = 2; a = 5; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    k = 2; a = 5; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    k = 2; a = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    k = 2; a = 5; t = 0.9; gui.setdps(35)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_pareto(k, a).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    k = 2; a = 5; t = 0.9; gui.setdps(80)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    k = 2; a = 5; t = 0.9; gui.setdps(90)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    k = 2; a = 5; k1=4; gui.setdps(70)
    for i in range(1, k1+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            mu = ctx.dist_pareto(k, a).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    k = 2; a = 5; k1=4; gui.setdps(70)
    for i in range(1, k1+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            kappa = ctx.dist_pareto(k, a).cumulants(i)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', k = [1, 1.5, 3], a = [2, 3, 4],  xlim = [0.0, 7])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', k = [1, 1.5, 3], a = [2, 3, 4],  xlim = [0.0, 7])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', k = [1, 1.5, 3], a = [2, 3, 4],  xlim = [0.0, 7])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', k = [1, 1.5, 3], a = [2, 3, 4],  xlim = [0.0, 7])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', k = [1, 1.5, 3], a = [2, 3, 4],  xlim = [0.0, 7])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', k = [1, 1.5, 3], a = [2, 3, 4], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', k = [1, 1.5, 3], a = [2, 3, 4], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', k = [1.5], a = [5.0], tlim = [-14, 14])
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Pareto distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [0.0, 8.8]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-1, 1]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    k = kwargs['k'] if 'k' in kwargs else [1.5, 3.0, 4.5]
    a = kwargs['a'] if 'a' in kwargs else [5.1, 6.1, 8.8]
    funcname = 'dist_pareto'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'pdf'

    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(k)):
            dlist.append(ctx.dist_pareto(k[j], a[j]))
            ltext.append('k=' + str(k[j]) + ', a=' + str(a[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + ctx.name + '.' + funcname \
            + '(k = ' + str(k[0]) + ', a = ' + str(a[0])  + ')'
        DistPlot(ctx = ctx, f = ctx.dist_pareto(k[0], a[0]).c_x , Title = Title, 
            xlim = tlim,  ylim = ylim, target = target, ShiftZero=0.0001, 
            IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)




''' Start of full tests with parameter lists'''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for x in xlist:
                print('<H3 Title="dist_pareto(k, a).pdf(x); k=' + str(k) + ', a=' + str(a) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).pdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for x in xlist:
                print('<H3 Title="dist_pareto(k, a).cdf(x); k=' + str(k) + ', a=' + str(a) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).cdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for x in xlist:
                print('<H3 Title="dist_pareto(k, a).sf(x); k=' + str(k) + ', a=' + str(a) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).sf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for x in xlist:
                print('<H3 Title="dist_pareto(k, a).hf(x); k=' + str(k) + ', a=' + str(a) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).hf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for x in xlist:
                print('<H3 Title="dist_pareto(k, a).chf(x); k=' + str(k) + ', a=' + str(a) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).chf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for q in qlist:
                print('<H3 Title="dist_pareto(k, a).qtf(x); k=' + str(k) + ', a=' + str(a) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).qtf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for q in qlist:
                print('<H3 Title="dist_pareto(k, a).isf(x); k=' + str(k) + ', a=' + str(a) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).isf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).mode(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).mode()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).median(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).median()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).mean(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).mean()))
            print('</H3>')
            print()
    print('</H2>')

def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).variance(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).variance()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).stdev(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).stdev()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).skewness(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).skewness()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).kurtosis(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).kurtosis()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="dist_pareto(k, a).kurtosis_excess(); k=' + str(k) + ', a=' + str(a) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).kurtosis_excess()))
            print('</H3>')
            print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    klist = [0, -2.3]
    alist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for t in tlist:
                print('<H3 Title="dist_pareto(k, a).c_x(t); k=' + str(k) + ', a=' + str(a) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).c_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for t in tlist:
                print('<H3 Title="dist_pareto(k, a).m_x(t); k=' + str(k) + ', a=' + str(a) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).m_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    klist = [0, -2.3]
    alist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for k in klist:
        for a in alist:
            for t in tlist:
                print('<H3 Title="dist_pareto(k, a).k_x(t); k=' + str(k) + ', a=' + str(a) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_pareto(k, a).k_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="ctx.dist_pareto(k, a).moments(i); k=' + str(k) + '; a=' + str(a) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    mu = ctx.dist_pareto(k, a).moments(i)
                    print(ctx.fmtname + ', mu['+ str(i) + ']:', ctx.fmt(mu[i]))
                print()
            print('</H3>')
            print()
    print('</H2>')


def demo_full_cumulants():
    print('<H2 Title="demo_full_cumulants()">')
    gui.setdps(90)
    k = 4
    klist = [0, -2.3]
    alist = [1, 3.2]
    for k in klist:
        for a in alist:
            print('<H3 Title="ctx.dist_pareto(k, a).cumulants(i); k=' + str(k) + '; a=' + str(a) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    kappa = ctx.dist_pareto(k, a).cumulants(i)
                    print(ctx.fmtname + ', mu['+ str(i) + ']:', ctx.fmt(kappa[i]))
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











