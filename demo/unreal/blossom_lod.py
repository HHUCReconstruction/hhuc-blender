"""Resolve subpixel blossoms without recolouring trunks or nearby hedges."""

# Linear RGB, weighted by petal triangle area across the eight cherry and
# five crabapple sprig prototypes in the Blender exchange.
PETALS = {'Cherry': (.93431, .85715, .90656), 'Crabapple': (.74121, .29698, .40869)}
SUPPORTS = {'醉花樱 · 花萼', '醉花樱 · 紫褐嫩枝'}


def sprig_species(mesh):
    ref = mesh['instances'][0]
    if ref['group'] == 'prototype':
        if ref['name'].startswith('早樱 · 花枝'):
            return 'Cherry'
        if ref['name'].startswith('海棠 · 花枝'):
            return 'Crabapple'
    return None


def cast_sprig_shadow(mesh):
    # Each crown repeats a shuffled set of 8 white or 5 pink sprays.
    # Sample one per set for shadows. Stacking all the opaque petal
    # silhouettes blocks the sun entirely in the lower canopy.
    return not sprig_species(mesh) or mesh['instances'][0]['name'].endswith('00盛花')


def keep_petal_area(mesh):
    # Retain the projected petal area on alternate sprays for aerial views.
    # The other half preserves gaps and true stem widths in the path view.
    return bool(sprig_species(mesh) and mesh['instances'][0]['name'].endswith(
        ('01盛花', '03盛花', '05盛花', '07盛花')))


def slot_key(species, key, material):
    if species and material['name'] in SUPPORTS:
        return key + '_' + species
    return key
