"""Design tokens: every colour, typeface and size used by the generated graphics."""

W = 830          # width of every full-width graphic (GitHub's README column is ~880px)
PAD = 32         # inner padding of panels

C = {
    "bg": "#0d0d10",       # near-black page
    "panel": "#101014",    # panel fill
    "raised": "#16161b",   # badges, plates
    "line": "#2a2931",     # borders
    "soft": "#1c1b21",     # hairlines inside panels
    "ink": "#ece9f1",      # soft white
    "muted": "#8d8a97",    # secondary text
    "dim": "#5d5b66",      # tertiary text
    "accent": "#a69aff",   # Replicka violet, used sparingly
}

# Graphics render inside <img>, so only system fonts are available.
FONTS = {
    "serif": "Georgia,'Iowan Old Style','Palatino Linotype','Noto Serif','DejaVu Serif',serif",
    "sans": "system-ui,-apple-system,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif",
    "mono": "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono','DejaVu Sans Mono',monospace",
}
# Average advance width in em, used to wrap and centre text without a font engine.
# Deliberately a little generous so text never overruns its panel.
ADV = {"serif": 0.52, "sans": 0.54, "mono": 0.61}

HEAT = ["#17161b", "#2a2931", "#46444f", "#6f6c7b", C["accent"]]
