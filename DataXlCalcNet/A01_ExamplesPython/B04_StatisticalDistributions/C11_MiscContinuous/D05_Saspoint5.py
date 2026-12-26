
import time
from xlcalcnet import gui
from xlcalcnet import math53, sreal, dreal, ereal, qreal

def main_tests():
    main_manual_tests()
#    main_manual_plots()
#    main_full_tests()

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

    print('</H1>')





''' Start of demos in manual '''
def demo_manual_math53_pdf():
    print('<H2 Title="demo_manual_math53_pdf()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6
    print('math53:', math53.saspoint5_pdf(mu, c, x))
    print(' dreal:', dreal.dist_saspoint5(mu, c).pdf(x))
    print('</H2>')


def demo_manual_math53_cdf():
    print('<H2 Title="demo_manual_math53_cdf()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6
    print('math53:', math53.saspoint5_cdf(mu, c, x))
    print(' dreal:', dreal.dist_saspoint5(mu, c).cdf(x))
    print('</H2>')


def demo_manual_math53_qtf():
    print('<H2 Title="demo_manual_math53_qtf()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; q = 0.9;
    print('math53:', math53.saspoint5_qtf(mu, c, q))
    print(' dreal:', dreal.dist_saspoint5(mu, c).qtf(q))
    print('</H2>')



def demo_manual_pdf():
    print('<H2 Title="demo_manual_pdf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).pdf(x)))
    print('</H2>')


def demo_manual_cdf():
    print('<H2 Title="demo_manual_cdf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).cdf(x)))
    print('</H2>')


def demo_manual_sf():
    print('<H2 Title="demo_manual_sf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).sf(x)))
    print('</H2>')


def demo_manual_hf():
    print('<H2 Title="demo_manual_hf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).hf(x)))
    print('</H2>')


def demo_manual_chf():
    print('<H2 Title="demo_manual_chf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; x = 0.6; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).chf(x)))
    print('</H2>')




def demo_manual_qtf():
    print('<H2 Title="demo_manual_qtf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; q = 0.9; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).qtf(q)))
    print('</H2>')


def demo_manual_isf():
    print('<H2 Title="demo_manual_isf">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; q = 0.9; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).isf(q)))
    print('</H2>')



def demo_manual_mode():
    print('<H2 Title="demo_manual_mode()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).mode()))
    print('</H2>')


def demo_manual_median():
    print('<H2 Title="demo_manual_median()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).median()))
    print('</H2>')


def demo_manual_mean():
    print('<H2 Title="demo_manual_mean()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).mean()))
    print('</H2>')


def demo_manual_variance():
    print('<H2 Title="demo_manual_variance()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).variance()))
    print('</H2>')


def demo_manual_stdev():
    print('<H2 Title="demo_manual_stdev()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).stdev()))
    print('</H2>')


def demo_manual_skewness():
    print('<H2 Title="demo_manual_skewness()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).skewness()))
    print('</H2>')


def demo_manual_kurtosis():
    print('<H2 Title="demo_manual_kurtosis()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).kurtosis()))
    print('</H2>')


def demo_manual_kurtosis_excess():
    print('<H2 Title="demo_manual_kurtosis_excess()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).kurtosis_excess()))
    print('</H2>')


def demo_manual_support_lower_endpoint():
    print('<H2 Title="demo_manual_support_lower_endpoint()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).support_lower_endpoint()))
    print('</H2>')


def demo_manual_support_upper_endpoint():
    print('<H2 Title="demo_manual_support_upper_endpoint()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).support_upper_endpoint()))
    print('</H2>')


def demo_manual_range_lower_endpoint():
    print('<H2 Title="demo_manual_range_lower_endpoint()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).range_lower_endpoint()))
    print('</H2>')


def demo_manual_range_upper_endpoint():
    print('<H2 Title="demo_manual_range_upper_endpoint()">')
    #from xlcalcnet import *
    mu = -1.5; c = 2.1; gui.setdps(90)
    for ctx in [sreal, dreal, ereal, qreal]: print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).range_upper_endpoint()))
    print('</H2>')






''' Start of distribution plots shown in manual '''
def demo_manual_plot_pdf():
    print('<H2 Title="demo_manual_plot_pdf()">')
    gui_plot(ctx = dreal, target = 'pdf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [-20, 20])
    print('</H2>')


def demo_manual_plot_cdf():
    print('<H2 Title="demo_manual_plot_cdf()">')
    gui_plot(ctx = dreal, target = 'cdf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [-20, 20])
    print('</H2>')


def demo_manual_plot_sf():
    print('<H2 Title="demo_manual_plot_sf()">')
    gui_plot(ctx = dreal, target = 'sf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [-20, 20])
    print('</H2>')



def demo_manual_plot_hf():
    print('<H2 Title="demo_manual_plot_hf()">')
    gui_plot(ctx = dreal, target = 'hf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [-20, 20])
    print('</H2>')


def demo_manual_plot_chf():
    print('<H2 Title="demo_manual_plot_chf()">')
    gui_plot(ctx = dreal, target = 'chf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [-20, 20])
    print('</H2>')



def demo_manual_plot_qtf():
    print('<H2 Title="demo_manual_plot_qtf()">')
    gui_plot(ctx = dreal, target = 'qtf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [0.0, 1], ylim = [-40.0, 40])
    print('</H2>')


def demo_manual_plot_isf():
    print('<H2 Title="demo_manual_plot_isf()">')
    gui_plot(ctx = dreal, target = 'isf', mu = [-3, 0, 3], c = [3, 5, 7], xlim = [0.0, 1], ylim = [-40.0, 40])
    print('</H2>')






def gui_plot(**kwargs):
    ctx = kwargs['ctx'] if 'ctx' in kwargs else fpm
    target = kwargs['target'] if 'target' in kwargs else 'pdf'
    Title = kwargs['Title'] if 'Title' in kwargs else 'Saspoint5 distribution'
    xlim = kwargs['xlim'] if 'xlim' in kwargs else [-5, 5]
    tlim = kwargs['tlim'] if 'tlim' in kwargs else [-10, 0.5]
    ylim = kwargs['ylim'] if 'ylim' in kwargs else None
    mu = kwargs['mu'] if 'mu' in kwargs else [3, 7, 5]
    c = kwargs['c'] if 'c' in kwargs else [3, 7, 5]
    funcname = 'dist_saspoint5'
    FileName = ctx.name + '_' + funcname + '_' + target
    OutputMode = kwargs['OutputMode'] if 'OutputMode' in kwargs else 'svg'


    if (target != 'c_x'):
        from A01_ExamplesPython.B18_FunctionsAndCurvesPlots.C01_Intro_Parametric2D \
            import D07_DistPlotContinuous;
        DistPlot = D07_DistPlotContinuous.DistPlotContinuous
        dlist = []
        ltext = []
        for j in range(len(mu)):
            dlist.append(ctx.dist_saspoint5(mu[j], c[j]))
            ltext.append('mu=' + str(mu[j]) + ', c=' + str(c[j]))
        DistPlot(Title=Title, dlist=dlist, xlim=xlim,  ylim=ylim, tlim=tlim,
            target=target, ltext=ltext, FileName=FileName, OutputMode=OutputMode)



''' Start of full demos with parameter lists '''
def demo_full_pdf():
    print('<H2 Title="demo_full_pdf">')
    gui.setdps(90)
    nulist = [3, 33]
    xlist = [2.0, 10.0, 20.0]
    for n in nulist:
        for x in xlist:
            print('<H3 Title="dist_saspoint5(mu, c).pdf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).pdf(x)))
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
            print('<H3 Title="dist_saspoint5(mu, c).cdf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).cdf(x)))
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
            print('<H3 Title="dist_saspoint5(mu, c).sf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).sf(x)))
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
            print('<H3 Title="dist_saspoint5(mu, c).hf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).hf(x)))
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
            print('<H3 Title="dist_saspoint5(mu, c).chf(x); n=' + str(n) + ', x=' + str(x) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).chf(x)))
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
            print('<H3 Title="dist_saspoint5(mu, c).qtf(x); n=' + str(n) + ', q=' + str(q) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).qtf(q)))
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
            print('<H3 Title="dist_saspoint5(mu, c).isf(x); n=' + str(n) + ', q=' + str(q) + '">')
            for ctx in [sreal, dreal, ereal, qreal]:
                print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).isf(q)))
            print('</H3>')
            print()
    print('</H2>')


def demo_full_mode():
    print('<H2 Title="demo_full_mode">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).mode(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).mode()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_median():
    print('<H2 Title="demo_full_median">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).median(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).median()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_mean():
    print('<H2 Title="demo_full_mean">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).mean(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).mean()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_variance():
    print('<H2 Title="demo_full_variance">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).variance(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).variance()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_stdev():
    print('<H2 Title="demo_full_stdev">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).stdev(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).stdev()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_skewness():
    print('<H2 Title="demo_full_skewness">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).skewness(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).skewness()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis():
    print('<H2 Title="demo_full_kurtosis">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).kurtosis(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).kurtosis()))
        print('</H3>')
        print()
    print('</H2>')


def demo_full_kurtosis_excess():
    print('<H2 Title="demo_full_kurtosis_excess">')
    gui.setdps(90)
    nulist = [3, 33]
    for n in nulist:
        print('<H3 Title="dist_saspoint5(mu, c).kurtosis_excess(); n=' + str(n) +  '">')
        for ctx in [sreal, dreal, ereal, qreal]:
            print(ctx.fmtname + ': ' + ctx.fmt(ctx.dist_saspoint5(mu, c).kurtosis_excess()))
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











