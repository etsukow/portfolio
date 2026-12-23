"""Small single-colour inline drawings, independent of system emoji fonts."""
def pictogram(name, paths, rotation=0):
    return (f'<svg class="pic {name}" aria-hidden="true" focusable="false" '
            'viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            f'<g transform="rotate({rotation} 12 12)">{paths}</g></svg>')

star = pictogram('spark','<path stroke-width="2.16" stroke-linecap="butt" d="M12 0v24M0 12h24M3.515 3.515l16.97 16.97M20.485 3.515l-16.97 16.97"/>')
play = pictogram('playmark','<path fill="currentColor" stroke="none" d="M2 1L23 12 2 23Z"/>')
close = pictogram('dismiss','<path d="M5 5l14 14M19 5L5 19"/>')
replay = pictogram('refresh','<path d="M20 11a8 8 0 1 0-2 6M20 5v6h-6"/>')
def pointer(rotation=0):
    return pictogram('pointer','<path d="M2.5 12h19M14 4.5l7.5 7.5L14 19.5"/>',rotation)
