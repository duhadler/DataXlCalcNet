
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
    a = -3; c = 2; b = 5; x = 0.6
    print('math53:', math53.triangular_pdf(a, c, b, x))
    print(' dreal:', dreal.dist_triangular(a, c, b).pdf(x))
    print('   fpm:', fpm.dist_triangular(a, c, b).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6;
    print('math53:', math53.triangular_cdf(a, c, b, x))
    print(' dreal:', dreal.dist_triangular(a, c, b).cdf(x))
    print('   fpm:', fpm.dist_triangular(a, c, b).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; q = 0.9;
    print('math53:', math53.triangular_qtf(a, c, b, q))
    print(' dreal:', dreal.dist_triangular(a, c, b).qtf(q))
    print('   fpm:', fpm.dist_triangular(a, c, b).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; q = 0.8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; t = 0.9; gui.setdps(35)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_triangular(a, c, b).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; t = 0.9; gui.setdps(80)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; t = 0.9; gui.setdps(90)
    for ctx in [fpm, mpm, dpm, gpm, apm]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            mu = ctx.dist_triangular(a, c, b).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    a = -3; c = 2; b = 5; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in [fpm, mpm, dpm, gpm, apm]:
            kappa = ctx.dist_triangular(a, c, b).cumulants(i)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14],  xlim = [-2.0, 14])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14],  xlim = [-2.0, 14])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14],  xlim = [-2.0, 14])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14],  xlim = [-2.0, 14])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14],  xlim = [-2.0, 14])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14], xlim = [0.0, 1.0])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', a = [-3], c = [2.0], b = [5.0], tlim = [-6, 6])
    print('</H2>')


def demo_manual_plot_m_x():
    print('<H2 Title="demo_manual_plot_m_x()">')
    gui_plot(ctx = fpm, target = 'm_x', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14], tlim = [-2, 0.24])
    print('</H2>')


def demo_manual_plot_k_x():
    print('<H2 Title="demo_manual_plot_k_x()">')
    gui_plot(ctx = fpm, target = 'k_x', a = [-2, 1.5, 3], c = [2, 3, 6], b = [8, 11, 14], tlim = [-2, 1.24])
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Triangular distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-2.0, 8.8]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-1, 1]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    a = kwargs['a'] if 'a' in kwargs else [-1.5, 0.0, 1.5]
    c = kwargs['c'] if 'c' in kwargs else [1.5, 1.0, 3.5]
    b = kwargs['b'] if 'b' in kwargs else [5.1, 6.1, 8.8]
    funcname = 'dist_triangular'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'svg'

    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(a)):
            dlist.append(ctx.dist_triangular(a[j], c[j], b[j]))
            ltext.append('a=' + str(a[j]) + ', c=' + str(c[j])+ ', b=' + str(b[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + ctx.name + '.' + funcname \
            + '(a = ' + str(a[0]) + ', c = ' + str(c[0]) + ', b = ' + str(b[0]) + ')'
        DistPlot(ctx = ctx, f = ctx.dist_triangular(a[0], c[0], b[0]).c_x , Title = Title, 
            xlim = tlim,  ylim = ylim, target = target, ShiftZero=0.0001, 
            IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)




''' Start of full tests with parameter lists'''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for x in xlist:
                print('<H3 Title="dist_triangular(a, c, b).pdf(x); a=' + str(a) + ', b=' + str(b) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).pdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for x in xlist:
                print('<H3 Title="dist_triangular(a, c, b).cdf(x); a=' + str(a) + ', b=' + str(b) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).cdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for x in xlist:
                print('<H3 Title="dist_triangular(a, c, b).sf(x); a=' + str(a) + ', b=' + str(b) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).sf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for x in xlist:
                print('<H3 Title="dist_triangular(a, c, b).hf(x); a=' + str(a) + ', b=' + str(b) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).hf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for x in xlist:
                print('<H3 Title="dist_triangular(a, c, b).chf(x); a=' + str(a) + ', b=' + str(b) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).chf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for q in qlist:
                print('<H3 Title="dist_triangular(a, c, b).qtf(x); a=' + str(a) + ', b=' + str(b) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).qtf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for q in qlist:
                print('<H3 Title="dist_triangular(a, c, b).isf(x); a=' + str(a) + ', b=' + str(b) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).isf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).mode(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).mode()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).median(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).median()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).mean(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).mean()))
            print('</H3>')
            print()
    print('</H2>')

def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).variance(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).variance()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).stdev(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).stdev()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).skewness(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).skewness()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).kurtosis(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).kurtosis()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="dist_triangular(a, c, b).kurtosis_excess(); a=' + str(a) + ', b=' + str(b) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).kurtosis_excess()))
            print('</H3>')
            print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for t in tlist:
                print('<H3 Title="dist_triangular(a, c, b).c_x(t); a=' + str(a) + ', b=' + str(b) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).c_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for t in tlist:
                print('<H3 Title="dist_triangular(a, c, b).m_x(t); a=' + str(a) + ', b=' + str(b) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).m_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for a in alist:
        for b in blist:
            for t in tlist:
                print('<H3 Title="dist_triangular(a, c, b).k_x(t); a=' + str(a) + ', b=' + str(b) + ', t=' + str(t) + '">')
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_triangular(a, c, b).k_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="ctx.dist_triangular(a, c, b).moments(i); a=' + str(a) + '; b=' + str(b) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    mu = ctx.dist_triangular(a, c, b).moments(i)
                    print(ctx.fmtname + ', mu['+ str(i) + ']:', ctx.fmt(mu[i]))
                print()
            print('</H3>')
            print()
    print('</H2>')


def demo_full_cumulants():
    print('<H2 Title="demo_full_cumulants()">')
    gui.setdps(90)
    k = 4
    alist = [0, -2.3]
    blist = [1, 3.2]
    for a in alist:
        for b in blist:
            print('<H3 Title="ctx.dist_triangular(a, c, b).cumulants(i); a=' + str(a) + '; b=' + str(b) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in [fpm, mpm, dpm, gpm, apm]:
                    kappa = ctx.dist_triangular(a, c, b).cumulants(i)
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











