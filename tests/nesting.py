import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import pyigr.connecting as c
    fs = c.Connecting(name='inner')
    _ = {
        'x': '0x',
        'return': {  'r':'r' }
    }
    @fs.register(_)
    def ff(x, *, z=9):
        #return  {'k':x+y, 'ff': x}
        return {'args':(x,), 'r': x+z}
    @fs.register({ 'r': 'r', 'x':'r' , 'return':('r1', ) })
    def g(r, x): return  r,x
    fs.add_func(g, {'r':'g2', 'x':'0x', 'return': 'g3' }) # put before last to test
    fs.add_func(g, {'r':'r1', 'x':'r1', 'return': 'g2' })
    _ = fs
    _
    return c, fs


@app.cell
def _(c, fs):
    fo = c.Connecting(name='outer')


    @fo.register({'x': '0x', 'g':'g3', })
    def of(x, g): return 'of'

    fo.add(fs.collapse())
    fo

    (fo.nesting_dict())
    return (fo,)


@app.cell
def _(c, fo):
    foo = c.Connecting(name='outer2')


    @foo.register({'x': '0x', 'g':'of0', })
    def oof(x, g): return 'oof'

    foo.add(fo.collapse())
    foo

    (foo.nesting_dict())
    return (foo,)


@app.cell
def _(foo):
    import pyigr.vis.mermaid as vz
    _ = vz.NestingFlowChart(foo)
    str(_)


    _.nesting()
    return


if __name__ == "__main__":
    app.run()
