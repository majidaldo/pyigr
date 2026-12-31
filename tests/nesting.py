import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import pyigr.connecting as c
    fi = c.Connecting(name='inner')
    _ = {
        'x': 'ix',
        'return': {  'r':'r' }}
    @fi.register(_)
    def ff(x, *, z=9):
        #return  {'k':x+y, 'ff': x}
        return {'args':(x,), 'r': x+z}
    #@fi.register()
    def fff(xx,):
        return 'xx'
    _ = fi
    _ = _.collapse()#.collapse().collapse()
    #_ = _.expand().expand().expand().expand()
    import pyigr.vis.mermaid as vz
    print(vz.FlowChart(_))
    #_({'ix':33})
    _
    return c, fi, vz


@app.cell
def _(c, fi, vz):
    fo = c.Connecting(name='outer')

    @fo.register({'x': 'x', 'g':'g3', })
    def of(x, g): return 'of'

    fo.add(fi.collapse())



    _ = vz.FlowChart(fo)
    #print(_)


    fo
    #fo.fmaps[-1]
    return (fo,)


@app.cell
def _(c, fo):
    foo = c.Connecting(name='outer2')


    @foo.register({'x': '0x', 'g':'of0', })
    def oof(x, g): return 'oof'

    foo.add(fo.collapse())
    foo
    return


if __name__ == "__main__":
    app.run()
