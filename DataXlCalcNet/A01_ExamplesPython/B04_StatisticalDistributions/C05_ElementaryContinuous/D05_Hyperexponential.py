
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


def main_manual_plots():
    print('<H1 Title="Plot Tests">')
    demo_manual_plot_pdf()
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



''' Start of demos in manual '''

def demo_manual_math53_pdf():
    print('<H2 Title="demo_manual_math53_pdf()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75
    print('math53:', math53.hyperexponential_pdf(wj, lj, x))
    print(' dreal:', dreal.dist_hyperexponential(wj, lj).pdf(x))
    print('   fpm:', fpm.dist_hyperexponential(wj, lj).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75
    print('math53:', math53.hyperexponential_cdf(wj, lj, x))
    print(' dreal:', dreal.dist_hyperexponential(wj, lj).cdf(x))
    print('   fpm:', fpm.dist_hyperexponential(wj, lj).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; q = 0.9
    print('math53:', math53.hyperexponential_qtf(wj, lj, q))
    print(' dreal:', dreal.dist_hyperexponential(wj, lj).qtf(q))
    print('   fpm:', fpm.dist_hyperexponential(wj, lj).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; x = 0.75; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; q = 0.9; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; q = 0.9; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).isf(q)))
    print('</H2>')


def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).range_upper_endpoint()))
    print('</H2>')


def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; t = 0.9; gui.setdps(35)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_hyperexponential(wj, lj).c_x(t)))
    print('</H2>')



def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; t = 0.1; gui.setdps(80)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; t = 0.1; gui.setdps(80)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(wj, lj).k_x(t)))
    print('</H2>')



def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            mu = ctx.dist_hyperexponential(wj, lj).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    wj = [0.2, 0.3, 0.5]; lj = [0.5, 1.0, 1.5]; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            kappa = ctx.dist_hyperexponential(wj, lj).cumulants(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')









''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', xlim = [0.0, 2], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')

def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', xlim = [0.0, 2], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', xlim = [0.0, 2], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', xlim = [0.0, 2], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', xlim = [0.0, 2], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', xlim = [0.0, 1], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', xlim = [0.0, 1], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[0.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')



def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', tlim = [-3, 3], \
        wlist = [[0.2, 0.3, 0.5]], \
        llist = [[0.5, 1.0, 1.5]])
    print('</H2>')


def demo_manual_plot_m_x():
    print('<H2 Title="demo_manual_plot_m_x()">')
    gui_plot(ctx = fpm, target = 'm_x', xlim = [-2, 0.9], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[1.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')


def demo_manual_plot_k_x():
    print('<H2 Title="demo_manual_plot_k_x()">')
    gui_plot(ctx = fpm, target = 'k_x', xlim = [-2, 0.9], \
        wlist = [[0.2, 0.3, 0.5], [0.3, 0.3, 0.4], [0.6, 0.3, 0.1]], \
        llist = [[1.5, 1.0, 1.5], [1.5, 2.0, 3.5], [2.5, 4.0, 6.5]])
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Hyperexponential distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-5, 5]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-10, 0.5]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    wlist = kwargs['wlist'] if 'wlist' in kwargs else [[0.2, 0.3, 0.5]]
    llist = kwargs['llist'] if 'llist' in kwargs else [[0.5, 1.0, 1.5]]
    funcname = 'dist_hyperexponential'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'svg'


    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(wlist)):
            dlist.append(ctx.dist_hyperexponential(wlist[j], llist[j]))
            ltext.append('wj=' + str(wlist[j]) + '; lj=' + str(llist[j]) )
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + '(wj=' + str(wlist[0]) + '; lj=' + str(llist[0]) + ')'
        DistPlot(ctx = ctx, f = ctx.dist_hyperexponential(wlist[0], wlist[0]).c_x , Title = Title, xlim = tlim,  ylim = ylim,
            target = target, ShiftZero=0.0001, IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)








