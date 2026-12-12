#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# J0250-5601: forced photometry of the four candidate images (NW, E, SE, SW), the neighbour G5 and the lens galaxy L
# in the Euclid DR1 VIS/Y/J/H cutouts shipped in ../data/fits/.
# Scene: L = elliptical Sersic (shape fitted in VIS); G5 = small elliptical Sersic at a fixed offset (shape fitted in VIS);
# NW, E, SE, SW = point sources (MER catalogue PSF) at FIXED offsets from the fitted centre of L.
# In Y/J/H the shapes are fixed from VIS; free: a common registration shift, the Re and amplitude of L,
# the amplitude of G5 and the four point-source amplitudes.
# Variants (for the systematic error): fit box 6" or 8"; Sersic index of L free or fixed at 4; G5 index 1 or 4.
# Errors: formal (Jacobian, scaled by sqrt(reduced chi2) if > 1), times an empirical inflation measured from
# point-source fits at random empty positions on the residual image.
# Run:  python3 forced_photometry.py  (about 7-9 min on one core; numpy, scipy, astropy)  ->  forced_photometry_results.json
import numpy as np, json, sys, os
from scipy.optimize import least_squares
from scipy.ndimage import shift as ndshift
from scipy.signal import fftconvolve
from scipy.special import gammaincinv
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data', 'fits')
from astropy.io import fits
PIX = 0.1; OS = 5
OFF = {'NW': (-0.854, 1.447), 'E': (1.427, 0.037), 'SE': (1.395, -0.959), 'SW': (-0.705, -0.970)}   # (+E, +N) arcsec from L
G5OFF = (1.884, -0.071)
NAMES = list(OFF)
rs = np.random.default_rng(7)

def bn(n): return gammaincinv(2 * n, 0.5)
def sersic(shape, x0, y0, re, n, q, pa, os_=OS):
    ny, nx = shape
    yy, xx = np.mgrid[0:ny * os_, 0:nx * os_]
    xx = (xx + 0.5) / os_ - 0.5; yy = (yy + 0.5) / os_ - 0.5
    dx, dy = xx - x0, yy - y0; c, s = np.cos(pa), np.sin(pa)
    xp = dx * c + dy * s; yp = -dx * s + dy * c
    r = np.sqrt(q * xp ** 2 + yp ** 2 / q) + 1e-4
    im = np.exp(-bn(n) * ((r / re) ** (1.0 / n) - 1))
    im = im.reshape(ny, os_, nx, os_).mean(axis=(1, 3))
    return im / im.sum()
def point(shape, psf, x, y):
    im = np.zeros(shape); ny, nx = shape; h = psf.shape[0] // 2
    ix, iy = int(np.floor(x)), int(np.floor(y))
    sp = ndshift(psf, (y - iy, x - ix), order=3, mode='constant')
    y0, y1, x0, x1 = iy - h, iy + h + 1, ix - h, ix + h + 1
    ys0, xs0 = max(0, -y0), max(0, -x0); y0c, x0c = max(0, y0), max(0, x0); y1c, x1c = min(ny, y1), min(nx, x1)
    if y1c > y0c and x1c > x0c: im[y0c:y1c, x0c:x1c] = sp[ys0:ys0 + (y1c - y0c), xs0:xs0 + (x1c - x0c)]
    return im
def conv(im, psf): return fftconvolve(im, psf, mode='same')
def pos(xl, yl, off): return xl - off[0] / PIX, yl + off[1] / PIX     # x increases to the West, y to the North

def load(f, box):
    """f = directory holding J0250-5601_{VIS,Y,J,H}.fits"""
    D = {}
    for b in ['VIS', 'Y', 'J', 'H']:
        with fits.open(os.path.join(f, f'J0250-5601_{b}.fits')) as h:
            sci, rms, psf, zp = h['SCI'].data, h['RMS'].data, h['PSF'].data, h[0].header['MAGZERO']
        n = sci.shape[0]; c = n // 2; hb = int(round(box / PIX / 2))
        sl = (slice(c - hb, c + hb), slice(c - hb, c + hb))
        D[b] = sci[sl].astype(float); D[b + '_rms'] = rms[sl].astype(float)
        D[b + '_psf'] = psf.astype(float) / psf.sum(); D[b + '_zp'] = float(zp)
    return D

