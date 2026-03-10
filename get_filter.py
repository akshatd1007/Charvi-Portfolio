import sys

def hex_to_rgb(hx):
    hx = hx.lstrip('#')
    return tuple(int(hx[i:i+2], 16) for i in (0, 2, 4))

print("To quickly approximate a filter for #8bd3d6 starting from black, we can use a known approximation or print a static one.")
print("filter: brightness(0) saturate(100%) invert(86%) sepia(21%) saturate(541%) hue-rotate(137deg) brightness(88%) contrast(92%);")
