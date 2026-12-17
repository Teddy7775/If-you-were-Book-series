"""Restyle a colour illustration as pen-and-ink (P8, ART_STYLE = match-interior).

The interior spot art is black ink line work with hatching. This turns the
painted cover art into the same treatment without changing composition or
characters:
  - outlines from an extended difference of Gaussians (XDoG);
  - tone from diagonal hatching that gets denser, then crosses, in darker areas;
  - 'wash': a pale flat colour wash under the ink (lightens skin tones; not used);
  - 'colour': ink over the original colours, flattened but not lightened.

Usage: python3 tools/inkstyle.py IN OUT [ink|wash|colour]
"""
import sys

import cv2
import numpy as np


def xdog(gray, sigma=1.4, k=1.6, p=22, eps=0.02, phi=12):
    g1 = cv2.GaussianBlur(gray, (0, 0), sigma)
    g2 = cv2.GaussianBlur(gray, (0, 0), sigma * k)
    d = (1 + p) * g1 - p * g2
    out = np.where(d >= eps, 1.0, 1 + np.tanh(phi * (d - eps)))
    return np.clip(out, 0, 1)


def hatch(shape, angle, spacing, width):
    h, w = shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = np.deg2rad(angle)
    v = -xx * np.sin(a) + yy * np.cos(a)
    rng = np.random.default_rng(int(angle) % 97)
    wob = 0.9 * np.sin(v / 23 + rng.uniform(0, 6)) + 0.5 * np.sin(v / 7.3 + rng.uniform(0, 6))
    u = (xx * np.cos(a) + yy * np.sin(a) + wob * spacing / 6) % spacing  # slight hand wobble
    return np.where(u < width, 0.0, 1.0)


def ink(img):
    scale = img.shape[1] / 2100
    smooth = cv2.bilateralFilter(img, 9, 40, 9)
    gray = cv2.cvtColor(smooth, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
    lines = xdog(gray, sigma=1.0 * scale + .3, p=18, eps=0.015, phi=30)
    # Shading relative to the local average, so base colour (skin, clothes)
    # stays open and only shadows and folds get hatched.
    local = cv2.GaussianBlur(gray, (0, 0), 28 * scale + 4)
    rel = cv2.GaussianBlur(gray, (0, 0), 2.5 * scale + .5) / (local + 0.05)
    sp, wd = 8 * scale + 2, 1.1 * scale + .5
    out = lines.copy()
    for level, ang in [(0.80, 45), (0.62, -45)]:
        out = np.minimum(out, np.where(rel < level, hatch(gray.shape, ang, sp, wd), 1.0))
    out = np.where(cv2.GaussianBlur(gray, (0, 0), 2) < 0.07, 0.0, out)  # only true blacks fill
    return cv2.GaussianBlur(out, (0, 0), 0.5)


def wash(img, n=7, strength=0.45):
    small = cv2.resize(img, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA)
    z = small.reshape(-1, 3).astype(np.float32)
    _, lab, cen = cv2.kmeans(z, n, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1), 3,
                             cv2.KMEANS_PP_CENTERS)
    flat = cen[lab.flatten()].reshape(small.shape)
    flat = cv2.medianBlur(flat.astype(np.uint8), 5)
    flat = cv2.resize(flat, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_NEAREST).astype(np.float32) / 255
    return 1 - strength * (1 - flat)  # pale wash toward paper white


def colour(img):
    # Flat, true-to-source colour: edge-preserving smoothing, no lightening, so
    # skin tones and clothing keep their real values under the ink.
    flat = img
    for _ in range(4):
        flat = cv2.bilateralFilter(flat, 9, 40, 9)
    flat = cv2.pyrMeanShiftFiltering(flat, 14, 28)
    return flat.astype(np.float32) / 255


def render(src, dst, mode='ink'):
    img = cv2.imread(src)
    k = ink(img)
    if mode == 'colour':
        out = colour(img) * k[..., None]
    elif mode == 'wash':
        out = wash(img) * k[..., None]
    else:
        out = np.repeat(k[..., None], 3, axis=2)
    cv2.imwrite(dst, np.clip(out * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])


if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'ink')