def fit_vis(D, Lfree_n=True, g5n=1.0):
    v = D['VIS']; rms = D['VIS_rms']; w = np.where(rms > 0, 1 / np.maximum(rms, 1e-9), 0); psf = D['VIS_psf']; sh = v.shape
    c = (sh[0] - 1) / 2
    def model(p, ret=False):
        xl, yl, lfl, lre, nl, ql, pal, lreg, qg, pag, fg = p[:11]
        mL = np.exp(lfl) * conv(sersic(sh, xl, yl, np.exp(lre), nl if Lfree_n else 4.0, ql, pal), psf)
        gx, gy = pos(xl, yl, G5OFF)
        mG = fg * conv(sersic(sh, gx, gy, np.exp(lreg), g5n, qg, pag), psf)
        pts = [point(sh, psf, *pos(xl, yl, OFF[k])) for k in NAMES]
        m = mL + mG + sum(p[11 + i] * pts[i] for i in range(4))
        return (m, mL, mG, pts) if ret else m
    tot = v[w > 0].sum()
    p0 = [c, c, np.log(max(tot * 0.6, 1)), np.log(15.), 4.0, 0.8, 0.5, np.log(1.5), 0.7, 0.0, 0.5] + [1.0] * 4
    lo = [c - 5, c - 5, -20, np.log(1.0), 0.6, 0.2, -10, np.log(0.3), 0.15, -10, -50] + [-50] * 4
    hi = [c + 5, c + 5, 30, np.log(80.), 10., 1.0, 10, np.log(8.0), 1.0, 10, 1e4] + [1e4] * 4
    r = least_squares(lambda p: ((model(p) - v) * w).ravel(), p0, bounds=(lo, hi), x_scale='jac', max_nfev=4000)
    dof = r.fun.size - len(r.x); chi2nu = float(np.sum(r.fun ** 2) / dof)
    cov = np.linalg.pinv(r.jac.T @ r.jac)
    m, mL, mG, pts = model(r.x, True)
    return dict(p=r.x, cov=cov, chi2nu=chi2nu, res=v - m, model=m, w=w)

def fit_nir(D, b, V, Lfree_n=True, g5n=1.0):
    img = D[b]; rms = D[b + '_rms']; w = np.where(rms > 0, 1 / np.maximum(rms, 1e-9), 0); psf = D[b + '_psf']; sh = img.shape
    P = V['p']; nl = P[4] if Lfree_n else 4.0
    def model(q):
        xl, yl = P[0] + q[0], P[1] + q[1]
        mL = np.exp(q[2]) * conv(sersic(sh, xl, yl, np.exp(q[3]), nl, P[5], P[6], os_=3), psf)
        gx, gy = pos(xl, yl, G5OFF)
        mG = q[4] * conv(sersic(sh, gx, gy, np.exp(P[7]), g5n, P[8], P[9], os_=3), psf)
        pts = [point(sh, psf, *pos(xl, yl, OFF[k])) for k in NAMES]
        return mL + mG + sum(q[5 + i] * pts[i] for i in range(4))
    tot = img[w > 0].sum()
    q0 = [0, 0, np.log(max(tot * 0.6, 1)), P[3], tot * 0.02] + [tot * 0.03] * 4
    lo = [-2, -2, -20, np.log(1.0), -1e6] + [-1e6] * 4; hi = [2, 2, 40, np.log(80.), 1e8] + [1e8] * 4
    r = least_squares(lambda q: ((model(q) - img) * w).ravel(), q0, bounds=(lo, hi), x_scale='jac', max_nfev=3000)
    dof = r.fun.size - len(r.x); chi2nu = float(np.sum(r.fun ** 2) / dof)
    cov = np.linalg.pinv(r.jac.T @ r.jac)
    return dict(q=r.x, cov=cov, chi2nu=chi2nu, res=img - model(r.x), w=w, psf=psf)

def empirical_inflation(res, w, psf, avoid, ntry=300):
    sh = res.shape; zs = []
    for _ in range(ntry * 5):
        x, y = rs.uniform(8, sh[1] - 9), rs.uniform(8, sh[0] - 9)
        if min(np.hypot(x - ax, y - ay) for ax, ay in avoid) < 6: continue
        t = point(sh, psf, x, y); ww = w ** 2; den = np.sum(t * t * ww)
        if den <= 0: continue
        zs.append((np.sum(t * res * ww) / den) * np.sqrt(den))
        if len(zs) >= ntry: break
    zs = np.array(zs)
    return float(1.4826 * np.median(np.abs(zs - np.median(zs)))), float(np.std(zs)), len(zs)