''' Start of full demos with parameter lists '''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for lambda1 in lambda1list:
        for x in xlist:
            print('<H3 Title="dist_hyperexponential(lambda1).pdf(x); lambda1=' + str(lambda1) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).pdf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for lambda1 in lambda1list:
        for x in xlist:
            print('<H3 Title="dist_hyperexponential(lambda1).cdf(x); lambda1=' + str(lambda1) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).cdf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for lambda1 in lambda1list:
        for x in xlist:
            print('<H3 Title="dist_hyperexponential(lambda1).sf(x); lambda1=' + str(lambda1) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).sf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for lambda1 in lambda1list:
        for x in xlist:
            print('<H3 Title="dist_hyperexponential(lambda1).hf(x); lambda1=' + str(lambda1) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).hf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for lambda1 in lambda1list:
        for x in xlist:
            print('<H3 Title="dist_hyperexponential(lambda1).chf(x); lambda1=' + str(lambda1) + ', x=' + str(x) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).chf(x)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    qlist = [0.001, 0.5, 0.999]
    for lambda1 in lambda1list:
        for q in qlist:
            print('<H3 Title="dist_hyperexponential(lambda1).qtf(x); lambda1=' + str(lambda1) + ', q=' + str(q) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).qtf(q)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(80)
    lambda1list = [3, 33]
    qlist = [0.001, 0.5, 0.999]
    for lambda1 in lambda1list:
        for q in qlist:
            print('<H3 Title="dist_hyperexponential(lambda1).isf(x); lambda1=' + str(lambda1) + ', q=' + str(q) + '">')
            for ctx in gui.ctxlist_boost2_real:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).isf(q)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).mode(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).mode()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).median(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).median()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).mean(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).mean()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).variance(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).variance()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).stdev(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).stdev()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).skewness(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).skewness()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).kurtosis(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).kurtosis()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(80)
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="dist_hyperexponential(lambda1).kurtosis_excess(); lambda1=' + str(lambda1) +  '">')
        for ctx in gui.ctxlist_boost2_real:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).kurtosis_excess()))
        print('</H3>')
        print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    lambda1list = [3, 33]
    tlist = [0.001, 0.5, 0.999]
    for lambda1 in lambda1list:
        for t in tlist:
            print('<H3 Title="dist_hyperexponential(lambda1).c_x(t); lambda1=' + str(lambda1) + ', t=' + str(t) + '">')
            for ctx in [fpm, mpm, dpm, gpm, apm]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).c_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(80)
    lambda1list = [3, 33]
    tlist = [-10, -2.5, 0.1]
    for lambda1 in lambda1list:
        for t in tlist:
            print('<H3 Title="dist_hyperexponential(lambda1).m_x(t); lambda1=' + str(lambda1) + ', t=' + str(t) + '">')
            for ctx in [fpm, mpm, dpm, gpm, apm]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).m_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(80)
    lambda1list = [3, 33]
    tlist = [-10, -2.5, 0.1]
    for lambda1 in lambda1list:
        for t in tlist:
            print('<H3 Title="dist_hyperexponential(lambda1).k_x(t); lambda1=' + str(lambda1) + ', t=' + str(t) + '">')
            for ctx in [fpm, mpm, dpm, gpm, apm]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_hyperexponential(lambda1).k_x(t)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(80)
    k = 4
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="ctx.dist_hyperexponential(lambda1).moments(i); lambda1=' + str(lambda1) +  '; i=1,..,' + str(k) + '">')
        for i in range(1, k+1):
            #for ctx in [fpm, mpm, dpm, gpm, apm]:
            for ctx in [mpm]:
                mu = ctx.dist_hyperexponential(lambda1).moments(i)
                print(ctx.fmtname + ', mu['+ str(i) + ']:', ctx.fmt(mu[i]))
            print()
        print('</H3>')
        print()
    print('</H2>')


def demo_full_cumulants():
    print('<H2 Title="demo_full_cumulants()">')
    gui.setdps(80)
    k = 4
    lambda1list = [3, 33]
    for lambda1 in lambda1list:
        print('<H3 Title="ctx.dist_hyperexponential(lambda1).cumulants(i); lambda1=' + str(lambda1) +  '; i=1,..,' + str(k) + '">')
        for i in range(1, k+1):
            #for ctx in [fpm, mpm, dpm, gpm, apm]:
            for ctx in [mpm]:
                kappa = ctx.dist_hyperexponential(lambda1).cumulants(i)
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











