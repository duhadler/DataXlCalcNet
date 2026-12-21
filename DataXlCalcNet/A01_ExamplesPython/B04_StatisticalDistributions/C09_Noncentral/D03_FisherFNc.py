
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
    m = 5; n = 12; lambda1 = 7; lambda1 = 7; x = 0.6
    print('math53:', math53.fisher_f_nc_pdf(m, n, lambda1, x))
    print(' dreal:', dreal.dist_fisher_f_nc_nc(m, n, lambda1).pdf(x))
    print('   fpm:', fpm.dist_fisher_f_nc_nc(m, n, lambda1).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6;
    print('math53:', math53.fisher_f_nc_cdf(m, n, lambda1, x))
    print(' dreal:', dreal.dist_fisher_f_nc_nc(m, n, lambda1).cdf(x))
    print('   fpm:', fpm.dist_fisher_f_nc_nc(m, n, lambda1).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; q = 0.9;
    print('math53:', math53.fisher_f_nc_qtf(m, n, lambda1, q))
    print(' dreal:', dreal.dist_fisher_f_nc_nc(m, n, lambda1).qtf(q))
    print('   fpm:', fpm.dist_fisher_f_nc_nc(m, n, lambda1).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; x = 0.6; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).chf(x)))
    print('</H2>')


def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; q = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(80)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; gui.setdps(60)
    for ctx in gui.ctxlist_dist: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).range_upper_endpoint()))
    print('</H2>')




def demo_manual_c_x():
    print('<H2 Title="demo_manual_c_x">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; t = 0.9; gui.setdps(35)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.cplxctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).c_x(t)))
    print('</H2>')


def demo_manual_m_x():
    print('<H2 Title="demo_manual_m_x">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; t = 0.9; gui.setdps(80)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).m_x(t)))
    print('</H2>')


def demo_manual_k_x():
    print('<H2 Title="demo_manual_k_x">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; t = 0.9; gui.setdps(90)
    for ctx in gui.ctxlist_pm: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).k_x(t)))
    print('</H2>')


def demo_manual_raw_moments():
    print('<H2 Title="demo_manual_raw_moments()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            mu = ctx.dist_fisher_f_nc_nc(m, n, lambda1).moments(i)
            print(ctx.fmtname + ', mu['+ str(i) + ']:', mu[i])
        print()
    print('</H2>')


def demo_manual_cumulants():
    print('<H2 Title="demo_manual_cumulants()">')
    #from xlcalcnet import *
    m = 5; n = 12; lambda1 = 7; k=4; gui.setdps(70)
    for i in range(1, k+1):
        for ctx in gui.ctxlist_pm:
            kappa = ctx.dist_fisher_f_nc_nc(m, n, lambda1).cumulants(i)
            print(ctx.fmtname + ', kappa['+ str(i) + ']:', kappa[i])
        print()
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0, 6])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0, 6])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0, 6])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0, 6])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0, 6])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3],  xlim = [0.0, 1.0],  ylim = [0.0, 10.0])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', m = [2.1, 5.5, 13], n = [2, 5, 14],  lambda1 = [7, 5, 3], xlim = [0.0, 1.0],  ylim = [0.0, 10.0])
    print('</H2>')


