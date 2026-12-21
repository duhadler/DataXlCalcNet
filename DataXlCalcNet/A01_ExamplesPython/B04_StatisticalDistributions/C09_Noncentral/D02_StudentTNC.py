
import time
from xlcalcnet import gui, fpm, mpm, dpm
if gui.has_gpm: from xlcalcnet import gpm
if gui.has_apm: from xlcalcnet import apm
if gui.has_xlcalcnet2: from xlcalcnet import mreal
from xlcalcnet import math53, sreal, dreal, ereal, qreal, oreal

def main_tests():
    #main_manual_tests()
    main_plot_tests() # start the Output monitor before running this! 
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
#    demo_manual_qtf()
#    demo_manual_isf()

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
#    demo_manual_plot_c_x()
#    demo_manual_plot_m_x()
#    demo_manual_plot_k_x()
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
    n = 5; delta = 8; x = 6.6
    print('math53:', math53.student_t_nc_pdf(n, delta, x))
    print(' dreal:', dreal.dist_student_t_nc(n, delta).pdf(x))
    print('   fpm:', fpm.dist_student_t_nc(n, delta).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6;
    print('math53:', math53.student_t_nc_cdf(n, delta, x))
    print(' dreal:', dreal.dist_student_t_nc(n, delta).cdf(x))
    print('   fpm:', fpm.dist_student_t_nc(n, delta).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    n = 5; delta = 8; q = 0.9;
    print('math53:', math53.student_t_nc_qtf(n, delta, q))
    print(' dreal:', dreal.dist_student_t_nc(n, delta).qtf(q))
    print('   fpm:', fpm.dist_student_t_nc(n, delta).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    n = 5; delta = 8; x = 6.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    n = 5; delta = 8; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    n = 5; delta = 8; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    n = 5; delta = 8; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    n = 5; delta = 8; t = 0.9; gui.setdps(35)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_student_t_nc(n, delta).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    n = 5; delta = 8; t = 0.4; gui.setdps(80)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    n = 5; delta = 8; t = 0.4; gui.setdps(90)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    n = 5; delta = 8; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            mu = ctx.dist_student_t_nc(n, delta).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    n = 5; delta = 8; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            kappa = ctx.dist_student_t_nc(n, delta).cumulants(i)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [-10, 10])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [-10, 10])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [-10, 10])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [-10, 10])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [-10, 10])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [0, 1])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', n = [8, 8, 8], delta = [-4, 0, 4],  xlim = [0, 1])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', n = [11.5], delta = [22.0], tlim = [-44, 44])
    print('</H2>')


def demo_manual_plot_m_x():
    print('<H2 Title="demo_manual_plot_m_x()">')
    print('Skipped')
    print('</H2>')


def demo_manual_plot_k_x():
    print('<H2 Title="demo_manual_plot_k_x()">')
    print('Skipped')
    print('</H2>')




def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Noncentral t distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-2.0, 8.8]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-1, 1]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    n = kwargs['n'] if 'n' in kwargs else [-1.5, 0.0, 1.5]
    delta = kwargs['delta'] if 'delta' in kwargs else [5.1, 6.1, 8.8]
    funcname = 'dist_student_t_nc'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'pdf'

    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(n)):
            dlist.append(ctx.dist_student_t_nc(n[j], delta[j]))
            ltext.append('n=' + str(n[j]) + ', delta=' + str(delta[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + ctx.name + '.' + funcname \
            + '(n = ' + str(n[0]) + ', delta = ' + str(delta[0])  + ')'
        DistPlot(ctx = ctx, f = ctx.dist_student_t_nc(n[0], delta[0]).c_x , Title = Title, 
            xlim = tlim,  ylim = ylim, target = target, ShiftZero=0.0001, 
            IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)




''' Start of full tests with parameter lists'''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for x in xlist:
                print('<H3 Title="dist_student_t_nc(n, delta).pdf(x); n=' + str(n) + ', delta=' + str(delta) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).pdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for x in xlist:
                print('<H3 Title="dist_student_t_nc(n, delta).cdf(x); n=' + str(n) + ', delta=' + str(delta) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).cdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for x in xlist:
                print('<H3 Title="dist_student_t_nc(n, delta).sf(x); n=' + str(n) + ', delta=' + str(delta) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).sf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for x in xlist:
                print('<H3 Title="dist_student_t_nc(n, delta).hf(x); n=' + str(n) + ', delta=' + str(delta) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).hf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for x in xlist:
                print('<H3 Title="dist_student_t_nc(n, delta).chf(x); n=' + str(n) + ', delta=' + str(delta) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).chf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for q in qlist:
                print('<H3 Title="dist_student_t_nc(n, delta).qtf(x); n=' + str(n) + ', delta=' + str(delta) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).qtf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for q in qlist:
                print('<H3 Title="dist_student_t_nc(n, delta).isf(x); n=' + str(n) + ', delta=' + str(delta) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).isf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).mode(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).mode()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).median(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).median()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).mean(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).mean()))
            print('</H3>')
            print()
    print('</H2>')

def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).variance(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).variance()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).stdev(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).stdev()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).skewness(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).skewness()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).kurtosis(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).kurtosis()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="dist_student_t_nc(n, delta).kurtosis_excess(); n=' + str(n) + ', delta=' + str(delta) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).kurtosis_excess()))
            print('</H3>')
            print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for t in tlist:
                print('<H3 Title="dist_student_t_nc(n, delta).c_x(t); n=' + str(n) + ', delta=' + str(delta) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).c_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for t in tlist:
                print('<H3 Title="dist_student_t_nc(n, delta).m_x(t); n=' + str(n) + ', delta=' + str(delta) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).m_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    alist = [0, -2.3]
    blist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for n in alist:
        for delta in blist:
            for t in tlist:
                print('<H3 Title="dist_student_t_nc(n, delta).k_x(t); n=' + str(n) + ', delta=' + str(delta) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_student_t_nc(n, delta).k_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    alist = [0, -2.3]
    blist = [1, 3.2]
    for n in alist:
        for delta in blist:
            print('<H3 Title="ctx.dist_student_t_nc(n, delta).moments(i); n=' + str(n) + '; delta=' + str(delta) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    mu = ctx.dist_student_t_nc(n, delta).moments(i)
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
    for n in alist:
        for delta in blist:
            print('<H3 Title="ctx.dist_student_t_nc(n, delta).cumulants(i); n=' + str(n) + '; delta=' + str(delta) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    kappa = ctx.dist_student_t_nc(n, delta).cumulants(i)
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











