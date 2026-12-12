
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



''' Start of tests in manual'''
def demo_manual_math53_pdf():
    print('<H2 Title="demo_manual_math53_pdf()">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6;
    print('math53:', math53.normal_pdf(m, s, x))
    print(' dreal:', dreal.dist_normal(m, s).pdf(x))
    print('   fpm:', fpm.dist_normal(m, s).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6;
    print('math53:', math53.normal_cdf(m, s, x))
    print(' dreal:', dreal.dist_normal(m, s).cdf(x))
    print('   fpm:', fpm.dist_normal(m, s).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    m = -1; s = 2; q = 0.9;
    print('math53:', math53.normal_qtf(m, s, q))
    print(' dreal:', dreal.dist_normal(m, s).qtf(q))
    print('   fpm:', fpm.dist_normal(m, s).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    m = -1; s = 2; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    m = -1; s = 2; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    m = -1; s = 2; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    m = -1; s = 2; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    m = -1; s = 2; t = 0.9; gui.setdps(35)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_normal(m, s).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    m = -1; s = 2; t = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    m = -1; s = 2; t = 0.9; gui.setdps(90)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    m = -1; s = 2; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            mu = ctx.dist_normal(m, s).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    m = -1; s = 2; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            kappa = ctx.dist_normal(m, s).cumulants(i)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', m = [-4, 1.5, 3], s = [2, 3, 4],  xlim = [-10.0, 15])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', m = [-4, 1.5, 3], s = [2, 3, 4],  xlim = [-10.0, 15])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', m = [-4, 1.5, 3], s = [2, 3, 4],  xlim = [-10.0, 15])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', m = [-4, 1.5, 3], s = [2, 3, 4],  xlim = [-10.0, 15])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', m = [-4, 1.5, 3], s = [2, 3, 4],  xlim = [-10.0, 15])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', m = [-4, 1.5, 3], s = [2, 3, 4], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', m = [-4, 1.5, 3], s = [2, 3, 4], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', m = [12.0], s = [2.0], tlim = [-1.5, 1.5])
    print('</H2>')


def demo_manual_plot_m_x():
    print('<H2 Title="demo_manual_plot_m_x()">')
    gui_plot(ctx = fpm, target = 'm_x', m = [-4, 1.5, 3], s = [2, 3, 4], tlim = [-0.8, 0.8], ylim = [0, 10])
    print('</H2>')


def demo_manual_plot_k_x():
    print('<H2 Title="demo_manual_plot_k_x()">')
    gui_plot(ctx = fpm, target = 'k_x', m = [-4, 1.5, 3], s = [2, 3, 4], tlim = [-2, 2])
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Normal distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-2.0, 8.8]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-1, 1]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    m = kwargs['m'] if 'm' in kwargs else [-1.5, 0.0, 1.5]
    s = kwargs['s'] if 's' in kwargs else [5.1, 6.1, 8.8]
    funcname = 'dist_normal'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'svg'

    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(m)):
            dlist.append(ctx.dist_normal(m[j], s[j]))
            ltext.append('m=' + str(m[j]) + ', s=' + str(s[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + ctx.name + '.' + funcname \
            + '(m = ' + str(m[0]) + ', s = ' + str(s[0])  + ')'
        DistPlot(ctx = ctx, f = ctx.dist_normal(m[0], s[0]).c_x , Title = Title, 
            xlim = tlim,  ylim = ylim, target = target, ShiftZero=0.0001, 
            IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)




''' Start of full tests with parameter lists'''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for x in xlist:
                print('<H3 Title="dist_normal(m, s).pdf(x); m=' + str(m) + ', s=' + str(s) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).pdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for x in xlist:
                print('<H3 Title="dist_normal(m, s).cdf(x); m=' + str(m) + ', s=' + str(s) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).cdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for x in xlist:
                print('<H3 Title="dist_normal(m, s).sf(x); m=' + str(m) + ', s=' + str(s) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).sf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for x in xlist:
                print('<H3 Title="dist_normal(m, s).hf(x); m=' + str(m) + ', s=' + str(s) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).hf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for x in xlist:
                print('<H3 Title="dist_normal(m, s).chf(x); m=' + str(m) + ', s=' + str(s) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).chf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for q in qlist:
                print('<H3 Title="dist_normal(m, s).qtf(x); m=' + str(m) + ', s=' + str(s) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).qtf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for q in qlist:
                print('<H3 Title="dist_normal(m, s).isf(x); m=' + str(m) + ', s=' + str(s) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).isf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).mode(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).mode()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).median(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).median()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).mean(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).mean()))
            print('</H3>')
            print()
    print('</H2>')

def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).variance(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).variance()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).stdev(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).stdev()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).skewness(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).skewness()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).kurtosis(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).kurtosis()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="dist_normal(m, s).kurtosis_excess(); m=' + str(m) + ', s=' + str(s) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).kurtosis_excess()))
            print('</H3>')
            print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for t in tlist:
                print('<H3 Title="dist_normal(m, s).c_x(t); m=' + str(m) + ', s=' + str(s) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).c_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for t in tlist:
                print('<H3 Title="dist_normal(m, s).m_x(t); m=' + str(m) + ', s=' + str(s) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).m_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    mlist = [0, -2.3]
    slist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for s in slist:
            for t in tlist:
                print('<H3 Title="dist_normal(m, s).k_x(t); m=' + str(m) + ', s=' + str(s) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_normal(m, s).k_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="ctx.dist_normal(m, s).moments(i); m=' + str(m) + '; s=' + str(s) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    mu = ctx.dist_normal(m, s).moments(i)
                    print(ctx.fmtname + ', mu['+ str(i) + ']:', ctx.fmt(mu[i]))
                print()
            print('</H3>')
            print()
    print('</H2>')


def demo_full_cumulants():
    print('<H2 Title="demo_full_cumulants()">')
    gui.setdps(90)
    k = 4
    mlist = [0, -2.3]
    slist = [1, 3.2]
    for m in mlist:
        for s in slist:
            print('<H3 Title="ctx.dist_normal(m, s).cumulants(i); m=' + str(m) + '; s=' + str(s) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    kappa = ctx.dist_normal(m, s).cumulants(i)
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