def demo_manual_plot_c_x():
    print('<H2 Title="demo_manual_plot_c_x()">')
    gui_plot(ctx = fpm, target = 'c_x', m = [13.5], n = [12.1], tlim = [-12, 12])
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
    Title = kwargs['Title'] if 'Title' in kwargs else 'Noncentral Fisher F distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-2.0, 8.8]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-1, 1]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    m = kwargs['m'] if 'm' in kwargs else [-1.5, 0.0, 1.5]
    n = kwargs['n'] if 'n' in kwargs else [5.1, 6.1, 8.8]
    lambda1 = kwargs['lambda1'] if 'lambda1' in kwargs else [5.1, 6.1, 8.8]
    funcname = 'dist_fisher_f_nc'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'pdf'

    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(m)):
            dlist.append(ctx.dist_fisher_f_nc(m[j], n[j], lambda1[j]))
            ltext.append('m=' + str(m[j]) + ', n=' + str(n[j])+ ', lambda1=' + str(lambda1[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)
    else:
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D09_FuncPlot2d;
        DistPlot = D09_FuncPlot2d.FuncPlot2d
        Title += ', characteristic function \n ' + ctx.name + '.' + funcname \
            + '(m = ' + str(m[0]) + ', n = ' + str(n[0])  + ')'
        DistPlot(ctx = ctx, f = ctx.dist_fisher_f_nc(m[0], n[0]).c_x , Title = Title, 
            xlim = tlim,  ylim = ylim, target = target, ShiftZero=0.0001, 
            IsCharfunc=True, FileName=FileName, OutputMode=OutputMode)




''' Start of full tests with parameter lists'''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for x in xlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).pdf(x); m=' + str(m) + ', n=' + str(n) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).pdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_cdf():
    print('<H2 Title="demo_full_cdf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for x in xlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).cdf(x); m=' + str(m) + ', n=' + str(n) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).cdf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_sf():
    print('<H2 Title="demo_full_sf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for x in xlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).sf(x); m=' + str(m) + ', n=' + str(n) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).sf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_hf():
    print('<H2 Title="demo_full_hf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for x in xlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).hf(x); m=' + str(m) + ', n=' + str(n) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).hf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_chf():
    print('<H2 Title="demo_full_chf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    xlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for x in xlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).chf(x); m=' + str(m) + ', n=' + str(n) + ', x=' + str(x) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).chf(x)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_qtf():
    print('<H2 Title="demo_full_qtf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for q in qlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).qtf(x); m=' + str(m) + ', n=' + str(n) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).qtf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_isf():
    print('<H2 Title="demo_full_isf">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    qlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for q in qlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).isf(x); m=' + str(m) + ', n=' + str(n) + ', q=' + str(q) + '">')
                for ctx in gui.ctxlist_dist:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).isf(q)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).mode(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).mode()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).median(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).median()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).mean(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).mean()))
            print('</H3>')
            print()
    print('</H2>')

def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).variance(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).variance()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).stdev(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).stdev()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).skewness(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).skewness()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).kurtosis(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).kurtosis()))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).kurtosis_excess(); m=' + str(m) + ', n=' + str(n) + '">')
            for ctx in gui.ctxlist_dist:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).kurtosis_excess()))
            print('</H3>')
            print()
    print('</H2>')



def demo_full_c_x():
    print('<H2 Title="demo_full_c_x">')
    gui.setdps(40)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for t in tlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).c_x(t); m=' + str(m) + ', n=' + str(n) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).c_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_m_x():
    print('<H2 Title="demo_full_m_x">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for t in tlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).m_x(t); m=' + str(m) + ', n=' + str(n) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).m_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_k_x():
    print('<H2 Title="demo_full_k_x">')
    gui.setdps(90)
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    tlist = [0.001, 0.5, 0.999]
    for m in mlist:
        for n in nlist:
            for t in tlist:
                print('<H3 Title="dist_fisher_f_nc_nc(m, n, lambda1).k_x(t); m=' + str(m) + ', n=' + str(n) + ', t=' + str(t) + '">')
                for ctx in gui.ctxlist_pm:
                    print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_fisher_f_nc_nc(m, n, lambda1).k_x(t)))
                print('</H3>')
                print()
    print('</H2>')


def demo_full_raw_moments():
    print('<H2 Title="demo_full_raw_moments()">')
    gui.setdps(90)
    k = 4
    mlist = [0, -2.3]
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="ctx.dist_fisher_f_nc_nc(m, n, lambda1).moments(i); m=' + str(m) + '; n=' + str(n) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    mu = ctx.dist_fisher_f_nc_nc(m, n, lambda1).moments(i)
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
    nlist = [1, 3.2]
    for m in mlist:
        for n in nlist:
            print('<H3 Title="ctx.dist_fisher_f_nc_nc(m, n, lambda1).cumulants(i); m=' + str(m) + '; n=' + str(n) + '; i=1,..,' + str(k) + '">')
            for i in range(1, k+1):
                for ctx in gui.ctxlist_pm:
                    kappa = ctx.dist_fisher_f_nc_nc(m, n, lambda1).cumulants(i)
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