def mag(f, zp): return float(zp - 2.5 * np.log10(f)) if f > 0 else np.nan

def run(f, box, Lfree_n, g5n):
    D = load(f, box); V = fit_vis(D, Lfree_n, g5n); P = V['p']
    out = {'variant': dict(box=box, Lfree_n=Lfree_n, g5n=g5n), 'L': dict(x=P[0], y=P[1], Re=float(np.exp(P[3]) * PIX), n=float(P[4]) if Lfree_n else 4.0, q=float(P[5])),
           'G5': dict(Re=float(np.exp(P[7]) * PIX), q=float(P[8]))}
    avoid = [(P[0], P[1])] + [pos(P[0], P[1], OFF[k]) for k in NAMES] + [pos(P[0], P[1], G5OFF)]
    infl, infl_sd, nn = empirical_inflation(V['res'], V['w'], D['VIS_psf'], avoid)
    sd = np.sqrt(np.diag(V['cov'])) * np.sqrt(max(V['chi2nu'], 1))
    fl = {'VIS': (P[11:15], sd[11:15] * max(1, infl), P[10], sd[10] * max(1, infl), np.exp(P[2]))}
    out['infl'] = {'VIS': [infl, infl_sd, nn]}; out['chi2nu'] = {'VIS': V['chi2nu']}; out['shift'] = {}
    for b in ['Y', 'J', 'H']:
        R = fit_nir(D, b, V, Lfree_n, g5n); q = R['q']
        infl, infl_sd, nn = empirical_inflation(R['res'], R['w'], R['psf'], [(ax + q[0], ay + q[1]) for ax, ay in avoid])
        sd = np.sqrt(np.diag(R['cov'])) * np.sqrt(max(R['chi2nu'], 1))
        fl[b] = (q[5:9], sd[5:9] * max(1, infl), q[4], sd[4] * max(1, infl), np.exp(q[2]))
        out['infl'][b] = [infl, infl_sd, nn]; out['chi2nu'][b] = R['chi2nu']; out['shift'][b] = [float(q[0] * PIX), float(q[1] * PIX)]
    phot = {}
    for b, (F, S, FG, SG, FL) in fl.items():
        zp = D[b + '_zp']
        for i, k in enumerate(NAMES):
            phot.setdefault(k, {})[b] = dict(flux=float(F[i]), err=float(S[i]), mag=mag(F[i], zp), magerr=float(1.0857 * S[i] / F[i]) if F[i] > 0 else np.nan, zp=zp)
        phot.setdefault('G5', {})[b] = dict(flux=float(FG), err=float(SG), mag=mag(FG, zp), magerr=float(1.0857 * SG / FG) if FG > 0 else np.nan, zp=zp)
        phot.setdefault('L', {})[b] = dict(flux=float(FL), mag=mag(FL, zp), zp=zp)
    out['phot'] = phot
    return out, V, D

if __name__ == '__main__':
    res = []
    for box in (6.0, 8.0):
        for Lfree_n in (True, False):
            for g5n in (1.0, 4.0):
                o, V, D = run(DATA, box, Lfree_n, g5n); res.append(o)
                print(json.dumps(o['variant']), 'chi2nu', {k: round(v, 2) for k, v in o['chi2nu'].items()}, flush=True)
                for k in NAMES + ['G5', 'L']:
                    print('   ', k, ' '.join(f"{b}:{o['phot'][k][b]['mag']:.3f}+-{o['phot'][k][b].get('magerr', np.nan):.3f}" for b in o['phot'][k]), flush=True)
    json.dump(res, open(os.path.join(HERE, 'forced_photometry_results.json'), 'w'), indent=1, default=float)
    # fiducial = first variant (box 6", L index free, G5 index 1); systematic = std over the 8 variants
    print('\nfiducial AB mag +- stat +- sys (sys = std over 8 variants)')
    for k in NAMES + ['G5']:
        row = []
        for b in ['VIS', 'Y', 'J', 'H']:
            m = [r['phot'][k][b]['mag'] for r in res]
            row.append(f"{b} {res[0]['phot'][k][b]['mag']:.3f}+-{res[0]['phot'][k][b]['magerr']:.3f}+-{np.nanstd(m):.3f}")
        print(f"{k:3s}", '  '.join(row))
