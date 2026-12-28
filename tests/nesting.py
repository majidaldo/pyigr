import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import pyigr.connecting as c
    fi = c.Connecting(name='inner')
    _ = {
        'x': '0x',
        'return': {  'r':'r' }
    }
    @fi.register(_)
    def ff(x, *, z=9):
        #return  {'k':x+y, 'ff': x}
        return {'args':(x,), 'r': x+z}
    @fi.register({ 'r': 'r', 'x':'r' , 'return':('gr', ) })
    def g(r, x): return  r,x
    _ = fi
    _
    return c, fi


@app.cell
def _(c, fi):
    fo = c.Connecting(name='outer')


    @fo.register({'x': '0x', 'g':'g3', })
    def of(x, g): return 'of'

    fo.add(fi.collapse())
    fo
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
    _ = vz.FlowChart(foo)
    print(_)
    foo
    return


@app.cell
def _():
    import marimo as mo
    _ = """

    ---
    title: outer2
    ---
    flowchart
    direction TD
    af2d85eb9ba7497486d63d7fd2e80470@{shape: stadium, label: "0x"}
    a2eb82b20b0844e3b958f4a2e2ca0029[\"oof"/]
    a7cbd647f6ad470e8f1ee083df881ff4@{shape: stadium, label: "of0"}
    b317603a44494dd29e490eb7148223c4@{shape: stadium, label: "oof0"}
    subgraph sdfdsfsddsfsdfdfsdfsd
    af2d85eb9ba7497486d63d7fd2e80470@{shape: stadium, label: "0x"}
    655c4d93f4f24c478b4e58da447c6a15[\"of"/]
    141d2bcdbf734d38bdc61256bdf89428@{shape: stadium, label: "g3"}
    a7cbd647f6ad470e8f1ee083df881ff4@{shape: stadium, label: "of0"}
    end

    """

    mo.mermaid(_)
    return


if __name__ == "__main__":
    app.run()
