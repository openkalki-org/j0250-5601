#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""J0250-5601: point-source lens model of the four candidate images.

Model: singular isothermal ellipsoid (SIE) for the lens galaxy L, external shear, and a singular isothermal
sphere (SIS) fixed at the position of the neighbour G5. Data: the four image positions (sigma 0.010 arcsec)
and their VIS magnitudes (sigma 0.3 mag, to allow for microlensing and variability) from
../data/photometry_positions.csv. Coordinates: x = offset to the East, y = offset to the North, in arcsec,
relative to the light centre of L. The mass centre is free.

Method: many random starts are explored with a fast source-plane chi^2, the best are polished with an exact
image-plane solve, and the best solution is checked with lenstronomy's global image finder (which also lists
any extra predicted images).

Note: the default search returns the lowest chi^2 solution, which predicts bright extra images that are not seen
(see ../data/lens_model.md); it is not a physically acceptable model, and the output says so in its 'caveat' key.

Run:  python3 lens_fit.py [--starts 400] [--seed 1]   (lenstronomy >= 1.14, numpy, scipy, astropy; about 1 min)
Writes lens_fit_result.json next to this script.
"""
import os, csv, json, argparse
import numpy as np
from scipy.optimize import least_squares
from lenstronomy.LensModel.lens_model import LensModel
from lenstronomy.LensModel.Solver.lens_equation_solver import LensEquationSolver
from astropy.cosmology import FlatLambdaCDM
import astropy.units as u
import astropy.constants as const

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, '..', 'data', 'photometry_positions.csv')
SIGP, SIGM = 0.010, 0.3
CAVEAT = ('Lowest chi-squared solution without the plausibility limits. It is not physically acceptable: '
          'it needs a large shear and a very flattened mass, and it predicts four further images '
          '(I_E 22.6-23.8) that are not seen. See data/lens_model.md for the solution within the limits.')
ZL = 1.08


def read_table(path):
    rows = {r['component']: r for r in csv.DictReader(open(path))}
    names = ['NW', 'E', 'SE', 'SW']
    x = np.array([float(rows[n]['dE_arcsec']) for n in names])
    y = np.array([float(rows[n]['dN_arcsec']) for n in names])
    m = np.array([float(rows[n]['I_E']) for n in names])
    g5 = (float(rows['G5']['dE_arcsec']), float(rows['G5']['dN_arcsec']))
    return names, x, y, m, g5


NAMES, XO, YO, MO, G5 = read_table(TABLE)
LM = LensModel(['SIE', 'SHEAR', 'SIS'])
SOLVER = LensEquationSolver(LM)
PN = ['theta_E', 'e1', 'e2', 'center_x', 'center_y', 'gamma1', 'gamma2', 'theta_E_G5']


def kwargs(p):
    tE, e1, e2, cx, cy, g1, g2, t5 = p
    return [dict(theta_E=tE, e1=e1, e2=e2, center_x=cx, center_y=cy),
            dict(gamma1=g1, gamma2=g2, ra_0=0, dec_0=0),
            dict(theta_E=max(t5, 0.0), center_x=G5[0], center_y=G5[1])]


def bad(p):
    tE, e1, e2, cx, cy, g1, g2, t5 = p
    return not (0.3 < tE < 4) or np.hypot(e1, e2) > 0.8 or not (0 <= t5 < 1.5) or np.hypot(g1, g2) > 0.6 or np.hypot(cx, cy) > 1.0


def jac_A(x, y, kw):
    fxx, fxy, fyx, fyy = LM.hessian(x, y, kw)
    A = np.empty((len(x), 2, 2))
    A[:, 0, 0] = 1 - fxx; A[:, 0, 1] = -fxy; A[:, 1, 0] = -fyx; A[:, 1, 1] = 1 - fyy
    return A


def flux_resid(mu):
    mm = -2.5 * np.log10(np.abs(mu))
    return (MO - (np.mean(MO - mm) + mm)) / SIGM


def sp_resid(p):
    """source-plane chi (magnification-weighted), fast; used for exploration"""
    if bad(p):
        return np.full(12, 1e3)
    kw = kwargs(p)
    bx, by = LM.ray_shooting(XO, YO, kw)
    A = jac_A(XO, YO, kw); det = np.linalg.det(A)
    if np.any(np.abs(det) < 1e-6):
        return np.full(12, 1e3)
    M = np.linalg.inv(A); W = np.einsum('kji,kjl->kil', M, M); b = np.stack([bx, by], 1)
    beta = np.linalg.solve(W.sum(0), np.einsum('kij,kj->i', W, b))
    r = np.einsum('kij,kj->ki', M, beta[None, :] - b) / SIGP
    return np.concatenate([r.ravel(), flux_resid(1 / det)])


def source_of(p):
    kw = kwargs(p)
    bx, by = LM.ray_shooting(XO, YO, kw)
    M = np.linalg.inv(jac_A(XO, YO, kw)); W = np.einsum('kji,kjl->kil', M, M); b = np.stack([bx, by], 1)
    return np.linalg.solve(W.sum(0), np.einsum('kij,kj->i', W, b))


def local_images(kw, beta, itmax=60):
    """Newton solve of the lens equation started from each observed image"""
    x, y = XO.copy(), YO.copy()
    for _ in range(itmax):
        bx, by = LM.ray_shooting(x, y, kw)
        rx, ry = beta[0] - bx, beta[1] - by
        if np.max(np.hypot(rx, ry)) < 1e-9:
            break
        M = np.linalg.inv(jac_A(x, y, kw))
        sx = M[:, 0, 0] * rx + M[:, 0, 1] * ry; sy = M[:, 1, 0] * rx + M[:, 1, 1] * ry
        fac = np.minimum(1.0, 0.2 / np.maximum(np.hypot(sx, sy), 1e-30))
        x, y = x + fac * sx, y + fac * sy
    bx, by = LM.ray_shooting(x, y, kw)
    ok = np.max(np.hypot(beta[0] - bx, beta[1] - by)) < 1e-7
    dd = np.hypot(x[:, None] - x[None, :], y[:, None] - y[None, :]) + np.eye(4) * 9
    return x, y, LM.magnification(x, y, kw), ok and dd.min() > 0.02


def ip_resid(q):
    """image-plane chi: lens parameters + source position"""
    p, beta = q[:-2], q[-2:]
    if bad(p):
        return np.full(12, 1e3)
    try:
        x, y, mu, ok = local_images(kwargs(p), beta)
    except np.linalg.LinAlgError:
        ok = False
    if not ok or not np.all(np.isfinite(mu)):
        return np.full(12, 1e3)
    return np.concatenate([(x - XO) / SIGP, (y - YO) / SIGP, flux_resid(mu)])


def describe(q):
    p, beta = q[:-2], q[-2:]
    tE, e1, e2, cx, cy, g1, g2, t5 = p
    kw = kwargs(p)
    x, y, mu, ok = local_images(kw, beta)
    mm = -2.5 * np.log10(np.abs(mu)); ms = np.mean(MO - mm); dm = MO - (ms + mm)
    e = np.hypot(e1, e2); qax = (1 - e) / (1 + e)
    pa = (90.0 - 0.5 * np.degrees(np.arctan2(e2, e1))) % 180.0          # east of north
    gam = np.hypot(g1, g2); gpa = (90.0 - 0.5 * np.degrees(np.arctan2(g2, g1))) % 180.0
    xs, ys = SOLVER.image_position_from_source(beta[0], beta[1], kw, search_window=10.0, min_distance=0.01,
                                               precision_limit=1e-10, num_iter_max=300, solver='lenstronomy')
    xs, ys = np.asarray(xs), np.asarray(ys)
    extras = []
    if len(xs):
        mus = LM.magnification(xs, ys, kw)
        for j in range(len(xs)):
            if np.min(np.hypot(x - xs[j], y - ys[j])) < 1e-3:
                continue
            extras.append(dict(dE=round(float(xs[j]), 3), dN=round(float(ys[j]), 3),
                               predicted_I_E=round(float(ms - 2.5 * np.log10(abs(mus[j]))), 2),
                               dist_from_mass_centre=round(float(np.hypot(xs[j] - cx, ys[j] - cy)), 3)))
    tdel = LM.fermat_potential(x, y, kw, x_source=beta[0], y_source=beta[1])
    chi2p = float(np.sum((x - XO) ** 2 + (y - YO) ** 2) / SIGP ** 2); chi2f = float(np.sum(dm ** 2) / SIGM ** 2)
    # Einstein mass (circularised, theta_E of the SIE) for z_s = 1.9, 2.0, 2.9
    cosmo = FlatLambdaCDM(H0=70, Om0=0.3)
    masses = {}
    for zs in (1.9, 2.0, 2.9):
        Dl = cosmo.angular_diameter_distance(ZL); Ds = cosmo.angular_diameter_distance(zs)
        Dls = cosmo.angular_diameter_distance_z1z2(ZL, zs)
        sig_cr = (const.c ** 2 / (4 * np.pi * const.G) * Ds / (Dl * Dls)).to(u.Msun / u.kpc ** 2)
        R = (Dl * np.radians(tE / 3600.0)).to(u.kpc)
        masses[str(zs)] = float((np.pi * R ** 2 * sig_cr).value)
    return dict(
        model='SIE + external shear + SIS at G5 (lenstronomy)',
        data=dict(positions='dE,dN of NW,E,SE,SW (sigma 0.010")', fluxes='I_E (sigma 0.3 mag)', table=os.path.basename(TABLE)),
        chi2_total=round(chi2p + chi2f, 3), chi2_positions=round(chi2p, 3), chi2_fluxes=round(chi2f, 3),
        n_data=12, n_free=11,
        theta_E_arcsec=round(float(tE), 4), axis_ratio_q=round(float(qax), 3), PA_deg_east_of_north=round(float(pa), 1),
        mass_centre_dE=round(float(cx), 4), mass_centre_dN=round(float(cy), 4),
        mass_light_offset_arcsec=round(float(np.hypot(cx, cy)), 4),
        shear_gamma=round(float(gam), 4), shear_PA_deg=round(float(gpa), 1),
        theta_E_G5_arcsec=round(float(t5), 4),
        source_dE=round(float(beta[0]), 4), source_dN=round(float(beta[1]), 4),
        images=[dict(name=n, model_dE=round(float(x[i]), 4), model_dN=round(float(y[i]), 4),
                     magnification=round(float(mu[i]), 3), dmag_obs_minus_model=round(float(dm[i]), 3),
                     fermat_potential_arcsec2=round(float(tdel[i]), 5)) for i, n in enumerate(NAMES)],
        extra_predicted_images=extras,
        einstein_mass_Msun_by_zs=masses, cosmology="flat LCDM, H0=70, Om=0.3; z_lens=1.08 (photometric)",
        raw=dict(zip(PN + ['beta_x', 'beta_y'], [float(v) for v in q])))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--starts', type=int, default=400); ap.add_argument('--seed', type=int, default=1)
    a = ap.parse_args(); rng = np.random.default_rng(a.seed)
    lo = np.array([0.8, -0.5, -0.5, -0.4, -0.4, -0.35, -0.35, 0.0]); hi = np.array([2.2, 0.5, 0.5, 0.4, 0.4, 0.35, 0.35, 0.6])
    # half of the starts are uniform in a broad box; half in a 'strong-shear' box (theta_E 1.3-1.6", q 0.35-0.6,
    # shear 0.2-0.35, mass centre within 0.2"), where the best solutions found so far lie
    cand = []
    for i in range(a.starts):
        if i % 2 == 0:
            p0 = lo + (hi - lo) * rng.random(8)
        else:
            qa = rng.uniform(0.35, 0.6); e = (1 - qa) / (1 + qa); ph = rng.uniform(0, np.pi)
            g = rng.uniform(0.2, 0.35); gp = rng.uniform(0, np.pi); rc = rng.uniform(0, 0.2); pc = rng.uniform(0, 2 * np.pi)
            p0 = np.array([rng.uniform(1.3, 1.6), e * np.cos(2 * ph), e * np.sin(2 * ph), rc * np.cos(pc), rc * np.sin(pc),
                           g * np.cos(2 * gp), g * np.sin(2 * gp), rng.uniform(0.0, 0.4)])
        r = least_squares(sp_resid, p0, method='lm', max_nfev=3000)
        c2 = float(np.sum(r.fun ** 2))
        if c2 < 1e5:
            cand.append((c2, r.x))
    # seeded starts: the best solution family found by a wider search (theta_E ~1.44", q ~0.44, PA ~128 deg,
    # shear ~0.29, theta_E(G5) ~0.11", mass centre ~0.1" from the light), scanning the directions of the
    # centre offset and of the shear, which are not fixed by those numbers
    qa = 0.436; e = (1 - qa) / (1 + qa); ph = np.radians(90 - 128.29)
    for pc in np.radians(np.arange(0, 360, 30)):
        for gp in np.radians(np.arange(0, 180, 15)):
            p0 = np.array([1.435, e * np.cos(2 * ph), e * np.sin(2 * ph), 0.101 * np.cos(pc), 0.101 * np.sin(pc),
                           0.285 * np.cos(2 * gp), 0.285 * np.sin(2 * gp), 0.11])
            r = least_squares(sp_resid, p0, method='lm', max_nfev=3000)
            c2 = float(np.sum(r.fun ** 2))
            if c2 < 1e5:
                cand.append((c2, r.x))
    cand.sort(key=lambda t: t[0])
    best = None
    for c2, p in cand[:120]:
        q0 = np.concatenate([p, source_of(p)])
        r = least_squares(ip_resid, q0, method='lm', max_nfev=4000)
        c = float(np.sum(r.fun ** 2))
        if c < 1e5 and (best is None or c < best[0]):
            best = (c, r.x)
    if best is None:
        raise SystemExit('no valid solution found; try more --starts')
    out = describe(best[1]); out['n_starts'] = a.starts; out['seed'] = a.seed
    out['caveat'] = CAVEAT
    json.dump(out, open(os.path.join(HERE, 'lens_fit_result.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ('images', 'raw')}, indent=1))
    print('NOTE:', CAVEAT)


if __name__ == '__main__':
    main()
