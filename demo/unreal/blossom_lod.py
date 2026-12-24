"""Resolve subpixel blossoms without recolouring trunks or nearby hedges."""

# Linear RGB, weighted by petal triangle area across the eight cherry and
# five crabapple sprig prototypes in the Blender exchange.
PETALS = {'Cherry': (.93655, .86190, .91094), 'Crabapple': (.74630, .30384, .41444)}
SUPPORTS = {'醉花樱 · 花萼', '醉花樱 · 紫褐嫩枝'}


def sprig_species(mesh):
    ref = mesh['instances'][0]
    if ref['group'] == 'prototype':
        if ref['name'].startswith('早樱 · 花枝'):
            return 'Cherry'
        if ref['name'].startswith('海棠 · 花枝'):
            return 'Crabapple'
    return None


def slot_key(species, key, material):
    if species and material['name'] in SUPPORTS:
        return key + '_' + species
    return key
